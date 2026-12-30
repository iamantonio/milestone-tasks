#!/usr/bin/env python3
"""Validate Agent Plugins manifests, SKILL.md frontmatter, and Markdown links.

Zero external dependencies: the YAML frontmatter is read by a small parser that
covers the subset SKILL.md files use (block mappings, plain and quoted scalars,
`|` and `>` block scalars). Anything outside that subset is reported, never
silently misread.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# The `name` pattern of the Agent Plugins 1.0.0 schema (allows dots, unlike skill names).
PLUGIN_NAME_RE = re.compile(r"^(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+?\1")
WIN_ABS_RE = re.compile(r"^(?:[A-Za-z]:[\\/]|\\\\)")
# Reject zero-width, line/paragraph separators (U+2028/U+2029), bidi overrides,
# soft hyphens, BOM, and Unicode tag characters.
HIDDEN_UNICODE_RE = re.compile(
    r"[\u200b-\u200f\u2028-\u202e\u2060-\u2069\ufeff\u00ad\U000e0000-\U000e007f]"
)
EXPECTED_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"

# Agent Skills spec frontmatter keys (agentskills.io/specification). claude.ai upload,
# the Skills API and package_skill.py fail hard on any other key (Claude Code itself is
# more lenient; this repo stays portable).
ALLOWED_FRONTMATTER_KEYS = ("name", "description", "license", "compatibility", "metadata", "allowed-tools")
STRING_FRONTMATTER_KEYS = ("name", "description", "license", "compatibility", "allowed-tools")

# Agent Plugins 1.0.0 schema: `additionalProperties: false` at the top level and in `author`.
PLUGIN_JSON_KEYS = frozenset({
    "$schema", "name", "version", "description", "author", "homepage",
    "repository", "license", "keywords", "extensions",
})
PLUGIN_JSON_STRING_KEYS = ("name", "version", "description", "homepage", "repository", "license")
AUTHOR_KEYS = frozenset({"name", "email", "url"})
# Fields that plugin.json and .claude-plugin/plugin.json both carry and must keep equal.
# Codex loads at most this many bytes of the SKILL.md of a plugin-installed skill
# (MAX_SKILL_PROMPT_BYTES in openai/codex codex-rs/ext/skills/src/render.rs).
MAX_SKILL_MD_BYTES = 8000

SHARED_MANIFEST_FIELDS = (
    "name", "version", "description", "author", "homepage", "repository", "license", "keywords",
)

# Markdown that is link-checked: these files plus every *.md under these folders.
LINK_SCAN_FILES = ("README.md", "SECURITY.md", "CHANGELOG.md")
LINK_SCAN_DIRS = ("skills", "examples", "docs", ".github", "evals")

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


# ---------------------------------------------------------------------------
# YAML frontmatter
# ---------------------------------------------------------------------------

class FrontmatterError(ValueError):
    """A frontmatter problem at a 1-based line of the file."""

    def __init__(self, line: int, message: str) -> None:
        super().__init__(message)
        self.line = line


@dataclass(frozen=True)
class Value:
    """A parsed frontmatter value.

    kind is one of:
      "str"   quoted or block scalar: always a string;
      "plain" unquoted scalar: a string unless YAML resolves it to null/bool/number/date;
      "null"  nothing after the colon;
      "map"   nested mapping (value is a dict of Value);
      "list"  block sequence; "flow" a [..] or {..} collection (value is the raw text).
    """

    value: str | dict[str, "Value"]
    line: int
    kind: str


KEY_RE = re.compile(r"^([^\s:#'\"\-?\[\]{},&*!|>%@`][^:]*?)[ \t]*:(?:[ \t]+(.*))?$")
BLOCK_HEADER_RE = re.compile(r"^([|>])([1-9][+-]?|[+-][1-9]?)?[ \t]*(?:#.*)?$")
DOUBLE_QUOTED_RE = re.compile(r'^"((?:[^"\\]|\\.)*)"[ \t]*(?:#.*)?$')
SINGLE_QUOTED_RE = re.compile(r"^'((?:[^']|'')*)'[ \t]*(?:#.*)?$")
DOUBLE_QUOTE_ESCAPES = {
    "\\": "\\", '"': '"', "/": "/", "n": "\n", "t": "\t", "\t": "\t", "r": "\r", "0": "\0",
    " ": " ", "a": "\a", "b": "\b", "e": "\x1b", "f": "\f", "v": "\v",
    "N": "\x85", "_": "\xa0", "L": "\u2028", "P": "\u2029",
}
HEX_ESCAPE_LENGTHS = {"x": 2, "u": 4, "U": 8}
# Plain scalars YAML (1.1 as in PyYAML, or the 1.2 core schema) resolves to a non-string.
NON_STRING_PLAIN_RE = re.compile(
    r"~|null|Null|NULL"
    r"|(?i:true|false|yes|no|on|off)"
    r"|[-+]?(?:0|[1-9][0-9_]*)"
    r"|0x[0-9a-fA-F_]+|0o?[0-7_]+|0b[01_]+"
    r"|[-+]?[1-9][0-9_]*(?::[0-5]?[0-9])+(?:\.[0-9_]*)?"
    r"|[-+]?(?:\.[0-9]+|[0-9][0-9_]*(?:\.[0-9_]*)?)(?:[eE][-+]?[0-9]+)?"
    r"|[-+]?\.(?:inf|Inf|INF)|\.(?:nan|NaN|NAN)"
    r"|[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}(?:(?:[Tt]|[ \t]+)[0-9].*)?"
)


def _indent_of(line: str, lineno: int) -> int:
    stripped = line.lstrip(" ")
    if stripped.startswith("\t"):
        raise FrontmatterError(lineno, "tab used for indentation (YAML allows spaces only)")
    return len(line) - len(stripped)


def _is_skippable(line: str) -> bool:
    stripped = line.strip()
    return not stripped or stripped.startswith("#")


def _unescape_double(body: str, lineno: int) -> str:
    out: list[str] = []
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\":
            esc = body[i + 1]
            if esc in HEX_ESCAPE_LENGTHS:
                digits = body[i + 2 : i + 2 + HEX_ESCAPE_LENGTHS[esc]]
                if len(digits) != HEX_ESCAPE_LENGTHS[esc] or not re.fullmatch(r"[0-9a-fA-F]+", digits):
                    raise FrontmatterError(lineno, f"invalid escape '\\{esc}{digits}' in double-quoted value")
                out.append(chr(int(digits, 16)))
                i += 2 + len(digits)
                continue
            if esc not in DOUBLE_QUOTE_ESCAPES:
                raise FrontmatterError(lineno, f"unsupported escape '\\{esc}' in double-quoted value")
            out.append(DOUBLE_QUOTE_ESCAPES[esc])
            i += 2
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _check_plain(text: str, lineno: int) -> None:
    if ": " in text or text.endswith(":"):
        raise FrontmatterError(lineno, f"unquoted value contains ': ', which YAML rejects; quote it: {text!r}")


def _strip_comment(text: str) -> str:
    match = re.search(r"[ \t]#", text)
    return text[: match.start()].rstrip() if match else text


def _block_scalar(
    lines: list[tuple[int, str]], pos: int, parent_indent: int, header: re.Match[str], lineno: int
) -> tuple[str, int]:
    """Read a `|` or `>` block scalar starting at lines[pos]. Returns (text, next pos)."""
    style, indicators = header.group(1), header.group(2) or ""
    chomp = "+" if "+" in indicators else "-" if "-" in indicators else ""
    digits = [c for c in indicators if c.isdigit()]
    content_indent = parent_indent + int(digits[0]) if digits else None

    raw: list[str] = []
    while pos < len(lines):
        num, line = lines[pos]
        if not line.strip():
            raw.append("")
            pos += 1
            continue
        indent = _indent_of(line, num)
        if indent <= parent_indent:
            break
        if content_indent is None:
            content_indent = indent
        if indent < content_indent:
            raise FrontmatterError(num, "block scalar line is indented less than its first line")
        raw.append(line[content_indent:])
        pos += 1

    # Trailing blank lines are handled by chomping, not kept as content.
    trailing = 0
    while raw and raw[-1] == "":
        raw.pop()
        trailing += 1
    if not raw:
        raise FrontmatterError(lineno, "empty block scalar")

    if style == "|":
        text = "\n".join(raw)
    else:
        # Folding: leading blank lines stay line breaks; a single break between two
        # normal lines becomes a space; k blank lines become k breaks; next to a
        # more-indented line the break itself is kept too (k + 1 breaks).
        text = ""
        start = 0
        while raw[start] == "":
            text += "\n"
            start += 1
        prev: str | None = None
        blanks = 0
        for line in raw[start:]:
            if line == "":
                blanks += 1
                continue
            if prev is not None:
                if line.startswith((" ", "\t")) or prev.startswith((" ", "\t")):
                    text += "\n" * (blanks + 1)
                else:
                    text += "\n" * blanks if blanks else " "
            text += line
            prev, blanks = line, 0
    if chomp == "-":
        return text, pos
    if chomp == "+":
        return text + "\n" * (trailing + 1), pos
    return text + "\n", pos


def _plain_continuation(lines: list[tuple[int, str]], pos: int, parent_indent: int, first: str) -> tuple[str, int]:
    """A plain scalar may continue on more-indented lines; YAML folds them with spaces."""
    parts = [first]
    while pos < len(lines):
        num, line = lines[pos]
        if not line.strip():
            parts.append("")
            pos += 1
            continue
        if _indent_of(line, num) <= parent_indent:
            break
        stripped = line.strip()
        if stripped.startswith("#"):
            # A comment ends the scalar; a later more-indented line is then an error.
            break
        text = _strip_comment(stripped)
        _check_plain(text, num)
        parts.append(text)
        pos += 1
        if text != stripped:
            break  # an inline comment ends the scalar too
    while parts and parts[-1] == "":
        parts.pop()
    folded = parts[0]
    for prev, part in zip(parts, parts[1:]):
        folded += "\n" if part == "" else ("" if prev == "" else " ") + part
    return folded, pos


def _parse_mapping(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[dict[str, Value], int]:
    result: dict[str, Value] = {}
    while pos < len(lines):
        num, line = lines[pos]
        if _is_skippable(line):
            pos += 1
            continue
        line_indent = _indent_of(line, num)
        if line_indent < indent:
            break
        if line_indent > indent:
            raise FrontmatterError(num, "unexpected indentation")
        content = line[indent:]
        match = KEY_RE.match(content)
        if not match:
            raise FrontmatterError(num, f"invalid frontmatter line {line!r} (expected 'key: value')")
        key, rest = match.group(1), (match.group(2) or "").strip()
        if key in result:
            raise FrontmatterError(num, f"duplicate key {key!r}")
        pos += 1

        if rest == "" or rest.startswith("#"):
            # Either a nested collection on the following lines, or an empty (null) value.
            nxt = pos
            while nxt < len(lines) and _is_skippable(lines[nxt][1]):
                nxt += 1
            if nxt < len(lines) and _indent_of(lines[nxt][1], lines[nxt][0]) > indent:
                child_num, child_line = lines[nxt]
                child_indent = _indent_of(child_line, child_num)
                if child_line.strip().startswith("- ") or child_line.strip() == "-":
                    while nxt < len(lines) and (
                        _is_skippable(lines[nxt][1]) or _indent_of(lines[nxt][1], lines[nxt][0]) > indent
                    ):
                        nxt += 1
                    result[key] = Value("", num, "list")
                    pos = nxt
                else:
                    mapping, pos = _parse_mapping(lines, nxt, child_indent)
                    result[key] = Value(mapping, num, "map")
            else:
                result[key] = Value("", num, "null")
            continue

        header = BLOCK_HEADER_RE.match(rest)
        if header:
            text, pos = _block_scalar(lines, pos, indent, header, num)
            result[key] = Value(text, num, "str")
        elif rest.startswith('"'):
            quoted = DOUBLE_QUOTED_RE.match(rest)
            if not quoted:
                raise FrontmatterError(num, "unterminated or multi-line double-quoted value (not supported)")
            result[key] = Value(_unescape_double(quoted.group(1), num), num, "str")
        elif rest.startswith("'"):
            quoted = SINGLE_QUOTED_RE.match(rest)
            if not quoted:
                raise FrontmatterError(num, "unterminated or multi-line single-quoted value (not supported)")
            result[key] = Value(quoted.group(1).replace("''", "'"), num, "str")
        elif rest.startswith(("[", "{")):
            result[key] = Value(rest, num, "flow")
        elif rest.startswith(("&", "*", "!", "@", "`", "%", "- ")):
            raise FrontmatterError(num, f"unsupported YAML syntax in value {rest!r}")
        else:
            text = _strip_comment(rest)
            _check_plain(text, num)
            if text == rest:
                text, pos = _plain_continuation(lines, pos, indent, text)
            result[key] = Value(text, num, "plain")
    return result, pos


def parse_frontmatter(text: str) -> dict[str, Value]:
    """Parse SKILL.md frontmatter. Raises FrontmatterError (with a file line number)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise FrontmatterError(1, "missing opening YAML frontmatter delimiter '---'")
    end_idx = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end_idx is None:
        raise FrontmatterError(1, "missing closing YAML frontmatter delimiter '---'")
    body = [(i + 1, lines[i]) for i in range(1, end_idx)]
    result, pos = _parse_mapping(body, 0, 0)
    if pos < len(body):
        num, line = body[pos]
        raise FrontmatterError(num, f"invalid frontmatter line {line!r}")
    return result


def string_problem(value: Value) -> str | None:
    """Why a frontmatter value is not a non-empty YAML string, or None if it is one."""
    if value.kind == "map" or (value.kind == "flow" and str(value.value).startswith("{")):
        return "must be a string, not a mapping"
    if value.kind in ("list", "flow"):
        return "must be a string, not a list"
    if value.kind == "null":
        return "is empty"
    if value.kind == "plain" and NON_STRING_PLAIN_RE.fullmatch(str(value.value)):
        return f"value {value.value} is not a string in YAML; quote it"
    return None


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def json_key_line(text: str, key: str, start: int = 1) -> int | None:
    """1-based line of the first `"key":` at or after line start, for path:line messages."""
    needle = re.compile(r'"' + re.escape(key) + r'"\s*:')
    for lineno, line in enumerate(text.splitlines(), start=1):
        if lineno >= start and needle.search(line):
            return lineno
    return None


def where(path_rel: str, text: str, key: str, start: int = 1) -> str:
    line = json_key_line(text, key, start)
    return f"{path_rel}:{line}" if line else path_rel


def load_json(path: Path, root: Path, errors: list[str]) -> tuple[dict | None, str]:
    text = path.read_text(encoding="utf-8")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        errors.append(f"{rel(path, root)}:{exc.lineno}: invalid JSON ({exc.msg})")
        return None, text
    if not isinstance(data, dict):
        errors.append(f"{rel(path, root)}: top level must be a JSON object")
        return None, text
    return data, text


def unfenced_lines(text: str):
    """Yield (line number, line) for Markdown lines outside fenced code blocks."""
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
        if active_fence is None:
            yield lineno, line


def link_targets(text: str):
    """Yield (line number, target) for Markdown links outside code."""
    for lineno, line in unfenced_lines(text):
        for match in LINK_RE.finditer(INLINE_CODE_RE.sub("", line)):
            yield lineno, match.group(1).strip()


def check_references(skill_dir: Path, root: Path, skill_text: str, errors: list[str]) -> None:
    """Every file in references/ sits directly in it and is linked from SKILL.md."""
    references = skill_dir / "references"
    if not references.is_dir():
        return
    linked = {(skill_dir / target.split("#", 1)[0]).resolve() for _, target in link_targets(skill_text)}
    for path in sorted(p for p in references.rglob("*") if p.is_file()):
        if path.parent != references:
            errors.append(f"{rel(path, root)}: references must be one level deep")
        elif path.resolve() not in linked:
            errors.append(f"{rel(path, root)}: not linked from SKILL.md")


def check_links(md_file: Path, root: Path, errors: list[str]) -> None:
    text = md_file.read_text(encoding="utf-8")
    md_rel = rel(md_file, root)
    parts = md_file.relative_to(root).parts
    # A skill is installed by copying its folder, so its links must not leave it.
    skill_dir = root / parts[0] / parts[1] if parts[0] == "skills" and len(parts) > 2 else None
    for lineno, target in link_targets(text):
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
            errors.append(f"{md_rel}:{lineno}: absolute link path not allowed -> {target}")
            continue
        resolved = (md_file.parent / path_part).resolve()
        if not resolved.is_relative_to(root):
            errors.append(f"{md_rel}:{lineno}: link escapes repository root -> {target}")
            continue
        if skill_dir and not resolved.is_relative_to(skill_dir):
            errors.append(f"{md_rel}:{lineno}: link leaves the skill folder -> {target}")
            continue
        if not resolved.exists():
            errors.append(f"{md_rel}:{lineno}: broken link -> {target}")


def check_repo_hygiene(root: Path, errors: list[str]) -> None:
    """Reject unsafe symlinks and hidden/bidirectional Unicode (Trojan Source / prompt steganography)."""
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        path_rel = rel(path, root)
        if path.is_symlink():
            if not path.resolve().is_relative_to(root):
                errors.append(f"{path_rel}: symlink escapes repository root")
            else:
                errors.append(f"{path_rel}: symlinks are not permitted in plugin/skill repository")
            continue
        if not path.is_file():
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            continue
        # Split on '\n' rather than str.splitlines() so U+2028/U+2029 and control
        # characters like \x0b/\x0c are preserved and reported on their real lines.
        for lineno, line in enumerate(text.split("\n"), start=1):
            for match in HIDDEN_UNICODE_RE.finditer(line):
                errors.append(
                    f"{path_rel}:{lineno}: disallowed hidden/bidirectional Unicode U+{ord(match.group(0)):04X}"
                )
            for ch in line:
                if ord(ch) < 32 and ch not in ("\t", "\r", "\n"):
                    errors.append(f"{path_rel}:{lineno}: disallowed control character U+{ord(ch):04X}")


def check_plugin_json(path: Path, root: Path, errors: list[str]) -> dict | None:
    """Check the root plugin.json against the Agent Plugins 1.0.0 schema."""
    data, text = load_json(path, root, errors)
    if data is None:
        return None
    path_rel = rel(path, root)
    for key in data:
        if key not in PLUGIN_JSON_KEYS:
            errors.append(
                f"{where(path_rel, text, key)}: key {key!r} is not in the Agent Plugins 1.0.0 schema "
                f"(allowed: {', '.join(sorted(PLUGIN_JSON_KEYS))})"
            )
    if data.get("$schema") != EXPECTED_SCHEMA:
        errors.append(f"{where(path_rel, text, '$schema')}: $schema must be {EXPECTED_SCHEMA!r}")
    # name is required by the schema; version and description by this repo's drift checks.
    for field in ("name", "version", "description"):
        if field not in data:
            errors.append(f"{path_rel}: missing {field!r}")
    for field in PLUGIN_JSON_STRING_KEYS:
        if field in data and (not isinstance(data[field], str) or not data[field].strip()):
            errors.append(f"{where(path_rel, text, field)}: {field!r} must be a non-empty string")
    name = data.get("name")
    if isinstance(name, str) and name and (len(name) > 64 or not PLUGIN_NAME_RE.match(name)):
        errors.append(f"{where(path_rel, text, 'name')}: invalid name {name!r}")
    author = data.get("author")
    if author is not None:
        if not isinstance(author, dict):
            errors.append(f"{where(path_rel, text, 'author')}: 'author' must be an object")
        else:
            author_line = json_key_line(text, "author") or 1
            for key, val in author.items():
                if key not in AUTHOR_KEYS:
                    errors.append(
                        f"{where(path_rel, text, key, author_line)}: author key {key!r} is not in the schema "
                        f"(allowed: email, name, url)"
                    )
                elif not isinstance(val, str):
                    errors.append(f"{where(path_rel, text, key, author_line)}: author {key!r} must be a string")
    keywords = data.get("keywords")
    if keywords is not None and (
        not isinstance(keywords, list) or not all(isinstance(k, str) for k in keywords)
    ):
        errors.append(f"{where(path_rel, text, 'keywords')}: 'keywords' must be a list of strings")
    extensions = data.get("extensions")
    if extensions is not None and (
        not isinstance(extensions, dict) or not all(isinstance(v, dict) for v in extensions.values())
    ):
        errors.append(f"{where(path_rel, text, 'extensions')}: 'extensions' must map namespaces to objects")
    return data


def check_claude_plugin_json(path: Path, root: Path, plugin_data: dict | None, errors: list[str]) -> None:
    """Check .claude-plugin/plugin.json and that it has not drifted from plugin.json."""
    data, text = load_json(path, root, errors)
    if data is None:
        return
    path_rel = rel(path, root)
    for field in ("name", "version", "description"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            errors.append(f"{where(path_rel, text, field)}: missing or invalid {field!r}")
    if plugin_data is None:
        return
    for field in SHARED_MANIFEST_FIELDS:
        if field not in data and field not in plugin_data:
            continue
        mine, theirs = data.get(field), plugin_data.get(field)
        if mine != theirs:
            errors.append(
                f"{where(path_rel, text, field)}: {field!r} differs from plugin.json "
                f"({json.dumps(mine)} != {json.dumps(theirs)})"
            )


def check_marketplace(path: Path, root: Path, plugin_data: dict | None, errors: list[str]) -> None:
    """Check the Claude Code marketplace file and that it lists this plugin by its own name."""
    data, text = load_json(path, root, errors)
    if data is None:
        return
    path_rel = rel(path, root)
    plugin_name = plugin_data.get("name") if plugin_data else None

    name = data.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name):
        errors.append(f"{where(path_rel, text, 'name')}: missing or invalid marketplace 'name' {name!r}")
    elif name in RESERVED_MARKETPLACE_NAMES or name.startswith("claudeai-"):
        errors.append(f"{where(path_rel, text, 'name')}: marketplace name {name!r} is reserved")
    owner = data.get("owner")
    if not isinstance(owner, dict) or not isinstance(owner.get("name"), str) or not owner["name"].strip():
        errors.append(f"{path_rel}: missing 'owner' object with a 'name'")

    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        errors.append(f"{where(path_rel, text, 'plugins')}: 'plugins' must be a non-empty list")
        return
    entry_names: list[str] = []
    root_mismatch = False
    for i, entry in enumerate(plugins):
        if not isinstance(entry, dict):
            errors.append(f"{path_rel}: plugins[{i}] must be an object")
            continue
        entry_name = entry.get("name")
        if not isinstance(entry_name, str) or not NAME_RE.match(entry_name):
            errors.append(f"{path_rel}: plugins[{i}] missing or invalid 'name' {entry_name!r}")
            continue
        entry_names.append(entry_name)
        source = entry.get("source")
        if isinstance(source, str):
            # Relative sources: "." (the marketplace root itself) or a path starting
            # with "./" that does not use ".." and resolves inside the repository.
            if source != "." and (not source.startswith("./") or ".." in Path(source).parts):
                errors.append(
                    f"{path_rel}: plugins[{i}] source {source!r} must be '.' or start with './', "
                    f"and must not use '..'"
                )
                continue
            resolved = (root / source).resolve()
            if not resolved.is_relative_to(root) or not resolved.is_dir():
                errors.append(f"{path_rel}: plugins[{i}] source {source!r} is not a directory in the repo")
                continue
            if resolved == root and plugin_data:
                if plugin_name and entry_name != plugin_name:
                    root_mismatch = True
                    errors.append(
                        f"{path_rel}: plugins[{i}] name ({entry_name!r}) != plugin.json name ({plugin_name!r})"
                    )
                for field in ("description", "version"):
                    if field in entry and entry[field] != plugin_data.get(field):
                        errors.append(
                            f"{path_rel}: plugins[{i}] {field!r} differs from plugin.json "
                            f"({json.dumps(entry[field])} != {json.dumps(plugin_data.get(field))})"
                        )
        elif not isinstance(source, dict):
            errors.append(f"{path_rel}: plugins[{i}] missing 'source'")
    if len(entry_names) != len(set(entry_names)):
        errors.append(f"{path_rel}: duplicate plugin entry names")
    if plugin_name and plugin_name not in entry_names and not root_mismatch:
        errors.append(f"{path_rel}: no plugin entry named {plugin_name!r} (the plugin.json name)")


def check_skill(skill_dir: Path, root: Path, plugin_version: str | None, errors: list[str]) -> None:
    skill_md = skill_dir / "SKILL.md"
    md_rel = rel(skill_md, root)
    if not skill_md.exists():
        errors.append(f"{rel(skill_dir, root)}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    line_count = len(text.splitlines())
    if line_count > 500:
        errors.append(f"{md_rel}: {line_count} lines exceeds 500-line guideline")
    byte_count = len(skill_md.read_bytes())
    if byte_count >= MAX_SKILL_MD_BYTES:
        errors.append(
            f"{md_rel}: {byte_count} bytes; keep it under {MAX_SKILL_MD_BYTES} (Codex cuts plugin skills there)"
        )
    check_references(skill_dir, root, text, errors)
    try:
        fields = parse_frontmatter(text)
    except FrontmatterError as exc:
        errors.append(f"{md_rel}:{exc.line}: {exc}")
        return

    for key, value in fields.items():
        if key not in ALLOWED_FRONTMATTER_KEYS:
            errors.append(
                f"{md_rel}:{value.line}: unknown frontmatter key {key!r} "
                f"(the Agent Skills spec allows only: {', '.join(ALLOWED_FRONTMATTER_KEYS)})"
            )
    for key in ("name", "description"):
        if key not in fields:
            errors.append(f"{md_rel}: missing frontmatter {key!r}")
    for key in STRING_FRONTMATTER_KEYS:
        if key in fields and (problem := string_problem(fields[key])):
            if key == "allowed-tools" and "not a list" in problem:
                problem += " (the Agent Skills spec requires a space-separated string)"
            errors.append(f"{md_rel}:{fields[key].line}: {key} {problem}")

    if "name" in fields and fields["name"].kind in ("str", "plain"):
        name = str(fields["name"].value)
        if name != skill_dir.name:
            errors.append(
                f"{md_rel}:{fields['name'].line}: frontmatter name {name!r} != directory {skill_dir.name!r}"
            )
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{md_rel}:{fields['name'].line}: invalid name {name!r}")
    if "description" in fields and fields["description"].kind in ("str", "plain"):
        desc = str(fields["description"].value)
        if len(desc) > 1024:
            errors.append(f"{md_rel}:{fields['description'].line}: description length {len(desc)} > 1024")
    if "compatibility" in fields and fields["compatibility"].kind in ("str", "plain"):
        compat = str(fields["compatibility"].value)
        if len(compat) > 500:
            errors.append(f"{md_rel}:{fields['compatibility'].line}: compatibility length {len(compat)} > 500")

    metadata = fields.get("metadata")
    skill_version: str | None = None
    if metadata is not None:
        if metadata.kind == "flow" and str(metadata.value).startswith("{"):
            errors.append(
                f"{md_rel}:{metadata.line}: metadata: use a block mapping (flow mappings are not supported)"
            )
        elif metadata.kind != "map":
            errors.append(f"{md_rel}:{metadata.line}: metadata must be a mapping of string keys to string values")
        else:
            for key, value in metadata.value.items():  # type: ignore[union-attr]
                if problem := string_problem(value):
                    errors.append(f"{md_rel}:{value.line}: metadata.{key} {problem}")
                elif key == "version":
                    skill_version = str(value.value)
            if plugin_version and skill_version and skill_version != plugin_version:
                errors.append(
                    f"{md_rel}:{metadata.value['version'].line}: metadata.version ({skill_version}) "  # type: ignore[index]
                    f"!= plugin.json version ({plugin_version})"
                )


def check_changelog(root: Path, plugin_version: str | None, errors: list[str]) -> None:
    """CHANGELOG.md must have a `## <version>` heading for the plugin.json version."""
    path = root / "CHANGELOG.md"
    if not path.exists():
        errors.append("Missing CHANGELOG.md")
        return
    if plugin_version is None:
        return  # plugin.json's own checks already report the missing or bad version
    # "## 1.2.0", "## 1.2.0 - <date>" or Keep a Changelog's "## [1.2.0] - <date>",
    # outside fenced code blocks (an example heading in a code block doesn't count).
    version = re.escape(plugin_version)
    heading = re.compile(rf"^## (?:\[{version}\]|{version})(?:\s|$)")
    text = path.read_text(encoding="utf-8")
    if not any(heading.match(line) for _, line in unfenced_lines(text)):
        errors.append(f"CHANGELOG.md has no '## {plugin_version}' heading for the plugin.json version")


def markdown_files(root: Path) -> list[Path]:
    files = [root / name for name in LINK_SCAN_FILES if (root / name).exists()]
    for folder in LINK_SCAN_DIRS:
        if (root / folder).is_dir():
            files.extend(sorted((root / folder).rglob("*.md")))
    return files


def validate(root: Path = ROOT) -> tuple[list[str], int]:
    """Run every check on the repository at root. Returns (errors, markdown files checked)."""
    root = root.resolve()
    errors: list[str] = []

    # 1. Root plugin.json (Agent Plugins 1.0)
    plugin_path = root / "plugin.json"
    plugin_data: dict | None = None
    if not plugin_path.exists():
        errors.append("Missing root plugin.json")
    else:
        plugin_data = check_plugin_json(plugin_path, root, errors)
    plugin_version = plugin_data.get("version") if plugin_data else None
    if not isinstance(plugin_version, str):
        plugin_version = None

    # 2. .claude-plugin/plugin.json, including drift from plugin.json
    claude_plugin_path = root / ".claude-plugin" / "plugin.json"
    if claude_plugin_path.exists():
        check_claude_plugin_json(claude_plugin_path, root, plugin_data, errors)

    # 3. .claude-plugin/marketplace.json (Claude Code marketplace)
    marketplace_path = root / ".claude-plugin" / "marketplace.json"
    if marketplace_path.exists():
        check_marketplace(marketplace_path, root, plugin_data, errors)
    else:
        errors.append("Missing .claude-plugin/marketplace.json (the README's Claude Code install needs it)")

    # 4. skills/*/SKILL.md
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        errors.append("Missing skills/ directory")
    else:
        skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
        if not skill_dirs:
            errors.append("No skill directories found under skills/")
        for skill_dir in skill_dirs:
            check_skill(skill_dir, root, plugin_version, errors)

    # 5. CHANGELOG.md covers the plugin.json version
    check_changelog(root, plugin_version, errors)

    # 6. Relative links across Markdown files
    md_files = markdown_files(root)
    for md_file in md_files:
        check_links(md_file, root, errors)

    # 7. Repository hygiene (no symlinks or hidden/bidi Unicode)
    check_repo_hygiene(root, errors)

    return errors, len(md_files)


def main() -> int:
    errors, checked_md = validate(ROOT)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"Validation passed ({checked_md} markdown files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
