You are reviewing task m<N>-<NN> of <project>. Review only this task's changes.

## Inspect the changes
Run:
```bash
git diff <base>..<head>
```
*(Use quoted hashes, not `HEAD`. If the range is a single commit, `git show <commit>` is equivalent. Without git, inspect these files directly: `<file list>`.)*

## Read first
- Design doc: `docs/<design>.md` (sections: `<relevant sections>`)
- Task spec: `docs/tasks/m<N>-<NN>-<slug>.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas` and the `m<N>-<NN>` entry)

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] <copied criterion 1>
- [ ] <copied criterion 2>

## Design constraints that must hold
> <quoted constraint from docs/<design>.md>

## Review focus
Task-specific risks:
- <copied from task's Review focus>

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
Report only — do not edit source code, tests, or task specs unless asked.
