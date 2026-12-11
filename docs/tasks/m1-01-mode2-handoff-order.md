# m1-01: Mode 2 commits its own handoff, records a base commit, and ticks criteria

**Status:** done
**Base:** 32ce403
**Depends on:** none

## Goal
After this task, Mode 2 behaves as follows:
- It records the base commit when a task starts.
- It updates the task file and `docs/progress.md` *before* committing, so one task commit holds the code and its handoff.
- It writes the review prompt with a `git diff <base>..<head>` range.
- It ticks only the acceptance criteria it verified.

The worked example matches these rules.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvements **#3** (commit order and base commit) and **#11** (tick criteria), plus the inspection findings in section 2.
- The current defect is at `skills/milestone-tasks/SKILL.md:59-64`: Mode 2 commits at step 7, then updates files at step 8 and writes the review prompt at step 9.
- The review template already allows `git diff <base>..<head>` (SKILL.md:71).

## Scope
May change:
- `skills/milestone-tasks/SKILL.md`: Mode 2 steps 3 and 7–9, plus the matching ordering in Mode 4 steps 5–6.
- `skills/milestone-tasks/assets/review-prompt-template.md`: the "Inspect the changes" block.
- `skills/milestone-tasks/assets/progress-template.md`: if a `Base:` field is added to log entries.
- `examples/url-shortener/docs/tasks/m1-01-storage-and-shortener.md`: tick the 4 criteria.
- `examples/url-shortener/docs/reviews/m1-01-review-prompt.md` and `examples/url-shortener/docs/progress.md`: only to stay consistent with the new rules.

Out of scope:
- The review-verdict flow (`m1-02`).
- The kickoff syntax (`m1-03`).
- The README beyond a one-line wording fix, if a sentence becomes false.

## Inputs / outputs
- Reads: the SKILL.md modes 2–4 and the templates listed above.
- Produces: an updated SKILL.md and templates, and an example that follows the new rules.

## Acceptance criteria
- [x] In SKILL.md Mode 2, the commit step comes after the task file and `docs/progress.md` updates. The step order is visible in the numbered list.
- [x] Mode 2 records `Base: <commit>` when the task is set to `in progress`. The review prompt and the template use `git diff <base>..<head>` (keeping `git show <commit>` as the single-commit shorthand).
- [x] Mode 2 says where the review prompt file goes so the quoted range stays stable: either left uncommitted or committed separately as `m<N>-<NN> (review prompt)`.
- [x] Mode 4 uses the same order: update the docs, then commit.
- [x] SKILL.md says to tick `[x]` only for criteria verified with quoted evidence. Example m1-01 has 4 ticked boxes.
- [x] `python3 scripts/validate.py` passes, and `wc -l skills/milestone-tasks/SKILL.md` is under 500.

## Review focus
- The wording must work without git: the "list of files" fallback must still read correctly.
- The review prompt must not quote a commit hash that a later commit makes stale.
- Mode 2 and Mode 4 must not contradict each other.
