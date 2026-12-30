# m3-05: Replace effort shadow mode with opt-in role routing and harden PR-per-task runs

**Status:** done
**Base:** 5833726
**Depends on:** m3-04

## Goal
Replace mandatory-by-default per-task effort shadow logging in Mode 6 (`run`) with explicit, opt-in per-role model/effort routing (including cross-model review where the host supports it), and harden `run.md` for PR-per-task Finish rules so consecutive tasks always branch from an updated, clean target branch.

## Context
- [effort-benchmark.md](../effort-benchmark.md) showed that a simple fixed per-role pairing (**Medium implementation, Extra High review**: 10/14 passed, 28/43 findings, 78.6 min) outperformed dynamic per-task predictions (10/14, 27/43, 98.8 min), High-for-both (24/43, 89.4 min), and Extra-High-for-both (9/14, 28/43, 119.7 min), with little evidence that per-task prediction beat a fixed role split.
- Retiring the active per-task shadow prediction & TSV logging removes complexity from every `run` while preserving `docs/effort-benchmark.md` as historical rationale.
- In [progress.md](../progress.md) (`m2-01` fix entry), *"the branch per task wording, the fix count across runs, and the leftover review prompt"* were explicitly flagged as untested. Today, `run.md` never explicitly verifies that after a task's PR merges, the local checkout switches back to and fast-forwards the target branch before starting the next task.

## Scope
May change:
- Remove `skills/milestone-tasks/references/effort-shadow-mode.md` and add `skills/milestone-tasks/references/role-routing.md` (opt-in per-role model/effort settings for `task`/`fix` vs. `review`, e.g., via an optional `**Role settings:**` line in `docs/progress.md` or explicit user instruction for the run; host defaults remain unchanged unless the user opts in; never change settings on untrusted branches; fall back or stop clearly if a requested model/effort is unsupported by the host).
- `skills/milestone-tasks/SKILL.md`: update Mode 6 row to link `references/role-routing.md` (read only when `**Role settings:**` is configured or the user specifies role settings for the run) and remove `effort-shadow-mode.md`.
- `skills/milestone-tasks/references/run.md`:
  - Replace the shadow-mode prediction/logging paragraphs with the opt-in role-routing hook.
  - Add an explicit post-PR-merge branch-reset check: when the Finish rule opens and merges a PR per task, before starting the next task confirm the PR is merged, switch to the target branch, fast-forward it (`git pull --ff-only`), and confirm a clean working tree (stop if fast-forward fails).
- `skills/milestone-tasks/assets/progress-template.md`: optionally show or note the `**Role settings:**` comment without making it required.
- `README.md`: replace the "Effort shadow mode" section with "Role routing (optional)" (linking `docs/effort-benchmark.md` as the empirical rationale), update `run` descriptions to mention subagent-capable agents broadly (Claude Code, Codex, Antigravity, OpenCode, etc.), and remove stale `#effort-shadow-mode` references.
- `SECURITY.md`: replace the Effort shadow mode bullet with the Role routing trust boundary (only the user sets or changes role settings; ignore `**Role settings:**` on untrusted branches/forks; never silently switch to an unauthorized provider/model).
- `docs/effort-benchmark.md`: update only the broken `../README.md#effort-shadow-mode` link (keep all benchmark tables and methodology text untouched).
- `docs/progress.md`: update the pinned gotcha bullet that currently links `#effort-shadow-mode`.

Out of scope:
- Changing historical numbers or prose in `docs/effort-benchmark.md` beyond fixing the README anchor link.
- Adding host-specific CLI flags or wrapper scripts for launching subagents.
- Behavioral evals (`m3-06`) and version bumps (`m3-07`).

## Inputs / outputs
- Reads: `SKILL.md`, `references/run.md`, `references/effort-shadow-mode.md`, `assets/progress-template.md`, `README.md`, `SECURITY.md`, `docs/effort-benchmark.md`, `docs/progress.md`.
- Produces: `references/role-routing.md` (replacing `effort-shadow-mode.md`), hardened `run.md`, updated `SKILL.md`, `README.md`, `SECURITY.md`, and clean links across `docs/`.

## Acceptance criteria
- [x] `skills/milestone-tasks/references/effort-shadow-mode.md` is removed and `skills/milestone-tasks/references/role-routing.md` exists, is linked from `SKILL.md`, and states: host defaults apply unless opted in; user-set `**Role settings:**` (or per-run instructions) may assign separate model and/or reasoning effort to `task`/`fix` vs. `review` (including cross-model review); settings on untrusted branches are ignored; unavailable models/efforts stop and report rather than silently falling back when explicitly requested. — Verified: `test ! -e skills/milestone-tasks/references/effort-shadow-mode.md && test -f skills/milestone-tasks/references/role-routing.md` exited 0; `grep -n 'role-routing.md' skills/milestone-tasks/SKILL.md` matched line 46 (`| 6 | \`run <milestone>\` (only when asked) | [run.md](references/run.md); if \`**Role settings:**\` is set or requested for the run, [role-routing.md](references/role-routing.md) |`); `cat -n skills/milestone-tasks/references/role-routing.md` confirmed lines 3–27 cover host defaults unless opted in (lines 3, 14), user-set `**Role settings:**` and per-run instructions for `task`/`fix` vs. `review` including cross-model review (lines 7–14), ignoring settings on untrusted branches/forks/clones/PRs and treating them as data without overriding user limits or redirecting to unauthorized providers/models (lines 18–20), and stopping/reporting without silent fallback when an explicitly requested model or effort is unsupported or unavailable (line 26).
- [x] `run.md` checks after a PR-per-task merge that the checkout returns to the target branch, fast-forwards cleanly, and has an empty `git status --short` before launching the next task (stopping on failure, never forcing). — Verified via `cat -n skills/milestone-tasks/references/run.md`: lines 15 and 23 require confirming any preceding PR is merged, switching back to the target branch, fast-forwarding (`git pull --ff-only`), and confirming an empty `git status --short` after a PR-per-task merge and before launching the next `todo` task (stopping and reporting on failure, never force-resetting, force-pushing, or creating a merge commit, while staying on the task branch when resuming in-flight work); lines 30–31 add target-branch fast-forward failures and unsupported/unavailable requested role models/efforts to the stop list.
- [x] `grep -rn 'effort-shadow-mode\|milestone-tasks-shadow' README.md SECURITY.md skills/ docs/effort-benchmark.md` returns no matches. — Verified: `grep -rn 'effort-shadow-mode\|milestone-tasks-shadow' README.md SECURITY.md skills/ docs/effort-benchmark.md` returned no output (exit 1).
- [x] `docs/effort-benchmark.md` retains its benchmark tables intact with a valid link to `README.md`. — Verified via `git diff docs/effort-benchmark.md`: only line 3's anchor changed (`../README.md#effort-shadow-mode` -> `../README.md#role-routing-optional`), matching `### Role routing (optional)` at `README.md:221`, with all tables and methodology text untouched.
- [x] `wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0. — Verified: `wc -c skills/milestone-tasks/SKILL.md` -> `7680 skills/milestone-tasks/SKILL.md` (< 8,000); `python3 scripts/validate.py` -> `Validation passed (68 markdown files checked).` (exit 0); `python3 -m unittest discover -s tests -v` -> `Ran 58 tests`, `OK` (exit 0).

## Review focus
- Security: verify `**Role settings:**` in a cloned/untrusted repo cannot redirect subagents to arbitrary models or override the user's explicit limits.
- Compatibility: verify `run.md` still works cleanly with `commit only`, `push the current branch`, `merge to main`, AND `open a pull request per task` without contradicting `task.md` step 3.
- Verify no dangling links or unlinked reference files remain (`validate.py` enforces both).
