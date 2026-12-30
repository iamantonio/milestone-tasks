# Mode 5: status (`/milestone-tasks status` or `/milestone-tasks` alone)

Read-only snapshot — never triggers the fresh-context refusal and never modifies files.

1. Read `docs/progress.md` and scan `docs/tasks/` (and `docs/reviews/` if present).
2. Report concisely:
   - Current milestone progress (`done` / total).
   - Any `docs/reviews/m<N>-plan-review.md` with unresolved `blocker` or open `should-fix` findings, noting the file, verdict and finding counts. Leave out a milestone whose tasks are all `done`: its plan is already built.
     - **Blockers:** a `blocker` the review lists is **unresolved** until a later plan review no longer lists it, or a dated `docs/progress.md` entry `### <date> — m<N> plan review blockers accepted` names it. Only the user can accept a blocker, and an entry covers only the blockers it names. Report only unresolved ones, and say that `next`, `<task id>` and `run m<N>` stop until the plan is fixed and `/milestone-tasks review m<N>` no longer lists them, or the user accepts them by name.
     - **Should-fix:** open until `docs/progress.md` marks it resolved. It doesn't stop work; suggest fixing the plan first.
   - Any `in progress` task (noting checkpoint details) or `blocked` task (with reason).
   - Tasks with `pending` or `changes requested` reviews (with the matching `/milestone-tasks review <task id>` or `/milestone-tasks fix <task id>` command).
   - Next unblocked `todo` task(s) and the exact kickoff line to paste into a fresh session.
