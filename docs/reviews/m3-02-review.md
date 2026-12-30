# Review — m3-02: Archive finished milestones and prune stale gotchas

Independent review of `git diff a2aab8a..f978e9d` (PR #12; follow-up commit `ac2f464` only adds `docs/reviews/m3-02-review-prompt.md`) against `docs/improvements-research.md`, `docs/tasks/m2-01-run-a-milestone.md`, `docs/tasks/m3-02-milestone-archive-and-gotcha-pruning.md`, and `docs/progress.md`.

## Verification

1. **`SKILL.md` ("Starting a new milestone") specifies archiving completed milestone entries to `docs/archive/m<N>-progress.md`, linking the archive from the summary, and pruning stale gotchas while keeping active milestone entries in `docs/progress.md`:** **PASS**
   - Command: `git diff a2aab8a..f978e9d -- skills/milestone-tasks/SKILL.md` and direct inspection of `skills/milestone-tasks/SKILL.md:83-91`.
   - Observed:
     - `skills/milestone-tasks/SKILL.md:87`: requires appending a milestone summary linking the archive below.
     - `skills/milestone-tasks/SKILL.md:88`: requires moving the completed milestone's detailed dated entries into `docs/archive/m<N>-progress.md` (updating relative links that move one directory deeper), while keeping the milestone summary and any active milestone's entries in `docs/progress.md` (respecting the prior rejection of moving active logs out of `docs/progress.md`).
     - `skills/milestone-tasks/SKILL.md:89`: requires pruning stale or superseded bullets from **Codebase Patterns & Gotchas**, keeping only active invariants (aiming for <= 20 concise bullets).

2. **`run-review.md` and `fix.md` explicitly allow committing `docs/archive/m<N>-progress.md` with `docs/progress.md` when settling a milestone's last review (preserving Mode 3's ban on editing source code, tests, or task specs):** **PASS**
   - Command: `git diff a2aab8a..f978e9d -- skills/milestone-tasks/references/run-review.md skills/milestone-tasks/references/fix.md skills/milestone-tasks/references/run.md` and direct inspection of all three files.
   - Observed:
     - `skills/milestone-tasks/references/run-review.md:8`: keeps `**Never edit source code, tests, or task specs**` and limits edits strictly to `docs/reviews/m<N>-<NN>-review.md`, `docs/progress.md`, and (when settling a milestone's last review) `docs/archive/m<N>-progress.md`.
     - `skills/milestone-tasks/references/run-review.md:12,14`: directs milestone-closing clean approvals to complete **Starting a new milestone** in `SKILL.md` and commit only `docs/reviews/m<N>-<NN>-review.md`, `docs/progress.md`, and `docs/archive/m<N>-progress.md` — never source code, tests, or task specs.
     - `skills/milestone-tasks/references/fix.md:6-8,13-15`: covers milestone closeout and committing `docs/archive/m<N>-progress.md` alongside `docs/progress.md` in both the clean-approval path (step 3) and the fix path (steps 6–7), and prints `/milestone-tasks plan m<N+1>` when the milestone completes.
     - `skills/milestone-tasks/references/run.md:34`: checks at milestone end that both the milestone summary and `docs/archive/m<N>-progress.md` (with pruned gotchas) were written and committed with the settling record, without opening or merging anything just to add them.

3. **`docs/archive/m1-progress.md` holds `m1`'s detailed dated entries with valid relative links, `docs/progress.md` retains Milestone 1 summary + `m2` + `m3` entries, and `wc -c docs/progress.md` is less than half of its pre-task size (under 26,000 bytes):** **PASS**
   - Commands: `wc -c docs/progress.md` and Python verification comparing `a2aab8a:docs/progress.md` against `docs/archive/m1-progress.md` and `docs/progress.md` plus link/anchor resolution checks.
   - Observed:
     - `docs/archive/m1-progress.md` (38,086 bytes) contains all 15 `m1` detailed dated entries (`Milestone 1 planned` plus `m1-01` through `m1-07` and their 7 `review fixes` entries), matching `a2aab8a:docs/progress.md` byte-for-byte (0 mismatches).
     - All 3 Markdown links in `docs/archive/m1-progress.md:3` (`../progress.md`, `../progress.md#log`, `../improvements-research.md`) resolve to existing files and valid heading anchors; the archived entries themselves contain no relative Markdown links.
     - `docs/progress.md` retains `Milestone 1 complete` (linking `archive/m1-progress.md` at lines 47 and 56), `m2-01` and `m2-01 (fix)`, the 1.5.0/1.6.0/1.7.0 development updates, `Milestone 3 planned`, `m3-01` and `m3-01 review approved`, and `m3-02`.
     - `wc -c docs/progress.md` -> `24909 docs/progress.md` (under 26,000 bytes and 41.2% of the pre-task 60,409 bytes).

4. **`docs/progress.md`'s **Codebase Patterns & Gotchas** keeps all active repo invariants with stale `m1` branch/step-transition notes removed:** **PASS**
   - Command: `diff -u <(git show a2aab8a:docs/progress.md | awk '/^## Codebase Patterns/,/^## Log/') <(awk '/^## Codebase Patterns/,/^## Log/' docs/progress.md)`.
   - Observed:
     - Retained 15 concise active bullets (`docs/progress.md:28-42`, <= 20): effort shadow mode, 3-way review verdict alignment (including capitalization/formatting rule), `validate.py` + `unittest` + manifest/changelog/link/fixture invariants, 8,000-byte `SKILL.md` budget and self-contained mode rules, zero-dependency rule, 6 frontmatter keys + YAML string rule, Unicode hygiene, sequential task order, owner publishing gate, invocation prefixes, per-agent skill paths, `.claude-plugin/marketplace.json` rules, Mode 2/4 commit order, milestone-closeout archival/pruning rule, and throwaway-repo testing.
     - Removed only the obsolete `m1` PR branch names (`claude/quirky-volta-jiehdg`, `claude/project-thread-kxb8fi`) and `m1-02` step-number transition wording, with no live invariant dropped.

5. **`wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0:** **PASS**
   - Commands: `wc -c skills/milestone-tasks/SKILL.md`, `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`.
   - Observed:
     - `7218 skills/milestone-tasks/SKILL.md` (782 bytes below the 8,000-byte Codex limit; frontmatter untouched with only allowed keys).
     - `Validation passed (62 markdown files checked).` (exit 0; includes `docs/archive/m1-progress.md` and `docs/reviews/m3-02-review-prompt.md`).
     - `Ran 58 tests in 0.068s` / `OK` (exit 0).
   - Scope check: `git diff --stat a2aab8a..f978e9d` touches only the 8 files listed in `## Scope` plus `docs/tasks/m3-02-milestone-archive-and-gotcha-pruning.md`; `README.md` (`Quick Start`, `Key Guardrails`, `Files Created`) and `skills/milestone-tasks/assets/progress-template.md` match the new convention; no out-of-scope files or version bumps were touched.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
None.

## Verdict
**`approve`**
