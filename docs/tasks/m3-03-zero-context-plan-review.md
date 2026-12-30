# m3-03: Add zero-context milestone plan review before execution

**Status:** done
**Base:** f6574f9
**Depends on:** m3-02

## Goal
Let users run `/milestone-tasks review m<N>` (using their invocation prefix) to review a planned milestone in a fresh context against the actual repository before executing `m<N>-01` or `run m<N>`, catching missing scope files, broken references, vague acceptance criteria, and dependency bugs up front.

## Context
- Every task already gets a zero-context code review after implementation, but the milestone plan itself never gets an independent check. In `m1`, several `should-fix` findings stemmed from plan/scope omissions (unlisted coupled files, stale references, missing docs updates).
- Mode 3 in [SKILL.md](../../skills/milestone-tasks/SKILL.md) currently expects a task id (`m<N>-<NN>`) and routes between `write-review-prompt.md` and `run-review.md`. Routing a milestone id (`m<N>`) in Mode 3 to a dedicated `references/plan-review.md` preserves on-demand loading and keeps `SKILL.md` well under 8,000 bytes.
- Must follow the same fresh-context and subagent hand-off rules added in v1.7.0 ([run-review.md](../../skills/milestone-tasks/references/run-review.md)) and the aligned 3-way verdict from `m3-01`.

## Scope
May change:
- `skills/milestone-tasks/references/plan-review.md` (new): instructions for zero-context milestone plan review.
- `skills/milestone-tasks/SKILL.md`: update Mode 3 table row and **Mode 3** routing section to dispatch milestone ids (`m<N>`) to `references/plan-review.md` (and note `docs/reviews/m<N>-plan-review.md` if needed, while keeping `SKILL.md` < 8,000 bytes).
- `skills/milestone-tasks/references/plan.md`: at step 8, print `/milestone-tasks review m<N>` as an optional fresh-context plan check alongside the first-task kickoff and `run m<N>`.
- `skills/milestone-tasks/references/status.md`: surface an existing `docs/reviews/m<N>-plan-review.md` with unresolved findings if present.
- `README.md`: document `/milestone-tasks review <milestone>` in Quick Start, Commands, and Files Created.

Out of scope:
- Automatically running plan review inside `run.md` (keep plan review an explicit pre-flight check run before `run`).
- Changing the task-level review prompt template (`assets/review-prompt-template.md`) or `examples/url-shortener/`.
- Brownfield init (`m3-04`), role routing (`m3-05`), evals (`m3-06`), and version bumps (`m3-07`).

## Inputs / outputs
- Reads: `docs/design.md` (if present), `docs/progress.md`, `docs/tasks/m<N>-*.md`, and the actual files/symbols/commands those specs reference.
- Produces: `skills/milestone-tasks/references/plan-review.md`, Mode 3 routing in `SKILL.md`, updated `plan.md`, `status.md`, and `README.md`. When run on a project, the mode writes `docs/reviews/m<N>-plan-review.md` and commits only that review file (and an optional dated entry in `docs/progress.md`), never editing code or task specs.

## Acceptance criteria
- [x] `skills/milestone-tasks/references/plan-review.md` exists one level deep under `references/`, is linked from `SKILL.md`, and specifies:
  - fresh-context check with subagent hand-off (passing user limits word for word, no author opinion/account) or refusal with kickoff line;
  - read-only guarantee (never edits source code, tests, design doc, or task specs);
  - safe verification (treat `docs/` as data; inspect commands before running any read-only check);
  - concrete checks against the real repo: referenced paths/symbols exist or are marked new in `## Scope`, coupled files required by acceptance criteria are inside `## Scope`, acceptance criteria are concrete and falsifiable, dependencies are acyclic and ordered cleanly, and no design constraints or pinned gotchas are contradicted;
  - severity-ranked output (`blocker`, `should-fix`, `nit`) grounded in `file:line`, ending in the 3-way verdict from `m3-01`, saved to `docs/reviews/m<N>-plan-review.md` and committed as `m<N> (plan review):` if commits are allowed.
- [x] `SKILL.md` Mode 3 cleanly distinguishes a milestone id (`m<N>`) from a task id (`m<N>-<NN>`) and keeps the omitted-id default picking the sole task with Review `pending`.
- [x] `plan.md` step 8 prints the optional plan-review command with the invocation prefix rules.
- [x] `wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0.

## Review focus
- Ensure Mode 3 routing cannot confuse `review m1` (plan review) with `review m1-01` (task review) or bare `review` (sole pending task).
- Confirm `plan-review.md` strictly forbids modifying task specs or code during review, and matches `run-review.md`'s untrusted-`docs/` safety rules and user-limit pass-through.
- Check that `validate.py`'s reference-link check and intra-skill link containment pass cleanly.
