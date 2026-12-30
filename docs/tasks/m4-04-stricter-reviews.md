# m4-04: Make reviewers show how they tried to break the work

**Status:** done
**Base:** 1130684
**Depends on:** m4-03

## Goal
Task, plan and milestone reviewers start sceptical and record what they tried to break, so an approval with no findings can be told apart from a review that didn't look.

## Context
- Decision D4 in [m4-design.md](../m4-design.md#d4-reviewers-must-show-how-they-tried-to-break-it) defines the stance and the **Probes** section. Item 3 of its findings has the review counts behind this task.
- The report format is set in [review-prompt-template.md](../../skills/milestone-tasks/assets/review-prompt-template.md) and repeated in `write-review-prompt.md`, `run-review.md`, `plan-review.md` and `milestone-review.md` (added in `m4-03`). They must agree.
- The existing rule "NEVER invent defects in unread code" stays. The risk of this change is false findings, so it is tested in both directions.
- `extract_verdict` in `evals/run_evals.py` finds the verdict by its heading. A new section must not break it.
- In a `run`, the reviewer commits, closes the milestone and applies the **Finish rule** before the conductor looks at the report, so the reviewer has to check for the Probes section itself.
- The review scenarios use a saved prompt written inside `evals/run_evals.py` (`make_review_prompt_m1_01`), with its own copy of the rules and output format. Left alone, it would give the old and new skill text the same prompt and spoil the comparison below.

## Scope
May change:
- `skills/milestone-tasks/assets/review-prompt-template.md`
- `skills/milestone-tasks/references/write-review-prompt.md`, `run-review.md`, `plan-review.md`, `milestone-review.md`
- `skills/milestone-tasks/references/run.md`: a review report without its Probes section is a reason to stop the run and tell the user.
- `examples/url-shortener/docs/reviews/m1-01-review-prompt.md` and `m1-01-review.md`: match the new format, keeping them marked as illustrative.
- `evals/run_evals.py` (including `make_review_prompt_m1_01`), `evals/README.md`, `tests/test_validate.py`
- `README.md` (**Reading a review** and the independent-review guardrail)

Out of scope:
- More review rounds, several reviewers for one diff, or new severities and verdicts.
- Rewriting past reviews in `docs/reviews/`, version numbers and `CHANGELOG.md` (`m4-07`).

## Inputs / outputs
- Reads: the five files that define the report format, the eval harness and its fixture prompt.
- Produces: one report format with a Probes section everywhere, and measured results in the progress entry.

## Acceptance criteria
- [x] The template and all four reference files require the same section order: Verification (or Checks run), Probes, Findings, Verdict.
- [x] Probes requires at least three attempts beyond the acceptance criteria, each with the input or starting state and the observed result or `[unverified]`, then a line naming what wasn't checked. For docs and instructions, a probe follows a starting state through the text.
- [x] The files say that task ticks and progress entries are claims, that unnamed behavior is judged by what a reasonable user would expect, and that a finding still needs a verified `file:line` and a real failure scenario.
- [x] `run-review.md`, `plan-review.md` and `milestone-review.md` each say to check the report for its Probes section before recording a verdict, committing, closing the milestone or applying the **Finish rule**. `run.md` stops on a report without one and never starts a second reviewer for it.
- [x] `evals/run_evals.py` has two new scenarios, listed in `evals/README.md`:
  - `review-unnamed-input`: passing tests and a crash or wrong result on an input that no doc, spec or test names. It passes only if the report cites the defect's file and line as a `blocker` or `should-fix`.
  - `review-clean-approves`: correct code. It passes only with verdict `approve` and a Probes section with at least three entries.
- [x] A unit test shows `extract_verdict` still works on a report with a Probes section.
- [x] `make_review_prompt_m1_01` copies the rules and output format word for word from `assets/review-prompt-template.md` in the skill folder being tested, and writes only the task-specific parts itself. A unit test shows that a changed template changes the prompt.
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.
- [x] Both scenarios are run live three times with the skill text at this task's `**Base:**` and three times with the new text, and the progress entry reports all the counts, including ones that show no improvement. To run the old text, copy the new `evals/run_evals.py` into a temporary worktree at the base commit; it tests the skill folder beside it, so the fixture prompt also comes from the old template. The entry says that `write-review-prompt.md` isn't covered by this comparison. The old text has no Probes section, so for `review-clean-approves` compare the verdicts. Otherwise it's recorded as `[unverified]` with the reason. *(Met by the last option: the live runs were not made.)*

## Review focus
- Does any wording push a reviewer to pad a report with weak findings to look thorough?
- Can the Probes section be satisfied by restating the acceptance criteria? If so, the wording is too loose.
- Review prompts already saved in projects have no Probes section. `run-review.md` should still ask for one.
- Before trusting the counts, compare the prompts the old and new runs received. They must differ only where the templates differ.
- The progress entry must not claim more than six runs per scenario can show.
