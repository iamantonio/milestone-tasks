# Mode 5: status (`/milestone-tasks status` or `/milestone-tasks` alone)

Read-only snapshot — never triggers the fresh-context refusal and never modifies files.

1. Read `docs/progress.md` and scan `docs/tasks/` (and `docs/reviews/` if present).
2. Report concisely:
   - Current milestone progress (`done` / total tasks; an `m<N>` row is the milestone's review, not a task).
   - Any `docs/reviews/m<N>-plan-review.md` with unresolved `blocker` or open `should-fix` findings, noting the file, verdict and finding counts. Leave out a milestone whose tasks are all `done`: its plan is already built.
     - **Blockers:** a `blocker` the review lists is **unresolved** until a later plan review no longer lists it, or a dated `docs/progress.md` entry `### <date> — m<N> plan review blockers accepted` names it. Only the user can accept a blocker, and an entry covers only the blockers it names. Report only unresolved ones, and say that `next`, `<task id>` and `run m<N>` stop until the plan is fixed and `/milestone-tasks review m<N>` no longer lists them, or the user accepts them by name.
     - **Should-fix:** open until `docs/progress.md` marks it resolved. It doesn't stop work; suggest fixing the plan first.
   - Any `in progress` task (noting checkpoint details) or `blocked` task (with reason).
   - Tasks with `pending` or `changes requested` reviews, or `done` without one in a milestone that isn't closed (with the matching `/milestone-tasks review <task id>` or `/milestone-tasks fix <task id>` command).
   - **Unfinished milestone review:** one that is due (**Mode 3** in `SKILL.md`), or an `m<N>` row with Review `pending` or `changes requested`, even if the milestone is closed. Its next step depends on that row:
     - **`changes requested`, and a question from its fix is open** (an entry `### <date> — m<N> (checkpoint)` with no milestone fix or milestone review of `m<N>` logged after it): name the question and print `/milestone-tasks fix m<N>, <answer>`.
     - **`changes requested` without such a question:** `/milestone-tasks fix m<N>`. But if `docs/reviews/m<N>-review.md` lists a `blocker` that isn't accepted and a milestone fix was already made, the user has to choose: name each such blocker and print both answers, `/milestone-tasks fix m<N>, fix again: <blocker>` and `/milestone-tasks fix m<N>, I accept: <blocker>`, never a bare `fix m<N>`.
     - **Anything else, or no row:** `/milestone-tasks review m<N>`.
     - A blocker is accepted if a dated entry `### <date> — m<N> milestone review blockers accepted` names it. A fix was made if there is an entry `### <date> — m<N> (milestone fix)`. Look in `docs/progress.md` and, for a closed milestone, also in `docs/archive/m<N>-progress.md`.
   - Next unblocked `todo` task(s) and the exact kickoff line to paste into a fresh session. If every planned milestone is closed and nothing above is open, `/milestone-tasks plan m<N+1>`.
