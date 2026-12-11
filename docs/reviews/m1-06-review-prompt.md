You are reviewing task m1-06 of milestone-tasks (the source repo of the `milestone-tasks` agent skill). Review only this task's changes.

## Inspect the changes
Run:
```bash
git show 94922e9
```
(Equivalent to `git diff 011449c..94922e9`.)

## Read first
- Design doc: `docs/improvements-research.md` (improvement **#8**, and the validator findings in section 2)
- Task spec: `docs/tasks/m1-06-validator-hardening.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas` and the `m1-06` entry)
- Previous review whose nits 2 and 3 this task picks up: `docs/reviews/m1-04-review.md`

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] `python3 -m unittest discover -s tests -v` passes, and the tests cover: a folded `>` and a literal `|` description (accepted); an unknown key such as `argument-hint` (rejected); a non-string `metadata` value (rejected); `compatibility` over 500 characters (rejected); an unknown key in `plugin.json` (rejected); a mismatched `description` or `keywords` between the manifests (rejected); a broken link in `docs/` (rejected).
- [ ] `python3 scripts/validate.py` passes on the repo, after resolving the `keywords` drift ("copilot") in a direction the log entry justifies.
- [ ] The CI workflow runs the unit tests. Actions stay pinned by SHA and `permissions: contents: read` is unchanged.
- [ ] `pip` and `requirements` appear nowhere new.

If you run `claude plugin validate .`, set `HOME` to a throwaway directory first.

## Design constraints that must hold
> The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
> SKILL.md frontmatter may use only the Agent Skills spec keys: `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`.
> Out of scope: new third-party dependencies (stdlib only); the official `claude plugin validate` and `skills-ref` CI job (m2).

## Review focus
Task-specific risks:
- The parser must not have false negatives on the real SKILL.md, and quoted values containing `:` must parse correctly. Try your own YAML edge cases against `validate.parse_frontmatter` (PyYAML, if installed, is a good oracle; it is only an optional cross-check in the tests, never a dependency). Look at block-scalar folding and chomping, plain values continued on indented lines, inline `#` comments, and `#` inside quotes or URLs.
- The non-string detection (`NON_STRING_PLAIN_RE`): does it flag what YAML resolves to null/bool/number/date, and does it wrongly flag strings such as `1.1.0` or `v2`?
- New strictness that real clients don't share: unquoted `: ` in a value is rejected, every frontmatter value must be a string (e.g. `allowed-tools` as a YAML list fails), and duplicate keys fail. Judge whether any of these would block a valid skill.
- Error messages must keep the `path:line` style, including JSON errors (line of the key).
- Manifest drift now compares eight shared fields, plus the root marketplace entry's `description`/`version`. Check this won't fight m1-07's version bump.
- `.claude-plugin/plugin.json` gained `"copilot"`; it is outside the task's Scope list but required by criterion 2. Check the log's reasoning.
- Fixtures are built in a temp dir from `tests/test_validate.py` instead of committed under `tests/fixtures/` (the Scope allowed either). Check the reasoning (no stray SKILL.md for installers to discover) and that the tests would fail if a check were removed.
- The CI hardening from commit `2cd234f` must not regress.

Always check:
- Correctness bugs and edge cases
- Error handling
- Data loss or destructive operations
- Secrets or personal data in code or logs
- Tests that actually test the intended behavior
- Scope creep beyond the task's `## Scope`
- Code or assumptions that later tasks will trip over

## Output format
Report findings ranked by severity (`blocker`, `should-fix`, `nit`). For each finding include:
- `file:line`
- What is wrong
- Concrete failure scenario
- Suggested fix

End with a verdict: **approve**, or **approve once the blockers are fixed**.
Report only — do not edit any files unless asked.
