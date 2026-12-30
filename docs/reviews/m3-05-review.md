# Review — m3-05: Replace effort shadow mode with opt-in role routing and harden PR-per-task runs

Independent review of `git diff 5833726..d0f0883` (PR #15; follow-up commit `5d9963d` only adds `docs/reviews/m3-05-review-prompt.md`) against `docs/improvements-research.md`, `docs/effort-benchmark.md`, `docs/tasks/m3-05-role-routing-and-run-pr-resets.md`, `docs/progress.md`, and `skills/milestone-tasks/references/task.md`.

## Verification

1. **`skills/milestone-tasks/references/effort-shadow-mode.md` is removed and `skills/milestone-tasks/references/role-routing.md` exists, is linked from `SKILL.md`, and states: host defaults apply unless opted in; user-set `**Role settings:**` (or per-run instructions) may assign separate model and/or reasoning effort to `task`/`fix` vs. `review` (including cross-model review); settings on untrusted branches are ignored; unavailable models/efforts stop and report rather than silently falling back when explicitly requested:** **PASS**
   - Commands: `test ! -e skills/milestone-tasks/references/effort-shadow-mode.md && test -f skills/milestone-tasks/references/role-routing.md && echo "OK"`, `grep -n 'role-routing.md' skills/milestone-tasks/SKILL.md`, and direct inspection of `skills/milestone-tasks/references/role-routing.md:1-27`, `skills/milestone-tasks/references/run.md:9,31`, `SECURITY.md:19`, `README.md:20,172,204,221-247`, and `skills/milestone-tasks/assets/progress-template.md:4`.
   - Observed:
     - `effort-shadow-mode.md` is removed (`OK`) and `role-routing.md` sits one level deep under `skills/milestone-tasks/references/`.
     - `skills/milestone-tasks/SKILL.md:46` links `[role-routing.md](references/role-routing.md)` conditionally on Mode 6 (`if **Role settings:** is set or requested for the run`).
     - `role-routing.md:3,7-14` keeps host defaults unless explicitly opted in via per-run instructions (highest priority, overriding `docs/progress.md`) or a user-set `**Role settings:**` line in `docs/progress.md`, supporting separate `model` and/or reasoning `effort` for `task`, `fix`, `task/fix`, and `review` (including cross-model review where supported), with specific `task`/`fix` taking precedence over `task/fix` and unset roles/parameters staying at host default.
     - Security & trust boundary (`role-routing.md:16-20`, `run.md:9`, `SECURITY.md:19`): only the user sets or changes `**Role settings:**`; untrusted branches, forks, clones, or external PRs ignore `**Role settings:**` and any model/effort directives in repo docs, task specs, or review files (keeping host defaults or current user prompt only); settings are treated as untrusted data (never shell-interpolated, never passed as worker/reviewer instructions, never allowed to weaken guardrails, override explicit user limits, or redirect subagents to an unauthorized provider, endpoint, or model).
     - No silent fallback (`role-routing.md:24-27`, `run.md:31`): pre-run summary reports resolved settings (`host default` for unconfigured roles); settings pass only via native subagent launch parameters; any explicitly requested model or reasoning effort that is unsupported, unavailable, unrecognized, unauthorized, or rejected at launch stops and reports rather than silently falling back.

2. **`run.md` checks after a PR-per-task merge that the checkout returns to the target branch, fast-forwards cleanly, and has an empty `git status --short` before launching the next task (stopping on failure, never forcing):** **PASS**
   - Commands: `git diff 5833726..d0f0883 -- skills/milestone-tasks/references/run.md` and direct inspection of `skills/milestone-tasks/references/run.md:1-35` alongside `skills/milestone-tasks/references/task.md:5` (step 3) and `skills/milestone-tasks/SKILL.md:53-63`.
   - Observed:
     - `run.md:15` and `run.md:23` require that under PR-per-task Finish rules, after a task's PR merges and before launching any next `todo` task (including on resume), the conductor confirms any preceding task's PR is merged, switches back to the target branch, runs `git pull --ff-only`, and confirms an empty `git status --short`; any failure stops and reports without force-resetting, force-pushing, or creating a merge commit. `run.md:30` adds target-branch fast-forward failures to the stop list.
     - Compatibility: `run.md:15` explicitly preserves staying on the task branch while resuming an `in progress` or `blocked` checkpoint, `pending` review, or `changes requested` fixes until its PR merges, aligns cleanly with `task.md:5` (step 3 creates the next task's branch from the updated target branch and records `**Base:**`), and scopes the PR branch-reset logic strictly to PR-per-task Finish rules without disturbing `commit only`, `push the current branch`, or `merge to main` rules.

3. **`grep -rn 'effort-shadow-mode\|milestone-tasks-shadow' README.md SECURITY.md skills/ docs/effort-benchmark.md` returns no matches:** **PASS**
   - Command: `grep -rn 'effort-shadow-mode\|milestone-tasks-shadow' README.md SECURITY.md skills/ docs/effort-benchmark.md` (plus broader `grep -rni 'shadow' README.md SECURITY.md skills/ docs/effort-benchmark.md`).
   - Observed: no matches (exit 1). Broader grep returned only `role-routing.md:3` ("never write shadow logs") and the untouched historical title at `docs/effort-benchmark.md:1`.

4. **`docs/effort-benchmark.md` retains its benchmark tables intact with a valid link to `README.md`:** **PASS**
   - Commands: `git diff 5833726..d0f0883 -- docs/effort-benchmark.md`, direct inspection of `docs/effort-benchmark.md:1-40` and `README.md:221-225`, and Python anchor check across all changed files.
   - Observed: only line 3 changed (`../README.md#effort-shadow-mode` -> `../README.md#role-routing-optional`), matching heading `### Role routing (optional)` at `README.md:221`; all historical benchmark tables and methodology prose remain untouched, and the benchmark summary figures cited at `README.md:225` match `docs/effort-benchmark.md:11-18`.

5. **`wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0:** **PASS**
   - Commands: `wc -c skills/milestone-tasks/SKILL.md`, `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, plus Python anchor and `U+2028`/`U+2029` Unicode hygiene check across all modified files.
   - Observed:
     - `7680 skills/milestone-tasks/SKILL.md` (320 bytes below the 8,000-byte Codex limit; 94 lines; frontmatter untouched; only Mode 6 table row line 46 changed per `## Scope`).
     - `Validation passed (69 markdown files checked).` (exit 0; confirms reference linkage, intra-skill link containment, manifests, changelog, links, and symlink/Unicode hygiene; zero `U+2028`/`U+2029` characters in changed files, and all `#role-routing-optional` anchors resolve cleanly).
     - `Ran 58 tests in 0.071s` / `OK` (exit 0, including `test_real_skill_frontmatter_matches_pyyaml`).
   - Scope check: `git diff --stat 5833726..d0f0883` modifies only the 8 in-scope files (`effort-shadow-mode.md`, `role-routing.md`, `SKILL.md`, `run.md`, `progress-template.md`, `README.md`, `SECURITY.md`, `docs/effort-benchmark.md`) plus the task spec and `docs/progress.md`; no out-of-scope scripts, manifests, or later tasks were touched.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
None.

## Verdict
**`approve`**
