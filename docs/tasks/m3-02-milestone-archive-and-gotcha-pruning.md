# m3-02: Archive finished milestones and prune stale gotchas

**Status:** done
**Base:** a2aab8a
**Depends on:** m3-01

## Goal
Keep `docs/progress.md` lean across multi-milestone projects by archiving a completed milestone's detailed log entries and pruning superseded bullets from **Codebase Patterns & Gotchas** when a milestone finishes, then dogfood that rule on this repository's `m1` history.

## Context
- This repository's [progress.md](../progress.md) has already reached ~52 KB after 8 tasks and two dev updates, and its **Codebase Patterns & Gotchas** section includes temporary `m1`-era bullets (e.g., old PR branch names and step-number transitions) mixed with live invariants.
- Prior finding from [m2-01-run-a-milestone.md](m2-01-run-a-milestone.md): moving the *active* log out of `docs/progress.md` was tested and rejected (only ~6% startup token reduction on a single milestone). Keep the active milestone's entries inside `docs/progress.md`; archive only *completed* milestones at milestone boundaries so multi-milestone logs do not grow without bound.

## Scope
May change:
- `skills/milestone-tasks/SKILL.md`: update "Starting a new milestone" to archive the finished milestone's detailed dated entries to `docs/archive/m<N>-progress.md` (linked from the milestone summary in `docs/progress.md`) and prune stale/superseded bullets in **Codebase Patterns & Gotchas** (guidance: keep only active invariants, aiming for <= 20 concise bullets).
- `skills/milestone-tasks/references/run-review.md`, `skills/milestone-tasks/references/fix.md`, `skills/milestone-tasks/references/run.md`: ensure the commit that settles a milestone's final review includes `docs/archive/m<N>-progress.md` alongside `docs/progress.md` when archiving happens, and clarify that Mode 3 (`run-review.md`) still never edits source code, tests, or task specs.
- `skills/milestone-tasks/assets/progress-template.md`: note the milestone-end archival/pruning convention briefly.
- `README.md`: document `docs/archive/` in the project file tree and key guardrails.
- Dogfood on this repository: create `docs/archive/m1-progress.md` containing `m1`'s detailed dated entries (fixing any relative Markdown links from `docs/` to `docs/archive/`), link it from the Milestone 1 summary in `docs/progress.md`, and prune obsolete `m1`-transitional bullets from `docs/progress.md`'s **Codebase Patterns & Gotchas** (keeping all live invariants intact).

Out of scope:
- Moving the active milestone's log out of `docs/progress.md`.
- Plan review (`m3-03`), brownfield init (`m3-04`), role routing (`m3-05`), evals (`m3-06`), and version bumps (`m3-07`).

## Inputs / outputs
- Reads: `skills/milestone-tasks/SKILL.md`, `references/run-review.md`, `references/fix.md`, `references/run.md`, `assets/progress-template.md`, `README.md`, `docs/progress.md`.
- Produces: milestone-boundary archival and gotcha-pruning rules in the skill and README, plus `docs/archive/m1-progress.md` and a leaner `docs/progress.md`.

## Acceptance criteria
- [x] `SKILL.md` ("Starting a new milestone") specifies archiving the completed milestone's detailed dated entries to `docs/archive/m<N>-progress.md`, linking the archive from the milestone summary, and pruning stale **Codebase Patterns & Gotchas** bullets while keeping active milestone entries in `docs/progress.md`.
- [x] `run-review.md` and `fix.md` explicitly allow committing `docs/archive/m<N>-progress.md` with `docs/progress.md` when settling a milestone's last review (preserving Mode 3's ban on editing source code, tests, or task specs).
- [x] `docs/archive/m1-progress.md` holds `m1`'s detailed dated entries with valid relative links, `docs/progress.md` retains the Milestone 1 summary + `m2` + `m3` entries, and `wc -c docs/progress.md` is less than half of its pre-task size (under 26,000 bytes).
- [x] `docs/progress.md`'s **Codebase Patterns & Gotchas** keeps all active repo invariants (validator, 8,000-byte `SKILL.md` limit, zero-dependency rule, frontmatter keys, Unicode hygiene, sequential task rule, owner publishing rule, invocation/path rules, commit order) with stale `m1` branch/step-transition notes removed.
- [x] `wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0.

## Review focus
- Relative links moved from `docs/progress.md` into `docs/archive/m1-progress.md` (they sit one directory deeper, and `validate.py` checks `docs/**/*.md`).
- Confirm no live invariant was accidentally dropped when pruning **Codebase Patterns & Gotchas**.
- Confirm `run-review.md`'s read-only code boundary stays strict when archiving happens inside a milestone-closing review commit.
