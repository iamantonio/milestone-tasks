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
EXPECTED_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"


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
    in_code_block = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        for match in LINK_RE.finditer(line):
            target = match.group(1).strip()
            if (
                not target
                or target.startswith(("http://", "https://", "mailto:", "#"))
                or "<" in target
            ):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"{md_file.relative_to(ROOT)}:{lineno}: broken link -> {target}"
                )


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

    # 3. Validate skills/*/SKILL.md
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

    # 4. Validate relative links across Markdown files
    md_files = [ROOT / "README.md"]
    md_files.extend(sorted((ROOT / "skills").rglob("*.md")))
    if (ROOT / "examples").is_dir():
        md_files.extend(sorted((ROOT / "examples").rglob("*.md")))
    for md_file in md_files:
        if md_file.exists():
            check_links(md_file, errors)

    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Validation passed ({len(md_files)} markdown files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
