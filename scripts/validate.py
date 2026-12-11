#!/usr/bin/env python3
"""Validate Agent Plugins manifests, SKILL.md frontmatter, and Markdown links."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+?\1")
WIN_ABS_RE = re.compile(r"^(?:[A-Za-z]:[\\/]|\\\\)")
HIDDEN_UNICODE_RE = re.compile(
    r"[\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff\u00ad\U000e0000-\U000e007f]"
)
EXPECTED_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
# Marketplace names Claude Code reserves (code.claude.com/docs/en/plugins/marketplace-reference,
# "Reserved names", checked 2026-12-11). Names starting with "claudeai-" are reserved too.
RESERVED_MARKETPLACE_NAMES = frozenset({
    "claude-code-marketplace", "claude-code-plugins", "claude-plugins-official",
    "anthropic-marketplace", "anthropic-plugins", "agent-skills", "anthropic-agent-skills",
    "life-sciences", "knowledge-work-plugins", "claude-for-legal",
    "claude-for-financial-services", "financial-services-plugins", "first-party-plugins",
    "claude-tag-plugins", "claude-community", "claude-plugins-community", "healthcare",
    "anthropic-plugin-directory", "claude-plugin-directory",
    "inline", "builtin", "skills-dir", "synced", "claude-plugin-test",
})


def parse_frontmatter(text: str) -> tuple[dict[str, str], dict[str, str]]:
    """Minimal YAML frontmatter parser (zero external dependencies)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("Missing opening YAML frontmatter delimiter '---'")

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        raise ValueError("Missing closing YAML frontmatter delimiter '---'")

    top: dict[str, str] = {}
    nested: dict[str, str] = {}
    current_parent: str | None = None

    for raw_line in lines[1:end_idx]:
        if not raw_line.strip() or raw_line.strip().startswith("#"):
            continue
        if raw_line.startswith((" ", "\t")) and current_parent:
            key, _, val = raw_line.strip().partition(":")
            nested[f"{current_parent}.{key.strip()}"] = val.strip().strip('"').strip("'")
        else:
            key, sep, val = raw_line.partition(":")
            if not sep:
                raise ValueError(f"Invalid frontmatter line: {raw_line!r}")
            k = key.strip()
            v = val.strip().strip('"').strip("'")
            if v == "":
                current_parent = k
            else:
                current_parent = None
                top[k] = v

    return top, nested


def check_links(md_file: Path, errors: list[str]) -> None:
    text = md_file.read_text(encoding="utf-8")
    active_fence: tuple[str, int] | None = None
    for lineno, line in enumerate(text.splitlines(), start=1):
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if active_fence is None:
                active_fence = (marker[0], len(marker))
                continue
            fence_char, fence_len = active_fence
            if (
                marker[0] == fence_char
                and len(marker) >= fence_len
                and not line[fence_match.end() :].strip()
            ):
                active_fence = None
                continue
        if active_fence is not None:
            continue

        scrubbed_line = INLINE_CODE_RE.sub("", line)
        for match in LINK_RE.finditer(scrubbed_line):
            target = match.group(1).strip()
            if (
                not target
                or target.startswith(("http://", "https://", "mailto:", "#"))
                or "<" in target
            ):
                continue
            path_part = target.split("#", 1)[0].strip()
            if not path_part:
                continue
            if Path(path_part).is_absolute() or WIN_ABS_RE.match(path_part):
                errors.append(
                    f"{md_file.relative_to(ROOT)}:{lineno}: absolute link path not allowed -> {target}"
                )
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.is_relative_to(ROOT):
                errors.append(
                    f"{md_file.relative_to(ROOT)}:{lineno}: link escapes repository root -> {target}"
                )
                continue
            if not resolved.exists():
                errors.append(
                    f"{md_file.relative_to(ROOT)}:{lineno}: broken link -> {target}"
                )


def check_repo_hygiene(errors: list[str]) -> None:
    """Reject unsafe symlinks and hidden/bidirectional Unicode (Trojan Source / prompt steganography)."""
    for path in sorted(ROOT.rglob("*")):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        rel = path.relative_to(ROOT)
        if path.is_symlink():
            resolved = path.resolve()
            if not resolved.is_relative_to(ROOT):
                errors.append(f"{rel}: symlink escapes repository root")
            else:
                errors.append(f"{rel}: symlinks are not permitted in plugin/skill repository")
            continue
        if not path.is_file():
            continue
        data = path.read_bytes()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            for match in HIDDEN_UNICODE_RE.finditer(line):
                codepoint = ord(match.group(0))
                errors.append(
                    f"{rel}:{lineno}: disallowed hidden/bidirectional Unicode U+{codepoint:04X}"
                )
            for ch in line:
                if ord(ch) < 32 and ch not in ("\t", "\r", "\n"):
                    errors.append(
                        f"{rel}:{lineno}: disallowed control character U+{ord(ch):04X}"
                    )


def check_marketplace(path: Path, plugin_name: str | None, errors: list[str]) -> None:
    """Check the Claude Code marketplace file and that it lists this plugin by its own name."""
    rel = path.relative_to(ROOT)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel}: invalid JSON ({exc})")
        return
    if not isinstance(data, dict):
        errors.append(f"{rel}: top level must be a JSON object")
        return

    name = data.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name):
        errors.append(f"{rel}: missing or invalid marketplace 'name' {name!r}")
    elif name in RESERVED_MARKETPLACE_NAMES or name.startswith("claudeai-"):
        errors.append(f"{rel}: marketplace name {name!r} is reserved")
    owner = data.get("owner")
    if not isinstance(owner, dict) or not isinstance(owner.get("name"), str) or not owner["name"].strip():
        errors.append(f"{rel}: missing 'owner' object with a 'name'")

    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        errors.append(f"{rel}: 'plugins' must be a non-empty list")
        return
    entry_names: list[str] = []
    for i, entry in enumerate(plugins):
        if not isinstance(entry, dict):
            errors.append(f"{rel}: plugins[{i}] must be an object")
            continue
        entry_name = entry.get("name")
        if not isinstance(entry_name, str) or not NAME_RE.match(entry_name):
            errors.append(f"{rel}: plugins[{i}] missing or invalid 'name' {entry_name!r}")
            continue
        entry_names.append(entry_name)
        source = entry.get("source")
        if isinstance(source, str):
            # Relative path sources must start with "./", must not use "..",
            # and must resolve inside the repository.
            if not source.startswith("./") or ".." in Path(source).parts:
                errors.append(
                    f"{rel}: plugins[{i}] source {source!r} must start with './' and not use '..'"
                )
                continue
            resolved = (ROOT / source).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.is_dir():
                errors.append(f"{rel}: plugins[{i}] source {source!r} is not a directory in the repo")
                continue
            if resolved == ROOT and plugin_name and entry_name != plugin_name:
                errors.append(
                    f"{rel}: plugins[{i}] name ({entry_name!r}) != plugin.json name ({plugin_name!r})"
                )
        elif not isinstance(source, dict):
            errors.append(f"{rel}: plugins[{i}] missing 'source'")
    if len(entry_names) != len(set(entry_names)):
        errors.append(f"{rel}: duplicate plugin entry names")
    if plugin_name and plugin_name not in entry_names:
        errors.append(f"{rel}: no plugin entry named {plugin_name!r} (the plugin.json name)")


def main() -> int:
    errors: list[str] = []

    # 1. Validate root plugin.json (Agent Plugins 1.0)
    plugin_path = ROOT / "plugin.json"
    plugin_name: str | None = None
    plugin_version: str | None = None
    if not plugin_path.exists():
        errors.append("Missing root plugin.json")
    else:
        try:
            plugin_data = json.loads(plugin_path.read_text(encoding="utf-8"))
            if plugin_data.get("$schema") != EXPECTED_SCHEMA:
                errors.append(
                    f"plugin.json: $schema must be {EXPECTED_SCHEMA!r}"
                )
            for field in ("name", "version", "description"):
                if not isinstance(plugin_data.get(field), str) or not plugin_data[field].strip():
                    errors.append(f"plugin.json: missing or invalid {field!r}")
            name = plugin_data.get("name", "")
            if name and (len(name) > 64 or not NAME_RE.match(name)):
                errors.append(f"plugin.json: invalid name {name!r}")
            plugin_name = name or None
            plugin_version = plugin_data.get("version")
        except json.JSONDecodeError as exc:
            errors.append(f"plugin.json: invalid JSON ({exc})")

    # 2. Validate .claude-plugin/plugin.json
    claude_plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    if claude_plugin_path.exists():
        try:
            claude_data = json.loads(claude_plugin_path.read_text(encoding="utf-8"))
            for field in ("name", "version", "description"):
                if not isinstance(claude_data.get(field), str) or not claude_data[field].strip():
                    errors.append(f".claude-plugin/plugin.json: missing or invalid {field!r}")
            if plugin_version and claude_data.get("version") != plugin_version:
                errors.append(
                    f".claude-plugin/plugin.json version ({claude_data.get('version')}) "
                    f"!= plugin.json version ({plugin_version})"
                )
            if plugin_name and claude_data.get("name") != plugin_name:
                errors.append(
                    f".claude-plugin/plugin.json name ({claude_data.get('name')!r}) "
                    f"!= plugin.json name ({plugin_name!r})"
                )
        except json.JSONDecodeError as exc:
            errors.append(f".claude-plugin/plugin.json: invalid JSON ({exc})")

    # 3. Validate .claude-plugin/marketplace.json (Claude Code marketplace)
    marketplace_path = ROOT / ".claude-plugin" / "marketplace.json"
    if marketplace_path.exists():
        check_marketplace(marketplace_path, plugin_name, errors)
    else:
        errors.append(
            "Missing .claude-plugin/marketplace.json (the README's Claude Code install needs it)"
        )

    # 4. Validate skills/*/SKILL.md
    skills_dir = ROOT / "skills"
    if not skills_dir.is_dir():
        errors.append("Missing skills/ directory")
    else:
        skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
        if not skill_dirs:
            errors.append("No skill directories found under skills/")
        for skill_dir in skill_dirs:
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.exists():
                errors.append(f"{skill_dir.relative_to(ROOT)}: missing SKILL.md")
                continue
            text = skill_md.read_text(encoding="utf-8")
            line_count = len(text.splitlines())
            if line_count > 500:
                errors.append(
                    f"{skill_md.relative_to(ROOT)}: {line_count} lines exceeds 500-line guideline"
                )
            try:
                top, nested = parse_frontmatter(text)
            except ValueError as exc:
                errors.append(f"{skill_md.relative_to(ROOT)}: {exc}")
                continue

            name = top.get("name", "")
            desc = top.get("description", "")
            if name != skill_dir.name:
                errors.append(
                    f"{skill_md.relative_to(ROOT)}: frontmatter name {name!r} != directory {skill_dir.name!r}"
                )
            if not NAME_RE.match(name) or len(name) > 64:
                errors.append(f"{skill_md.relative_to(ROOT)}: invalid name {name!r}")
            if not desc:
                errors.append(f"{skill_md.relative_to(ROOT)}: missing description")
            elif len(desc) > 1024:
                errors.append(
                    f"{skill_md.relative_to(ROOT)}: description length {len(desc)} > 1024"
                )
            skill_version = nested.get("metadata.version")
            if plugin_version and skill_version and skill_version != plugin_version:
                errors.append(
                    f"{skill_md.relative_to(ROOT)}: metadata.version ({skill_version}) "
                    f"!= plugin.json version ({plugin_version})"
                )

    # 5. Validate relative links across Markdown files
    md_files = [ROOT / "README.md", ROOT / "SECURITY.md"]
    md_files.extend(sorted((ROOT / "skills").rglob("*.md")))
    if (ROOT / "examples").is_dir():
        md_files.extend(sorted((ROOT / "examples").rglob("*.md")))
    checked_md = 0
    for md_file in md_files:
        if md_file.exists():
            check_links(md_file, errors)
            checked_md += 1

    # 6. Validate repository hygiene (no symlinks or hidden/bidi Unicode)
    check_repo_hygiene(errors)

    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Validation passed ({checked_md} markdown files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
