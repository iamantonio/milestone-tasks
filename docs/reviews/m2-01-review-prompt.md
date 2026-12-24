You are reviewing task m2-01 of milestone-tasks (an agent skill written in Markdown). Review only this task's changes.

## Inspect the changes
```bash
git diff f004644..b1ee3c0
```

## Read first
- Task spec: `docs/tasks/m2-01-run-a-milestone.md`
- `skills/milestone-tasks/SKILL.md`, in full: the new text must agree with every other mode
- `docs/progress.md`: Codebase Patterns & Gotchas, and the m2-01 entry

## Acceptance criteria to verify
Inspect commands before running them. Re-run where possible, using throwaway repos outside this one:
- [ ] A run takes a pending review with a planted blocker through review, fix and re-review in separate subagents, then does the next task.
- [ ] A run stops at a task that needs the owner, leaves a clean tree, and the same command finishes the milestone once the owner answers.
- [ ] A run refuses to start when a task file in the table is missing.
- [ ] `plan` commits only the files it wrote and points the Finish rule at an existing `CLAUDE.md` rule.
- [ ] `python3 scripts/validate.py` and `python3 -m unittest discover -s tests` pass, and SKILL.md stays under 500 lines.

## Design constraints that must hold
- Never review your own task in the session that built or fixed it.
- Zero dependencies; SKILL.md frontmatter uses only the six Agent Skills keys; versions agree everywhere.
- The example under `examples/url-shortener/` stays consistent with the skill.
- Publishing needs the owner's explicit go-ahead.

## Review focus
- Any path where a run could push, merge, deploy or approve its own work without the user having asked for it.
- A Finish rule that pushes or merges: this was never tried. Try one against a local bare remote.
- Contradictions between Mode 6 and Modes 2 to 4 on status, commits and who writes the review prompt.
- States in which a run could loop, skip a review, or refuse to resume.
- README, CHANGELOG and SECURITY claims that go beyond what the skill does.

Always check: correctness and edge cases; error handling; data loss or destructive operations; secrets or personal data; tests that test the behavior; scope creep; things later tasks will trip over.

## Output format
Findings ranked `blocker`, `should-fix`, `nit`, each with `file:line`, what is wrong, a concrete failure scenario and a suggested fix. End with a verdict: **approve**, or **approve once the blockers are fixed**. Report only; do not edit source code, tests or task specs.
