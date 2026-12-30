# Mode 5: status (`/milestone-tasks status` or `/milestone-tasks` alone)

Read-only snapshot — never triggers the fresh-context refusal and never modifies files.

1. Read `docs/progress.md` and scan `docs/tasks/` (and `docs/reviews/` if present).
2. Report concisely:
   - Current milestone progress (`done` / total).
   - Any `docs/reviews/m<N>-plan-review.md` for an active or unstarted milestone with unresolved `blocker` or `should-fix` findings (verdict `approve once the blockers are fixed`, or `changes requested` / findings not yet marked resolved in `docs/progress.md`), noting the file, verdict, finding counts, and suggesting fixing the plan (and re-running `/milestone-tasks review m<N>` for blockers) before running tasks.
   - Any `in progress` task (noting checkpoint details) or `blocked` task (with reason).
   - Tasks with `pending` or `changes requested` reviews (with the matching `/milestone-tasks review <task id>` or `/milestone-tasks fix <task id>` command).
   - Next unblocked `todo` task(s) and the exact kickoff line to paste into a fresh session.
