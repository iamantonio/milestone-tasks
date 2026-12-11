# m1-06 review

Reviewed `git show 94922e9` (equivalent to `git diff 011449c..94922e9`; PR #6, head 124cc05, whose only other commit adds the review prompt) against `docs/tasks/m1-06-validator-hardening.md`, `docs/improvements-research.md` (#8 and section 2), `docs/progress.md` and `docs/reviews/m1-04-review.md`. Official sources re-read live on 2026-12-11: agentskills.io/specification, code.claude.com/docs/en/skills, and the schema at https://agent-plugins.org/schemas/1.0.0/plugin.schema.json. The parser was fuzzed against PyYAML 6.0.3 (about 50 samples), and seven checks were mutated to confirm the tests catch their removal.

## Acceptance criteria (re-verified)
- [x] `python3 -m unittest discover -s tests -v` → `Ran 35 tests` … `OK` (Python 3.13.18, PyYAML present). With `yaml` imports blocked, as on CI's Python → `OK (skipped=2)`. Every listed case has its own test, and each asserts exactly one error: folded `>` / literal `|` accepted, `argument-hint` rejected, `metadata.version: 1.1` rejected, `compatibility` at 501 rejected (and 500 accepted), an unknown `plugin.json` key rejected, `description` and `keywords` drift rejected, and a broken link in `docs/tasks/` rejected.
- [x] `python3 scripts/validate.py` → `Validation passed (32 markdown files checked).`, exit 0. That is 32 files, not the log's 31, because the review-prompt commit added `docs/reviews/m1-06-review-prompt.md`. `claude plugin validate .` (throwaway `HOME`) → `√ Validation passed`.
- [x] CI: `.github/workflows/validate.yml` gains only the step `python3 -m unittest discover -s tests -v`. Both actions remain SHA-pinned, and `persist-credentials: false`, `permissions: contents: read` and `timeout-minutes: 5` are unchanged, so the 2cd234f hardening holds. The PR's `validate` check run on 124cc05 is `completed success`.
- [x] `grep -rnE 'pip|requirements' scripts tests .github` → no matches. Only stdlib imports (`json`, `re`, `sys`, `dataclasses`, `pathlib`, `tempfile`, `shutil`, `unittest`), and `yaml` is an optional import inside the tests only.

## Review-focus checks
- **Spec keys and schema match the live sources.** `ALLOWED_FRONTMATTER_KEYS` is exactly the six fields in the agentskills.io frontmatter table, with `compatibility` "Max 500 characters" and `metadata` "a map from string keys to string values". `PLUGIN_JSON_KEYS` and `AUTHOR_KEYS` match the 1.0.0 schema's `properties` (top level and `author` both `additionalProperties: false`), and `PLUGIN_NAME_RE` is the schema's `name` pattern byte for byte. The schema requires only `$schema` and `name`. Requiring `version` and `description` as well is a repo rule, and the comment at validate.py:447 says so.
- **Parser vs PyYAML.** These all matched: quoted values with `: `, `''` escapes, `#` inside quotes and URLs, `C#`, inline comments, `|`/`>` with `-`/`+`/indent indicators, header comments, nested `metadata`, plain continuation across a blank line, and a block scalar followed by a column-0 comment. The real SKILL.md parses identically. I found no case where an **error-free** parse disagrees with PyYAML on whether a value is a string. The divergences are should-fix 1 and nits 1 and 4.
- **`NON_STRING_PLAIN_RE`.** It flags `~`, `null`, bools (YAML 1.1 yes/no/on/off included), ints, floats, `.inf`/`.nan` and dates. It does not flag `1.1.0`, `v2`, `y`, `-foo` or `100% sure`. It over-flags `1e3` and `2026-1-5`, which PyYAML reads as strings, but that is harmless because the fix is to quote them. Under-flagging is nit 4.
- **New strictness vs real clients.** Duplicate keys and unquoted `: ` are invalid YAML (or rejected by strict loaders), so rejecting them is right, and they were false negatives before. Requiring `allowed-tools` to be a string follows the Agent Skills spec ("Space-separated string"). Claude Code also accepts "a space- or comma-separated string, or a YAML list" (code.claude.com/docs/en/skills), so a list would work there but is non-portable. This blocks nothing in this repo, since SKILL.md has no `allowed-tools`. See nit 3 for the message.
- **`path:line` style.** Kept for frontmatter, links and JSON. JSON decode errors use `exc.lineno`, and key errors use the line of the key. The one wrong line is nit 2.
- **Drift vs m1-07.** No conflict. m1-07's Scope already lists all four version locations (both manifests, the marketplace entry "if it carries a version", and SKILL.md `metadata.version`), and its first criterion relies on exactly this agreement check. The marketplace entry has no `version` today, so only `description` is compared there. A future description edit must touch three files, and the Patterns entry says so.
- **`"copilot"` in `.claude-plugin/plugin.json`.** I agree with the direction. The keyword came in with the Agent Plugins manifest (83364c3), keywords describe the plugin rather than its host, and the task's criterion 2 explicitly left the direction to the log. The other option, dropping `"copilot"` from `plugin.json`, would lose VS Code discoverability for no gain. It touches a file outside the Scope list, but criterion 2 forces that, and the log says so openly. Not a finding.
- **Fixtures in the test file.** The reasoning holds: a committed `tests/fixtures/**/SKILL.md` would be found by `npx skills` and similar scanners as a second skill. The tests have real teeth. With each of these removed in turn, the suite fails: the allowed-key check, the `compatibility` length, the `docs`/`.github` link dirs, `keywords` in the shared fields, the `plugin.json` key check, the `metadata` string check, and the `"."` source acceptance.
- **m1-04 nits 2 and 3.** `"."` is accepted (`test_dot_source_is_the_repo_root`), and a root-entry name mismatch now yields one error, with the "no plugin entry named" error suppressed by `root_mismatch` (`test_root_entry_name_mismatch_is_reported_once`).
- **Security / data.** No network, secrets or destructive operations. The tests write only to `tempfile.TemporaryDirectory()`.

## Findings

No blockers.

### should-fix
1. **scripts/validate.py:206-226 (`_plain_continuation`) and :291-293**: comments in multi-line plain scalars are mishandled, which breaks the module docstring's promise that unsupported YAML is "reported, never silently misread". YAML ends a plain scalar at a comment. The parser instead strips a trailing ` # …` and keeps reading continuation lines, and it takes an indented line starting with `#` as content. Checked against PyYAML:
   - `description: foo # c\n  bar` → PyYAML `ParserError`; ours `'foo bar'`, accepted.
   - `description: foo\n  bar # c\n  baz` → PyYAML `ParserError`; ours `'foo bar baz'`, accepted.
   - `description: foo\n  # c` → PyYAML `'foo'`; ours `'foo # c'`, a misread.
   - *Failure scenario:* someone annotates a wrapped description with an indented comment line (`  # TODO tighten`). `validate.py` passes, and claude.ai upload, `package_skill.py` or any real YAML loader either rejects the file or reads a different description. This is the false-negative class the task set out to remove.
   - *Fix:* in `_plain_continuation`, stop at a line whose stripped text starts with `#`. If the line has an inline ` #` comment, keep the text before it, then stop. Also skip the continuation entirely when the first line (`rest`) had a comment. Any more-indented line after that then hits the existing "unexpected indentation" error. Add the three samples above to `test_parser_matches_pyyaml`, the first two as expected errors.

### nit
1. **scripts/validate.py:178-198 (`_block_scalar`)**: two folded-scalar differences from YAML:
   - Leading blank lines are dropped: `>\n\n  a\n  b` gives `'a b\n'`, but YAML gives `'\na b\n'`.
   - A blank line before a more-indented line loses one `\n`: `>\n  a\n\n    b` gives `'a\n  b\n'`, but YAML gives `'a\n\n  b\n'`.

   Only the value's content and length change, by a character or two, and the string-ness check is unaffected.
   - *Failure scenario:* a description that is exactly at 1024 characters by YAML's count shows as 1023 and passes.
   - *Fix:* in the `>` branch, keep leading empty lines as `\n`, and when the previous line is empty and the current line is more-indented, emit the break the blank line stands for. Add both samples to `test_parser_matches_pyyaml`.
2. **scripts/validate.py:333-344 (`json_key_line`), used at :465 and :469**: an author-key error is attributed to the first `"<key>":` in the file. For `author.name` that is the top-level `"name"` line.
   - *Failure scenario:* `"author": {"name": 3}` reports `plugin.json:3: author 'name' must be a string`, but line 3 is the plugin's own `"name"`.
   - *Fix:* pass a start line to `json_key_line` (search after `where(..., 'author')`'s line), or report the `author` line for all author-key errors.
3. **scripts/validate.py:316-317 and :620-621**: the messages for collections are misleading:
   - A flow mapping is reported as "not a list".
   - `metadata: {a: b}` (valid YAML, a real mapping) is rejected with "metadata must be a mapping".
   - A block or flow list for `allowed-tools` gets "must be a string" with no reason given, though Claude Code accepts a list.

   - *Failure scenario:* a contributor following Claude Code's docs writes `allowed-tools:\n  - Read`, gets "must be a string, not a list", and can't tell whether the validator or their YAML is wrong.
   - *Fix:* distinguish `{` from `[` in `string_problem`. For `metadata` flow mappings, say "use a block mapping (flow mappings are not supported)". For `allowed-tools`, append "the Agent Skills spec requires a space-separated string".
4. **scripts/validate.py:102-110 and :98-100**: these are smaller parser gaps, and both are low impact.
   - `NON_STRING_PLAIN_RE` misses forms PyYAML resolves to int: `0b101` → 5, and base-60 `190:20:30` → 685230. So an unquoted `metadata.build: 0b101` passes but loads as an int.
   - Double-quoted `\u`, `\x`, `\U`, `\e` etc. are rejected as "unsupported escape". This one fails loudly, so it is not a misread, but it rejects valid YAML.
   - *Fix:* add `0b[01_]+` and `[-+]?[1-9][0-9_]*(?::[0-5]?[0-9])+(?:\.[0-9_]*)?` to the regex. Optionally decode `\xNN`/`\uNNNN`/`\UNNNNNNNN` with `chr(int(..., 16))`.
5. **scripts/validate.py:31-32**: the comment says "Claude Code packaging and claude.ai upload fail hard on any other key". Per code.claude.com/docs/en/skills, the hard failure is in "claude.ai skill uploads, the Skills API, and packaging with `package_skill.py`". Claude Code itself accepts many more keys (`argument-hint`, `disable-model-invocation`, `model`, …).
   - *Failure scenario:* a future reader concludes Claude Code itself breaks on `argument-hint` and misjudges why the restriction exists.
   - *Fix:* "claude.ai upload, the Skills API and `package_skill.py` fail hard on any other key (Claude Code itself is more lenient; we stay portable)."

## Not verified
- The CI run of the new unit-test step was read from the check-run API (`validate` `completed success` on 124cc05). I did not open its log to confirm the 2 PyYAML tests skipped there, but I confirmed locally that they skip cleanly when `yaml` can't be imported.
- I did not exercise a real claude.ai upload or `package_skill.py` against the rejected samples. The claims about those come from the Claude Code docs table.

## Verdict
**approve**
