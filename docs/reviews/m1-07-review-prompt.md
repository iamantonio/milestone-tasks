You are reviewing task m1-07 of milestone-tasks (the source repo of the `milestone-tasks` agent skill). Review only this task's changes.

## Inspect the changes
Run:
```bash
git show 6ada092
```
(Equivalent to `git diff 83a21b4..6ada092`.)

## Read first
- Design doc: `docs/improvements-research.md` (improvement **#5**)
- Task spec: `docs/tasks/m1-07-release-prep.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas`, the `m1-07` entry with the owner-run steps, and the `Milestone 1 complete` summary)
- The entries for m1-01 to m1-06 in `docs/progress.md`, and `git log --format='%h %s' 187e3e0^..83a21b4`, to check the changelog against what actually shipped
- Previous review whose nit 3 this task picks up: `docs/reviews/m1-05-review.md`

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] All version fields read `1.2.0` (`plugin.json`, `.claude-plugin/plugin.json`, SKILL.md `metadata.version`; `.claude-plugin/marketplace.json` has no version), and `python3 scripts/validate.py` passes.
- [ ] `CHANGELOG.md` has a `## 1.2.0` section that lists every m1 change.
- [ ] SECURITY.md lists `1.2.x` as supported.
- [ ] The progress log entry contains the exact owner-run commands, each in its own code block: tag `v1.2.0`; push the tag; create the release; verify the tag with `git ls-remote --tags origin v1.2.0`; set the seven topics via `gh api -X PUT repos/iamantonio/milestone-tasks/topics`.
- [ ] No tag, release or topic change was made by the agent: `git tag` and `git ls-remote --tags origin` are empty. **Do not run any of the owner-run commands yourself.** You may check their syntax with `--help` only.
- [ ] `python3 -m unittest discover -s tests -v` passes, including the new `ChangelogTests`.

If you run `claude plugin validate .`, set `HOME` to a throwaway directory first.

## Design constraints that must hold
> Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead. Tasks only prepare it.
> The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
> SKILL.md `metadata.version` must stay a quoted YAML string.
> Scope: `CHANGELOG.md` (new); the three version fields; `SECURITY.md` supported-versions table; `README.md:8` wording only; optionally a `CHANGELOG.md` heading check in `scripts/validate.py`.

## Review focus
Task-specific risks:
- Versions must stay consistent across all manifests.
- No publish action may slip into the task, including inside the docs as something an agent would run automatically.
- The changelog must be accurate against the actual commits. In particular: are the 1.0.0 and 1.1.0 contents and dates right (neither was ever tagged; 2cd234f's security hardening is listed under 1.1.0), and does 1.2.0 miss or overstate anything from m1-01 to m1-06?
- The owner commands: would they work as written? Tag placement (annotated, on the pulled merged `main`), `gh release create --verify-tag` with notes extracted by `awk` from CHANGELOG.md, and the `gh api -X PUT .../topics -f 'names[]=...'` array syntax (PUT replaces all topics).
- `check_changelog()`: does the heading regex accept `## 1.2.0`, `## 1.2.0 - <date>` and `## [1.2.0]` while rejecting `### 1.2.0`, `## 1.2.01` and a version mentioned only in body text? It now makes `CHANGELOG.md` mandatory; judge whether that is right for this repo. The test fixture writes a `CHANGELOG.md`; check the tests would fail if the check were removed.
- SECURITY.md drops 1.1.x support entirely. Check the reasoning (1.1.x was never released).
- The 1.2.0 intro links to `blob/v1.2.0/docs/progress.md`, which only resolves once the owner pushes the tag.
- The `Milestone 1 complete` summary should carry forward every open item (m2 deferrals, U+2028/U+2029, README tree missing `CHANGELOG.md`).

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
