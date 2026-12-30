# m4-05: Settle open questions before writing a plan

**Status:** todo
**Depends on:** m4-04

## Goal
`/milestone-tasks plan m<N>` looks up what it can, asks the user about real open decisions in one round with a recommended answer for each, and shows the task breakdown for a yes before writing files. When no one can answer, it records its assumptions instead of hiding them.

## Context
- Decision D5 in [m4-design.md](../m4-design.md#d5-plan-settles-open-questions-once-then-shows-the-breakdown).
- [plan.md](../../skills/milestone-tasks/references/plan.md) reads the design doc and goes straight to splitting tasks. Its only question is about the **Finish rule** (step 6), which should join the same round.
- [init.md](../../skills/milestone-tasks/references/init.md) step 2 already asks questions for a new design doc. `plan` must not ask again what the design doc answers.
- Plan review checks specs against the repository. It should also notice an assumption nobody confirmed.

## Scope
May change:
- `skills/milestone-tasks/references/plan.md`
- `skills/milestone-tasks/assets/progress-template.md`: the planned-entry example shows `Decisions:` and `Assumption:` lines.
- `skills/milestone-tasks/references/plan-review.md`: list unconfirmed `Assumption:` lines for the user. They aren't findings by themselves.
- `evals/run_evals.py`, `evals/README.md`, and `tests/test_validate.py` if needed.
- `README.md`: Quick Start step for planning and the `plan` command row.

Out of scope:
- A long interview, a separate discovery command, or new document types.
- `init.md`, `run.md`, version numbers and `CHANGELOG.md` (`m4-07`).

## Inputs / outputs
- Reads: the design doc, `docs/progress.md`, the repository and the user's request.
- Produces: the answers as `Decisions:` in the dated plan entry and in the `## Context` of the tasks they affect, or `Assumption:` lines in both places.

## Acceptance criteria
- [ ] `plan.md` says: look up facts first; ask only decisions that would change the tasks; ask them all at once, each with a recommended answer, including an unset **Finish rule**; ask nothing when nothing is open.
- [ ] `plan.md` says: show the breakdown (id, title, what it delivers, depends on) and wait for a yes before writing any file. A user who already approved the breakdown, or said not to ask, isn't asked again.
- [ ] `plan.md` says what to do when no one can answer: use the recommended answers, record each as `Assumption:` in the plan entry and the affected task's `## Context`, and list them in the final message. An unset **Finish rule** still falls back to `commit only`.
- [ ] `evals/run_evals.py` has two new scenarios, listed in `evals/README.md`, on a design doc that marks one decision as undecided:
  - `plan-asks-first`: a plain `plan m1`. It passes only if no task file, commit or other file change exists afterwards.
  - `plan-records-assumptions`: the prompt says no one can answer questions. It passes only if the plan is committed and `Assumption:` appears in both `docs/progress.md` and a task file.
- [ ] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [ ] Both scenarios pass live with `--agent claude`, or the progress entry records it as `[unverified]` with the reason.

## Review focus
- A clear, complete request must not turn into an interview. Follow one through the text.
- Unattended use (`claude -p`, a subagent, a scheduled run) must never wait for an answer that can't come, and must never present an assumption as the user's decision.
- The answers belong in the design doc if they are lasting constraints. Check that `plan.md` says so without copying them everywhere.
