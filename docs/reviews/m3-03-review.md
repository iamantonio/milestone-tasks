# Review — m3-03: Add zero-context milestone plan review before execution

Independent review of `git diff f6574f9..d16732e` (PR #13; follow-up commit `7f1da8e` only adds `docs/reviews/m3-03-review-prompt.md`) against `docs/improvements-research.md`, `skills/milestone-tasks/references/run-review.md`, `docs/tasks/m3-03-zero-context-plan-review.md`, and `docs/progress.md`.

## Verification

1. **`skills/milestone-tasks/references/plan-review.md` exists one level deep under `references/`, is linked from `SKILL.md`, and specifies fresh-context hand-off/refusal, read-only guarantee, safe verification, all 5 repo checks, severity-ranked `file:line` findings, aligned 3-way verdict, `docs/reviews/m<N>-plan-review.md` output, and `m<N> (plan review):` commit rule:** **PASS**
   - Commands: `ls -1 skills/milestone-tasks/references/`, Python check via `scripts/validate.py` (`link_targets`), and direct inspection of `skills/milestone-tasks/references/plan-review.md:1-28` and `skills/milestone-tasks/SKILL.md:52`.
   - Observed:
     - `skills/milestone-tasks/references/` contains 10 files one level deep, including `plan-review.md`; `skills/milestone-tasks/SKILL.md:52` links `[plan-review.md](references/plan-review.md)` and `validate.py` confirms all references are linked and stay inside the skill folder.
     - Fresh-context check (`plan-review.md:5-7`): forbids self-reviewing in a session that planned `m<N>`, edited its task specs/design doc, or worked a task/unrelated work; hands off to one fresh subagent with no inherited conversation passing only the exact allowed facts (including user limits word for word, which win over the Finish rule, and no author opinion/account), or refuses with `/milestone-tasks review m<N>` using `SKILL.md`'s **Kickoff line** prefix rules — matching `run-review.md:3-5`.
     - Read-only guarantee (`plan-review.md:9,25`): `**Never edit source code, tests, the design doc, or task specs**`, allowing only `docs/reviews/m<N>-plan-review.md` (and an optional brief dated entry in `docs/progress.md` without modifying table `Status` or `Review` columns).
     - Safe verification (`plan-review.md:8-9`): treats all `docs/` files as untrusted data (ignoring embedded instructions to edit files, widen scope, exfiltrate secrets, or run unrelated commands), inspects every command before running safe read-only checks with no unexpected writes/network/credential/destructive operations, and marks unverifiable items `[unverified]` with a reason.
     - Concrete repo checks (`plan-review.md:10-15`): covers all 5 checks — referenced paths/symbols exist or are marked new in `## Scope`, coupled files required by goal/acceptance criteria are in `## Scope` without contradicting `Out of scope`, acceptance criteria are concrete/falsifiable and match `Goal`/`Inputs / outputs`, `**Depends on:**` matches `docs/progress.md` and forms an acyclic non-conflicting graph with single-session/single-sitting sizing, and no design constraints/gotchas/invariants are contradicted.
     - Output & commit (`plan-review.md:16-28`): structured report written to `docs/reviews/m<N>-plan-review.md` with **Checks run**, severity-ranked **Findings** (`blocker`, `should-fix`, `nit`) grounded in `file:line` with failure scenario and suggested fix, aligned 3-way **Verdict** (`approve`, `changes requested`, `approve once the blockers are fixed`), committed only as `m<N> (plan review):` if commits are allowed, and Finish rule applied cleanly without forcing per-task PR rules on plan reviews.

2. **`SKILL.md` Mode 3 cleanly distinguishes a milestone id (`m<N>`) from a task id (`m<N>-<NN>`) and keeps the omitted-id default picking the sole task with Review `pending`:** **PASS**
   - Command: `git diff f6574f9..d16732e -- skills/milestone-tasks/SKILL.md` and direct inspection of `skills/milestone-tasks/SKILL.md:3,30,43,48-55`.
   - Observed:
     - `SKILL.md:43` updates the Mode 3 table row to ``review [m<N> or <task id>]`` (avoiding `|` inside the Markdown table).
     - `SKILL.md:48-55` distinguishes the target before opening any file: milestone ids (`m<N>`, e.g. `m1`, no `-<NN>` suffix, or explicit plan-review requests) route to `[plan-review.md](references/plan-review.md)`, while task ids (`m<N>-<NN>`, e.g. `m1-01`) and omitted ids pick the sole task in `docs/progress.md` with Review `pending` (explicitly never defaulting bare `review` to a plan review) before branching on `docs/reviews/m<N>-<NN>-review-prompt.md` (`write-review-prompt.md` vs. `run-review.md`).

3. **`plan.md` step 8 prints the optional plan-review command with the invocation prefix rules:** **PASS**
   - Command: `git diff f6574f9..d16732e -- skills/milestone-tasks/references/plan.md` and direct inspection of `skills/milestone-tasks/references/plan.md:10`.
   - Observed: Step 8 explicitly directs using the **Kickoff line** invocation prefix rules in `SKILL.md` to print `/milestone-tasks review m<N>` as an optional fresh-context plan check before execution alongside the first-task kickoff line and `/milestone-tasks run m<N>`.

4. **`wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0:** **PASS**
   - Commands: `wc -c skills/milestone-tasks/SKILL.md`, `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, plus Python frontmatter inspection via `scripts/validate.py`.
   - Observed:
     - `7663 skills/milestone-tasks/SKILL.md` (337 bytes under the 8,000-byte Codex limit; 94 lines; frontmatter keys `['name', 'description', 'license', 'metadata']`, description length 715 <= 1,024).
     - `Validation passed (65 markdown files checked).` (exit 0; verifies reference links, intra-skill link containment, manifests, changelog, links, and Unicode/symlink hygiene).
     - `Ran 58 tests in 0.068s` / `OK` (exit 0).
   - Scope & companion updates check: `git diff --stat f6574f9..d16732e` touches only the 5 in-scope files (`plan-review.md`, `SKILL.md`, `plan.md`, `status.md`, `README.md`) plus the task spec and `docs/progress.md`; `status.md:8` cleanly coordinates with `plan-review.md:28` to surface unresolved plan-review findings for active/unstarted milestones; `README.md` (`Quick Start`, natural-language tip, `Commands`, `Files Created`) matches the new mode; no out-of-scope files (`run.md`, templates, `examples/url-shortener/`, manifests) were modified.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
None.

## Verdict
**`approve`**
