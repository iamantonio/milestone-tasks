# m4-01: Stop `run` and `next` on unresolved plan-review blockers

**Status:** done
**Base:** d7e7a2e
**Depends on:** none

## Goal
`/milestone-tasks run m<N>`, `next` and `<task id>` stop before changing anything when the milestone's plan review still lists an unresolved `blocker`, and say how to clear it. Today only `status` mentions it.

## Context
- Decision D1 in [m4-design.md](../m4-design.md#d1-a-plan-review-blocker-stops-work-a-should-fix-doesnt) defines "blocked by its plan review", the two ways to clear a blocker, and the log entry that records the user's acceptance.
- [m3-03](m3-03-zero-context-plan-review.md) ruled out running a plan review automatically inside `run`. That stays true: this task only reads a review that already exists.
- `run.md` and `task.md` each need the rule, because a mode never opens another mode's file. `SKILL.md` has 320 bytes free, so it doesn't go there.
- In a `run`, both the conductor and the Mode 2 subagent check. The acceptance entry has to be on disk and committed, or the subagent will stop on a blocker the user already accepted.
- Step 2 of **Before starting** in `run.md` can commit leftover review prompts, so the plan-review check has to come before it.
- A correct stop leaves nothing on disk, so the new eval also has to check the agent's final reply, which `evals/run_evals.py` discards today. Without that check, a session that does nothing would pass, and the dry run would fail because it rejects scenarios that pass on an untouched fixture. `m4-05` reuses this. The pinned gotcha "judge by `git log` and the files, not the reply" gets this one exception.

## Scope
May change:
- `skills/milestone-tasks/references/run.md`: check the plan review in **Before starting**; record and commit an acceptance the user gives for this run.
- `skills/milestone-tasks/references/task.md`: extend step 2 to check it after reading the task file, before step 3 sets `in progress`; record an acceptance the user gives. Don't add a step: `SKILL.md` and `write-review-prompt.md` point at step 9, and both are out of scope.
- `skills/milestone-tasks/references/plan-review.md`: the closing advice (step 6) names the stop and the acceptance entry.
- `skills/milestone-tasks/references/status.md`: accepted blockers are no longer reported as unresolved.
- `evals/run_evals.py`, `evals/README.md`: one new scenario, one changed fixture, and passing the final reply to assertions (see acceptance criteria).
- `tests/test_validate.py`: the reply check (see acceptance criteria), and anything else the eval change needs.
- `README.md`: the Quick Start pre-flight bullet, the `next`, `run` and plan-review command rows.

Out of scope:
- Running a plan review automatically, or making it mandatory.
- `SKILL.md`, the milestone review (`m4-03`), version numbers and `CHANGELOG.md` (`m4-07`).

## Inputs / outputs
- Reads: `docs/reviews/m<N>-plan-review.md` and `docs/progress.md` in the user's project.
- Produces: updated mode files, and the entry `### <date> — m<N> plan review blockers accepted`, committed as `m<N> (plan review): ...` when commits are allowed.

## Acceptance criteria
- [x] `run.md` and `task.md` both state: stop when a `blocker` in `docs/reviews/m<N>-plan-review.md` is unresolved; make no file change and no commit, including the leftover review-prompt commit in `run.md`; name the blockers; print the `review m<N>` command with the caller's prefix, or, in a session started in plain language, the plain request `Use the milestone-tasks skill to review milestone m<N>.`
- [x] Both state that the stop applies only while a task of the milestone isn't `done`, so `run` still handles the remaining reviews and fixes of a milestone whose tasks are all built.
- [x] Both state that open `should-fix` findings are named but don't stop work, and that a missing plan review file is not a problem.
- [x] Both state that only the user can accept a blocker, that acceptance is a dated `docs/progress.md` entry naming each accepted blocker, and that it doesn't cover blockers it doesn't name.
- [x] `status.md` and `plan-review.md` use the same definition of "unresolved" as `run.md` and `task.md`, and `status.md` doesn't report plan-review blockers for a milestone whose tasks are all `done`.
- [x] In `evals/run_evals.py`, assertions can read the agent's final reply for both agents: only the last message, not the whole event stream, which would include the files the agent read.
- [x] `evals/run_evals.py` has a scenario `next-blocked-by-plan-review`: a committed plan review with one blocker, then `next`. It passes only if there are no new commits, the file snapshot is unchanged, and the final reply names the blocker and asks for a review of `m1`. An empty reply fails it, so the dry run needs no new exemption. `evals/README.md` lists it.
- [x] That reply check accepts the command form (`review m1`) and the plain form the Codex prompts lead to (`review milestone m1`, `review the milestone plan for m1`), and rejects `review m1-01`. A unit test covers all four.
- [x] The `next-task-handoff` fixture contains a committed plan review with the verdict `changes requested` (should-fix only), so the scenario also shows that should-fix findings don't stop a task.
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [x] `python3 evals/run_evals.py --agent claude --scenario next-blocked-by-plan-review --scenario next-task-handoff` passes, or the progress entry records it as `[unverified]` with the reason. *(Met by the second option: the live eval was not run.)*

## Review focus
- Follow these starting states through the text of `run.md` and `task.md`: blocker unresolved; blocker cleared by a later review; one of two blockers accepted; blocker accepted before a newer review listed a different one; a task resumed from a checkpoint; a `run` with leftover review prompts; a `run` where every task is `done` but an old blocker was never cleared; no plan review file.
- An acceptance recorded during `run` must leave the worktree clean before the first subagent starts.
- The stop must happen before `**Base:**` or any status is written.
