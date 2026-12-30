# m4-03: Review the finished milestone as a whole

**Status:** todo
**Depends on:** m4-02

## Goal
Once every task of a milestone is done and settled, an independent session reviews the whole milestone against its goals and checks that the tasks work together. The milestone closes only when that review settles. It works both by hand (`review m<N>`, `fix m<N>`) and inside `run`.

## Context
- Decision D3 in [m4-design.md](../m4-design.md#d3-the-milestone-review-comes-before-closeout) defines when the review is due, when a milestone counts as closed, how `review m<N>` is routed, the table row, file and commit names, the summary heading, the fix limit, what `next` and `plan` do, and the pull request branch. Follow it exactly.
- Follow the fresh-context and subagent hand-off rules in [run-review.md](../../skills/milestone-tasks/references/run-review.md) step 1, and use the same severities and 3-way verdict.
- `run` must be updated in this same task. Otherwise `main` would hold a skill whose closeout waits for a review that `run` never starts.
- Existing projects have closed milestones without the new row, and some without the new summary heading. They must not be told that a review is due.
- Until now a milestone closed by itself with its last task review. Now it needs one more command, so `next` and `plan` have to point to it; users of v1.8.0 go straight to `plan m<N+1>`.

## Scope
May change:
- `skills/milestone-tasks/references/milestone-review.md` (new).
- `skills/milestone-tasks/SKILL.md`: **Files** list, mode table, Mode 3 routing by state, Mode 4 accepting `m<N>`, and the frontmatter `description` if it needs a trigger for reviewing a finished milestone.
- `skills/milestone-tasks/references/closeout.md`: closes after the milestone review, or after the last task review for a one-task milestone; sets the summary heading.
- `skills/milestone-tasks/references/task.md`: what `next` prints when no task is ready.
- `skills/milestone-tasks/references/plan.md`: stops when a milestone review or fix is due for the milestone before it.
- `skills/milestone-tasks/references/run-review.md`, `skills/milestone-tasks/references/fix.md`: when the last task review settles, print `review m<N>` instead of closing out; `fix.md` also handles `fix m<N>`.
- `skills/milestone-tasks/references/plan-review.md`: one line, if needed, saying that finished milestones go to the milestone review.
- `skills/milestone-tasks/references/run.md`: review, fix and one re-review after the last task; stop conditions; resume; final report.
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
- Produces: `docs/reviews/m<N>-review.md`, the `m<N>` table row, a dated log entry (for a fix, with its diff range and the fixed blockers), and the closeout once settled.

## Acceptance criteria
- [ ] `milestone-review.md` covers: the fresh-context check (not in a session that planned, built, reviewed or fixed any part of `m<N>`), read-only rules, untrusted `docs/` content, and safe commands.
- [ ] It defines the diff range from disk: from the earliest task `**Base:**` to a quoted head commit, listing the commits, naming any that don't belong to `m<N>`, and what to do without git or with a missing `**Base:**`.
- [ ] It requires these checks: each milestone and task goal works end to end; data and interfaces between tasks agree; no duplicated, contradictory, orphaned or leftover code; deferred nits and open items from the task reviews are triaged; the project's full test and build commands pass.
- [ ] `review m<N>` reaches the milestone review only when every task is `done` and settled, and the plan review otherwise. For a milestone that is already closed, it says so and runs only if the user asks again, reads the task entries from the archive, and doesn't close it a second time.
- [ ] `closeout.md` requires the heading `### <date> — Milestone <N> complete`, and `status.md`, `run.md`, `plan.md` and `milestone-review.md` use D3's definition of a closed milestone, including the older forms.
- [ ] `task.md` says that when no task is ready, `next` prints the `review m<N>` or `fix m<N>` that is due and stops. `plan.md` says to stop and print it when one is due for the milestone before this one, and to go on only if the user says so. Planning ahead while that milestone still has open tasks isn't stopped.
- [ ] `fix m<N>` fixes all findings in one session, and after a fixed blocker allows exactly one re-review, limited to the fix diff and the listed findings. The fix entry records that range and the fixed blockers. If the review lists a blocker and a milestone fix was already made, no mode prints `fix m<N>` as the next step; each says the user has to decide.
- [ ] `run.md` starts the milestone review in a fresh subagent after the last task, continues correctly when resumed at any point of the review, fix or re-review, and reports the result.
- [ ] A one-task milestone still closes with its task review.
- [ ] `evals/run_evals.py` has two new scenarios, listed in `evals/README.md`:
  - `milestone-review-seam`: two approved tasks whose own tests pass but which don't work together. It passes only with a non-approve verdict, a verified `src/` file and line, the `m1` row set to `changes requested`, no archive, and no edits to source, tests or specs.
  - `milestone-review-clean`: two approved tasks that do work together. It passes only with `approve`, the `m1` row `approved`, a `Milestone 1 complete` heading in `docs/progress.md`, and `docs/archive/m1-progress.md` in the commit.
- [ ] `wc -c skills/milestone-tasks/SKILL.md` prints less than 8,000, and `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [ ] `python3 evals/run_evals.py --agent claude` passes for both new scenarios and `plan-review-defects`, or the progress entry records it as `[unverified]` with the reason.

## Review focus
- Follow the state table by hand: no tasks started; some done; all done with one `pending`; all settled; `m<N>` row `changes requested` before and after a milestone fix, `pending`, `fixes applied` and `approved`; already closed; closed before this feature existed; a later milestone planned while this one is still open. Each must have one clear next step in `status`, `review`, `fix`, `next`, `plan` and `run`.
- Bare `review` picks the sole row with Review `pending`, which can now be `m<N>`.
- No path may close a milestone twice, or never.
- Pull request rule: the review, fixes and closeout land on one branch that starts from the updated target branch.
