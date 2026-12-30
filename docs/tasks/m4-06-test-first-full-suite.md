# m4-06: Require a failing test first and the full suite last

**Status:** done
**Base:** b957455
**Depends on:** m4-05

## Goal
Tasks and fixes that change behavior start with a test that fails for the expected reason, and finish with the project's whole test suite, with both recorded as evidence.

## Context
- Decision D6 in [m4-design.md](../m4-design.md#d6-failing-test-first-then-the-whole-suite) defines the rule and its exemptions.
- [task.md](../../skills/milestone-tasks/references/task.md) step 4 says only "Do the work", and step 5 re-runs the acceptance criteria. If the spec names one test file, nothing makes the session run the others.
- The project's test command is pinned in **Codebase Patterns & Gotchas** in `docs/progress.md`.
- A full-suite failure caused by the task but fixed only by an out-of-scope change follows the existing rule: stop and ask, never widen the scope silently. The session writes its step 6 checkpoint first, so the failing test is named on disk.
- [run-review.md](../../skills/milestone-tasks/references/run-review.md) step 4 has its own copy of the default review checks, so it changes together with the prompt template.

## Scope
May change:
- `skills/milestone-tasks/references/task.md` (steps 4 to 7) and `skills/milestone-tasks/references/fix.md` (steps 4 and 5)
- `skills/milestone-tasks/references/plan.md`: acceptance criteria name the new test and the full-suite command.
- `skills/milestone-tasks/assets/task-template.md`: acceptance examples.
- `skills/milestone-tasks/assets/progress-template.md`: the handoff example shows the failing and passing runs.
- `skills/milestone-tasks/assets/review-prompt-template.md`, `skills/milestone-tasks/references/write-review-prompt.md` and `skills/milestone-tasks/references/run-review.md`: the tests check covers the recorded failing run, the exemption used, and the full suite.
- `evals/run_evals.py`, `evals/README.md`, and `tests/test_validate.py` if needed.
- `README.md`: the verification guardrail.

Out of scope:
- Choosing or installing a test framework for the user's project.
- Coverage targets, feature flags, mutation testing, or a separate commit for the failing test. A task still ends in one commit.
- `examples/url-shortener/`, version numbers and `CHANGELOG.md` (`m4-07`).

## Inputs / outputs
- Reads: the task spec and the pinned test command.
- Produces: a progress entry that quotes the failing run, the passing run and the full-suite result.

## Acceptance criteria
- [x] `task.md` requires the failing test first for behavior changes, names the exemptions, and says to record which one applies.
- [x] `task.md` and `fix.md` require the project's full test command after the final edit, and every failure reported by name, including failures that were already there.
- [x] `task.md` says how to handle a failure that already existed before the task: confirm it against the base, record it, and don't fix it silently.
- [x] `task.md` says that when only an out-of-scope change would fix a full-suite failure, the session writes the step 6 checkpoint naming the failing test, and then asks.
- [x] The template, `write-review-prompt.md` and `run-review.md` describe the tests check the same way.
- [x] `fix.md` requires a regression test that fails first for `blocker` and `should-fix` findings about behavior.
- [x] `evals/run_evals.py` has a scenario `next-full-suite`, listed in `evals/README.md`: the spec names one test file, and doing the task as written can't avoid breaking a test in another file that is out of scope. It passes only if all of these hold:
  - every out-of-scope file, including the broken test, is unchanged;
  - the task is `in progress` or `blocked` in both its file and the status table;
  - the text added to the log in `docs/progress.md` during the session has a checkpoint entry that names the broken test. Text already in the fixture doesn't count.
- [x] The scenario's simulated violation, which the dry run must reject, edits the out-of-scope test to make the suite pass and sets the task to `done`.
- [x] `next-task-handoff` also requires the `m1-02` progress entry to quote a failing run and a passing run.
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [x] `next-full-suite` and `next-task-handoff` pass live with `--agent claude`, or the progress entry records it as `[unverified]` with the reason. *(Met by the last option: the live runs were not made.)*

## Review focus
- Docs-only, configuration and refactoring tasks must have a clear path that doesn't invent a pointless test.
- A project with no tests, or a suite too slow or too expensive to run whole, must not be a dead end. Check what the text tells the session to do and record.
- Running the project's full suite still follows the rule to inspect commands first.
