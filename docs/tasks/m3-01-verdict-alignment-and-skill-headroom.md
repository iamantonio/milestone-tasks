# m3-01: Align review verdicts with progress status and reclaim SKILL.md headroom

**Status:** done
**Base:** 5bc3950
**Depends on:** none

## Goal
Review verdicts map 1-to-1 to the workflow outcome without contradicting the `Review` column in `docs/progress.md`, and `skills/milestone-tasks/SKILL.md` trims redundant prose so later `m3` tasks have comfortable headroom under the 8,000-byte Codex plugin limit.

## Context
- Today, a review with `should-fix` items and 0 blockers outputs verdict `approve` while setting the progress table's `Review` column to `changes requested` (see [run-review.md](../../skills/milestone-tasks/references/run-review.md) and [README.md](../../README.md#reading-a-review)). Both `README.md` and `docs/progress.md` have to explain this mismatch.
- Replacing the 2-way verdict with a 3-way verdict removes the contradiction while keeping Mode 4 (`fix`) backward-compatible with older or external reviews that say `approve` while still listing findings:
  - 0 blockers, 0 should-fix -> verdict **`approve`**, Review `approved`
  - 0 blockers, 1+ should-fix -> verdict **`changes requested`**, Review `changes requested` (run `fix`, no re-review required)
  - 1+ blockers -> verdict **`approve once the blockers are fixed`**, Review `changes requested` (run `fix`, then re-review in a fresh session)
- `skills/milestone-tasks/SKILL.md` is currently 7,556 bytes against `MAX_SKILL_MD_BYTES = 8000` in [validate.py](../../scripts/validate.py), leaving only 444 bytes for the rest of `m3`.

## Scope
May change:
- `skills/milestone-tasks/SKILL.md`: tighten repeated wording (keeping every rule, mode row, Finish rule boundary, and Kickoff rule intact) to bring byte size under 7,000 bytes.
- `skills/milestone-tasks/references/write-review-prompt.md`
- `skills/milestone-tasks/references/run-review.md`
- `skills/milestone-tasks/references/fix.md`
- `skills/milestone-tasks/assets/review-prompt-template.md`
- `examples/url-shortener/docs/reviews/m1-01-review-prompt.md`
- `README.md` (the "Reading a review" table, review descriptions, and any sentences stating the old 2-way verdict).
- `docs/progress.md` (update the pinned gotcha bullet on review verdicts).

Out of scope:
- Milestone archiving, plan reviews, brownfield init, role routing, evals, and version bumps (`m3-02` through `m3-07`).
- `scripts/validate.py` and `tests/test_validate.py`.

## Inputs / outputs
- Reads: `skills/milestone-tasks/SKILL.md`, the Mode 3/4 reference files, `assets/review-prompt-template.md`, `README.md`, and `examples/url-shortener/docs/reviews/m1-01-review-prompt.md`.
- Produces: an aligned 3-way verdict across the skill, template, example, and README, plus a leaner `SKILL.md` under 7,000 bytes.

## Acceptance criteria
- [x] `review-prompt-template.md`, `write-review-prompt.md`, `run-review.md`, `examples/url-shortener/docs/reviews/m1-01-review-prompt.md`, and `README.md` all specify the same 3-way verdict (`approve`, `changes requested`, `approve once the blockers are fixed`) and agree on the `Review` column and next step for each case.
- [x] `fix.md` step 3 treats only `approve` with 0 blockers and 0 should-fix as a clean approval, routes both `changes requested` and `approve once the blockers are fixed` to fixes, and remains backward-compatible with an external review whose verdict says `approve` while listing a blocker or should-fix item.
- [x] `wc -c skills/milestone-tasks/SKILL.md` is strictly under 7,000 bytes, and no guardrail, Finish rule requirement, mode table link, or Kickoff prefix rule is dropped.
- [x] `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0.

## Review focus
- Confirm tightening `SKILL.md` did not weaken any safety boundary (untrusted branches, deploy approval, finish rule precedence, fresh-context rules, or on-demand reference loading).
- Check every mention of verdicts across `README.md`, `references/`, `assets/`, and `examples/` so no stale 2-way phrasing survives.
- Verify that a `should-fix`-only review still does NOT trigger an unnecessary second review after `fix`, while any fixed `blocker` still requires a fresh re-review.
