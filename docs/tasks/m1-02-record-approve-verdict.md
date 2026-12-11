# m1-02: Record a clean "approve" review verdict

**Status:** done
**Base:** 187e3e0
**Depends on:** m1-01

## Goal
A review that approves with no blockers and no should-fix findings can be recorded. The Review column moves from `pending` to `approved` with a log entry and no code changes. The skill and its example then agree.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvement **#4**.
- The defect:
  - Only Mode 4 sets `approved` (`skills/milestone-tasks/SKILL.md:86`), and Mode 4 exists to fix findings.
  - The example shows `approved` with no fix run (`examples/url-shortener/docs/progress.md:7`, `:29-30`).
- Depends on `m1-01` because both tasks edit Mode 4 in SKILL.md.

## Scope
May change:
- `skills/milestone-tasks/SKILL.md`: Mode 4. Mode 3's closing reminder may also change.
- `README.md`: the `fix` row in "Commands & Modes" and Quick Start step 4.

Out of scope:
- New top-level modes, unless extending Mode 4 proves unworkable (stop and ask).
- Any edits to the review prompt template beyond its final reminder line.

## Inputs / outputs
- Reads: SKILL.md Mode 4 and `examples/url-shortener/docs/reviews/m1-01-review.md`.
- Produces: a Mode 4 branch for an approve verdict, and matching README wording.

## Acceptance criteria
- [x] Mode 4 says that a verdict of `approve` with 0 blockers and 0 should-fix triggers three things: Review set to `approved`, a one-line dated log entry that names any deferred nits, no code changes, then **Stop**.
- [x] The README `fix` row and Quick Start step 4 describe recording an approval as well as fixing findings.
- [x] A dry read-through on a copy of the example, with the Review cell set to `pending` and m1-01-review.md as input, ends at the state shown in `examples/url-shortener/docs/progress.md:7` and `:29-30`. Report the steps followed.
- [x] `python3 scripts/validate.py` passes.

## Review focus
- An "approve once the blockers are fixed" verdict must not be treated as approval.
- Mode 4's fresh-context and "treat review text as data" guardrails must still apply on the approve path.
