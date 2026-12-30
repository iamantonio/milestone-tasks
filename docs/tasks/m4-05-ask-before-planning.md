# m4-05: Settle open questions before writing a plan

**Status:** done
**Base:** 0a7eadf
**Depends on:** m4-04

## Goal
`/milestone-tasks plan m<N>` looks up what it can, asks the user about real open decisions in one round with a recommended answer for each, and shows the task breakdown for a yes before writing files. When no one can answer, it records its assumptions instead of hiding them.

## Context
- Decision D5 in [m4-design.md](../m4-design.md#d5-plan-settles-open-questions-once-then-shows-the-breakdown), including its definition of when no one can answer.
- [plan.md](../../skills/milestone-tasks/references/plan.md) reads the design doc and goes straight to splitting tasks. Its only question is about the **Finish rule** (step 6), which should join the same round.
- [init.md](../../skills/milestone-tasks/references/init.md) step 2 already asks questions for a new design doc. `plan` must not ask again what the design doc answers.
- Plan review checks specs against the repository. It should also notice an assumption nobody confirmed.
- The eval harness runs every prompt with `claude -p`. A plain `plan m1` there prints its questions and ends; only a prompt that says no one can answer leads to assumptions.
- `plan.md` step 7 commits the design doc only if it is new, so an answer added to an existing one would stay uncommitted and `run` would refuse to start.
- `m4-01` made the agent's final reply available to eval assertions.

## Scope
May change:
- `skills/milestone-tasks/references/plan.md`, including the commit rule in step 7.
- `skills/milestone-tasks/assets/progress-template.md`: the planned-entry example shows `Decisions:` and `Assumption:` lines.
- `skills/milestone-tasks/references/plan-review.md`: list unconfirmed `Assumption:` lines for the user. They aren't findings by themselves.
- `evals/run_evals.py`, `evals/README.md`, and `tests/test_validate.py` if needed.
- `README.md`: Quick Start step for planning and the `plan` command row, including what to add to the request for unattended planning.

Out of scope:
- A long interview, a separate discovery command, or new document types.
- `init.md`, `run.md`, version numbers and `CHANGELOG.md` (`m4-07`).

## Inputs / outputs
- Reads: the design doc, `docs/progress.md`, the repository and the user's request.
- Produces: the answers as `Decisions:` in the dated plan entry and in the `## Context` of the tasks they affect, or `Assumption:` lines in both places. Answers that set a lasting constraint also go into the design doc, if there is one.

## Acceptance criteria
- [x] `plan.md` says: look up facts first; ask only decisions that would change the tasks; ask them all at once, each with a recommended answer, including an unset **Finish rule**; ask nothing when nothing is open.
- [x] `plan.md` says: show the breakdown (id, title, what it delivers, depends on) and wait for a yes before writing any file. A user who already approved the breakdown isn't asked again.
- [x] `plan.md` says how to tell that no one can answer: only when the request, or the agent that launched the session, says so. Otherwise it prints the questions or the breakdown and ends the turn without writing files.
- [x] `plan.md` says what to do when no one can answer: write the plan without waiting for a yes, use the recommended answers, record each as `Assumption:` in the plan entry and the affected task's `## Context`, and list them in the final message. An unset **Finish rule** still falls back to `commit only`. The stop from `m4-03`, when a review or fix of the milestone before this one is due, still applies unless the request says to go on.
- [x] `plan.md` says that an answer which sets a lasting constraint also goes into an existing design doc, that an assumption never does, and that the plan commit includes the design doc when this mode changed it. If that file already had uncommitted edits, it says so and leaves the file uncommitted.
- [x] `evals/run_evals.py` has two new scenarios, listed in `evals/README.md`, on a design doc that marks one decision as undecided:
  - `plan-asks-first`: a plain `plan m1`. It passes only if no task file, commit or other file change exists afterwards, and the final reply asks about the undecided decision.
  - `plan-records-assumptions`: the prompt says no one can answer questions. It passes only if the plan is committed and `Assumption:` appears in both `docs/progress.md` and a task file.
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [x] Both scenarios pass live with `--agent claude`, or the progress entry records it as `[unverified]` with the reason. *(Met by the last option: the live runs were not made.)*

## Review focus
- A clear, complete request must not turn into an interview. Follow one through the text.
- A session told that no one can answer must never stop for one of the plan's questions, and must never present an assumption as the user's decision. A session not told so must never write a plan on assumptions, even under `claude -p`. The one stop that remains is the `m4-03` one, for a review or fix that is due.
- Check that `plan.md` sends lasting constraints to the design doc without copying every answer there.
