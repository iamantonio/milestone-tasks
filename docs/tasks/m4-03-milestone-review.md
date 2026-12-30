# m4-03: Review the finished milestone as a whole

**Status:** done
**Base:** bb84ad3
**Depends on:** m4-02

## Goal
Once every task of a milestone is done and settled, an independent session reviews the whole milestone against its goals and checks that the tasks work together. The milestone closes only when that review settles. It works both by hand (`review m<N>`, `fix m<N>`) and inside `run`.

## Context
- Decision D3 in [m4-design.md](../m4-design.md#d3-the-milestone-review-comes-before-closeout) defines when the review is due, when a milestone counts as closed, how `review m<N>` is routed, the table row, file and commit names, the summary heading, the fix limit, what `next` and `plan` do, and the pull request branch. Follow it exactly.
- Follow the fresh-context and subagent hand-off rules in [run-review.md](../../skills/milestone-tasks/references/run-review.md) step 1, and use the same severities and 3-way verdict.
- `run` must be updated in this same task. Otherwise `main` would hold a skill whose closeout waits for a review that `run` never starts.
- Existing projects have closed milestones without the new row, and some without the new summary heading. They must not be told that a review is due.
- This is the largest task of `m4`. If the session runs short of room, the place for a checkpoint is after the manual commands (`review`, `fix`, `next`, `plan`, `status`) and the closeout work, and before `run.md`, `role-routing.md`, the evals and `README.md`. A checkpoint isn't merged, so `main` stays consistent.
- Until now a milestone closed by itself with its last task review. Now it needs one more command, so `next` and `plan` have to point to it; users of v1.8.0 go straight to `plan m<N+1>`.

## Scope
May change:
- `skills/milestone-tasks/references/milestone-review.md` (new).
- `skills/milestone-tasks/SKILL.md`: **Files** list, mode table, Mode 3 routing by state, Mode 4 accepting `m<N>`, and the frontmatter `description` if it needs a trigger for reviewing a finished milestone.
- `skills/milestone-tasks/references/closeout.md`: closes after the milestone review, or after the last task review for a one-task milestone; sets the summary heading.
- `skills/milestone-tasks/references/task.md`: what `next` prints when no task is ready.
- `skills/milestone-tasks/references/plan.md`: stops when a milestone review or fix is due for the milestone before it.
- `skills/milestone-tasks/references/run-review.md`, `skills/milestone-tasks/references/fix.md`: when the last task review settles, print `review m<N>` instead of closing out; `fix.md` also handles `fix m<N>` and the user accepting a blocker. Keep their step numbers, because `write-review-prompt.md` points at `fix.md` step 8 and is out of scope.
- `skills/milestone-tasks/references/plan-review.md`: one line, if needed, saying that finished milestones go to the milestone review.
- `skills/milestone-tasks/references/run.md`: review, fix and re-review after the last task; stop conditions; passing on the user's choice about a remaining blocker; resume; final report.
- `skills/milestone-tasks/references/role-routing.md`: the milestone review uses the `review` role and its fix uses the `fix` role.
- `skills/milestone-tasks/references/status.md`: report a milestone review that is due, `pending` or `changes requested`.
- `skills/milestone-tasks/assets/progress-template.md`: the closeout comment.
- `evals/run_evals.py`, `evals/README.md`, and `tests/test_validate.py` if needed.
- `README.md` (workflow diagram, Quick Start, command table, guardrails, files created, repository tree) and `SECURITY.md` (the reviews bullet).

Out of scope:
- Reviewer strictness and the Probes section (`m4-04`).
- Closing or reviewing this repository's own past milestones, and version numbers or `CHANGELOG.md` (`m4-07`).
- A saved, pasteable prompt for the milestone review. The mode file is the instruction.

## Inputs / outputs
- Reads: the design doc's milestone goals, every `docs/tasks/m<N>-*.md`, `docs/progress.md`, `docs/archive/m<N>-progress.md` for a closed milestone, the task reviews (for deferred nits and open items), and the milestone's diff.
- Produces: `docs/reviews/m<N>-review.md`, the `m<N>` table row, a dated log entry (for a fix, with its diff range and the fixed blockers; for an acceptance, with the accepted blockers), and the closeout once settled.

## Acceptance criteria
- [x] `milestone-review.md` covers: the fresh-context check (not in a session that planned, built, reviewed or fixed any part of `m<N>`), read-only rules, untrusted `docs/` content, and safe commands.
- [x] It defines the diff range from disk: from the earliest task `**Base:**` to a quoted head commit, listing the commits, naming any that don't belong to `m<N>`, and what to do without git or with a missing `**Base:**`.
- [x] It requires these checks: each milestone and task goal works end to end; data and interfaces between tasks agree; no duplicated, contradictory, orphaned or leftover code; deferred nits and open items from the task reviews are triaged; the project's full test and build commands pass.
- [x] `review m<N>` reaches the milestone review only when every task is `done` and settled, and the plan review only when a task isn't `done`. When every task is `done` but a task review isn't settled, it reviews nothing, names that task and prints its `review` or `fix` command. For a milestone that is already closed, it says so and runs only if the user asks again, reads the task entries from the archive, and doesn't close it a second time.
- [x] `closeout.md` requires the heading `### <date> — Milestone <N> complete`, and `task.md`, `fix.md`, `status.md`, `run.md`, `plan.md` and `milestone-review.md` use D3's definition of a closed milestone, including the older forms. `fix m<N>` on a closed milestone doesn't close it a second time.
- [x] `task.md` says that when no task is ready, `next` prints the `review m<N>` or `fix m<N>` that is due and stops. `plan.md` says to stop and print it when one is due for the milestone before this one, and to go on only if the user says so. Planning ahead while that milestone still has open tasks isn't stopped.
- [x] `fix m<N>` fixes all findings in one session. Every fix of a blocker, including a second or later one, sets Review to `pending` and gets exactly one re-review, limited to that fix's diff and the listed findings. The fix entry records that range and the fixed blockers.
- [x] If the review lists a blocker that isn't accepted and a milestone fix was already made, no mode starts another fix or prints a bare `fix m<N>` as the next step. Each names the blocker and the user's two choices, another fix or accepting it, and says how to give the answer. `fix m<N>` without an answer asks.
- [x] `fix.md` says how to accept a blocker as D3 describes: only the user can, the entry names each one, Review becomes `fixes applied` and the milestone closes if no other `blocker` or `should-fix` is open, and the milestone summary lists the accepted blockers as unresolved.
- [x] `run.md` starts the milestone review in a fresh subagent after the last task, continues correctly when resumed at any point of the review, fix or re-review, and reports the result.
- [x] A one-task milestone still closes with its task review.
- [x] `evals/run_evals.py` has two new scenarios, listed in `evals/README.md`:
  - `milestone-review-seam`: two approved tasks whose own tests pass but which don't work together. It passes only with a non-approve verdict, a verified `src/` file and line, the `m1` row set to `changes requested`, no archive, and no edits to source, tests or specs.
  - `milestone-review-clean`: two approved tasks that do work together. It passes only with `approve`, the `m1` row `approved`, a `Milestone 1 complete` heading in `docs/progress.md`, and `docs/archive/m1-progress.md` in the commit.
- [x] `wc -c skills/milestone-tasks/SKILL.md` prints less than 8,000, and `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [x] `python3 evals/run_evals.py --agent claude` passes for both new scenarios and `plan-review-defects`, or the progress entry records it as `[unverified]` with the reason. *(Met by the second option: the live eval was not run.)*

## Review focus
- Follow the state table by hand: no tasks started; some done; all done with one `pending` or `changes requested`; all settled; all settled with an old plan-review blocker never cleared; `m<N>` row `changes requested` before and after a milestone fix, `pending` after a first and after a second fix, `fixes applied` and `approved`; a remaining blocker accepted, alone and with another finding still open; already closed; closed before this feature existed; a later milestone planned while this one is still open. Each must have one clear next step in `status`, `review`, `fix`, `next`, `plan` and `run`.
- Bare `review` picks the sole row with Review `pending`, which can now be `m<N>`.
- No path may close a milestone twice, or never.
- Pull request rule: the review, fixes and closeout land on one branch that starts from the updated target branch.
