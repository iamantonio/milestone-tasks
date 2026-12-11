You are reviewing task m1-01 of milestone-tasks (the source repo of the `milestone-tasks` agent skill). Review only this task's changes.

## Inspect the changes
Run:
```bash
git diff 32ce403..560fb6d
```

## Read first
- Design doc: `docs/improvements-research.md` (improvements **#3** and **#11**, and the inspection findings in section 2)
- Task spec: `docs/tasks/m1-01-mode2-handoff-order.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas` and the `m1-01` entry)

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] In SKILL.md Mode 2, the commit step comes after the task file and `docs/progress.md` updates. The step order is visible in the numbered list.
- [ ] Mode 2 records `Base: <commit>` when the task is set to `in progress`. The review prompt and the template use `git diff <base>..<head>` (keeping `git show <commit>` as the single-commit shorthand).
- [ ] Mode 2 says where the review prompt file goes so the quoted range stays stable: either left uncommitted or committed separately as `m<N>-<NN> (review prompt)`.
- [ ] Mode 4 uses the same order: update the docs, then commit.
- [ ] SKILL.md says to tick `[x]` only for criteria verified with quoted evidence. Example m1-01 has 4 ticked boxes.
- [ ] `python3 scripts/validate.py` passes, and `wc -l skills/milestone-tasks/SKILL.md` is under 500.

## Design constraints that must hold
> The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
> SKILL.md frontmatter may use only the Agent Skills spec keys: `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`.

## Review focus
Task-specific risks:
- The wording must work without git: the "list of files" fallback must still read correctly.
- The review prompt must not quote a commit hash that a later commit makes stale.
- Mode 2 and Mode 4 must not contradict each other.
- README was reworded in three places (workflow diagram nodes D/E and the `next` description) because they became false; confirm that stays within the task's one-line-fix allowance in spirit.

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
