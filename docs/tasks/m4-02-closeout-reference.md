# m4-02: Move milestone closeout into its own reference file

**Status:** done
**Base:** 6a038e5
**Depends on:** m4-01

## Goal
The closeout rules (milestone summary, log archive, gotcha pruning) live in `skills/milestone-tasks/references/closeout.md` instead of `SKILL.md`, with no change in behavior. This frees the bytes `m4-03` needs.

## Context
- Decision D2 in [m4-design.md](../m4-design.md#d2-milestone-closeout-lives-in-its-own-file).
- `SKILL.md` is 7,680 bytes and must stay under 8,000. Its last section, **Starting a new milestone**, is the text to move.
- The rules are used by [run-review.md](../../skills/milestone-tasks/references/run-review.md) (step 5) and [fix.md](../../skills/milestone-tasks/references/fix.md) (steps 3 and 6). Both repeat a short summary of the rules and point to the `SKILL.md` section by name. [run.md](../../skills/milestone-tasks/references/run.md) only checks the result.
- [write-review-prompt.md](../../skills/milestone-tasks/references/write-review-prompt.md) is the existing pattern for a helper file that is opened only at a named step.
- `validate.py` fails if a file in `references/` isn't linked from `SKILL.md`.

## Scope
May change:
- `skills/milestone-tasks/references/closeout.md` (new).
- `skills/milestone-tasks/SKILL.md`: remove the section; name `closeout.md` and the step that opens it in the Mode 3 and Mode 4 rows; add `docs/archive/m<N>-progress.md` to the **Files** list, where it is missing today.
- `skills/milestone-tasks/references/run-review.md`, `skills/milestone-tasks/references/fix.md`: point to `closeout.md` and drop the repeated summaries of its rules.
- `README.md`: only the repository tree or any text that names the old section.

Out of scope:
- Any change to when a milestone closes or what closeout does (`m4-03`).
- `docs/archive/`, `examples/`, evals, version numbers and `CHANGELOG.md`.

## Inputs / outputs
- Reads: the current **Starting a new milestone** section and the files that refer to it.
- Produces: `references/closeout.md` and a smaller `SKILL.md`.

## Acceptance criteria
- [x] `closeout.md` contains every rule from the old section: the conditions, the summary contents, moving entries to `docs/archive/m<N>-progress.md` with relative links updated, keeping active milestones' entries, pruning to about 20 bullets, and telling the user to open a new session for the next plan.
- [x] `grep -rn "Starting a new milestone" skills README.md` returns no matches.
- [x] Every place that closed a milestone before (`run-review.md` step 5, `fix.md` steps 3 and 6) opens `closeout.md` at that step, and still commits the archive in the same commit as before.
- [x] `wc -c skills/milestone-tasks/SKILL.md` prints 7,300 or less (the old section is about 760 bytes).
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0.

## Review focus
- Compare the old section with `closeout.md` rule by rule. Any lost or changed rule is a finding.
- Check that a session following only its own mode file still reaches `closeout.md` at the right step, and isn't told to read it earlier.
- Links inside `closeout.md` must stay inside the skill folder.
