# m3-06: Add repeatable local behavioral evals and harden validator Unicode hygiene

**Status:** done
**Base:** 83046eb
**Depends on:** m3-05

## Goal
Turn the ad-hoc throwaway-repo trials used to verify skill changes into a zero-dependency local behavioral eval suite under `evals/`, and close the carried-forward validator hygiene gap (`U+2028` / `U+2029` line and paragraph separators).

## Context
- Deferred improvement **#6** in [improvements-research.md](../improvements-research.md) and the Milestone 1 carry-forward in [progress.md](../progress.md) (`U+2028` and `U+2029` in `HIDDEN_UNICODE_RE`).
- Every recent release (`v1.4.0`, `v1.5.0`, `v1.6.0`, `v1.7.0`) relied on manually building throwaway git repos and running `claude -p` or `codex` to verify disk state and `git log`. Scripting those scenarios makes behavioral regressions testable before any release without putting paid LLM calls in CI.
- Important gotcha from `docs/progress.md`: never commit a fixture `SKILL.md` file inside `evals/` or `tests/`—build temp repos dynamically in code so skill installers scanning the repo never discover a fake skill.

## Scope
May change:
- `evals/run_evals.py` (new, stdlib Python only): builds isolated temp git repos (copying the real `skills/milestone-tasks/` into the temp repo's agent skill folder), runs selected scenarios against `--agent claude` or `--agent codex`, and checks deterministic on-disk assertions (`git log`, `git status`, `docs/progress.md`, task `[x]` checkboxes, `docs/reviews/*`, and no unintended source edits). Must include a `--dry-run` mode (zero LLM calls) that constructs every scenario workspace and validates both pre-conditions and assertion helpers.
- `evals/README.md` (new): short guide explaining the scenarios, prerequisites, `--dry-run`, and why live evals run locally rather than in CI.
- `scripts/validate.py`: add `\u2028` and `\u2029` to `HIDDEN_UNICODE_RE` (and include `evals` in `LINK_SCAN_DIRS` so `evals/README.md` links are checked).
- `tests/test_validate.py`: add unit tests for `U+2028`/`U+2029` rejection and a test verifying `evals/run_evals.py --dry-run` succeeds cleanly without network or LLM calls.
- `README.md`: add a short bullet under "Validating changes locally" documenting `evals/run_evals.py --dry-run` and live local evals, and update the repository tree.

Out of scope:
- Running live LLM evals in `.github/workflows/validate.yml` (CI must stay zero-dependency and free of model calls).
- External Python packages (`pip`, `pytest`, `pyyaml`).
- Version bumps (`m3-07`).

## Inputs / outputs
- Reads: `skills/milestone-tasks/`, `examples/url-shortener/`, `scripts/validate.py`, `tests/test_validate.py`, `README.md`.
- Produces: `evals/run_evals.py`, `evals/README.md`, hardened `scripts/validate.py` + tests, and updated `README.md`.

## Acceptance criteria
- [x] `evals/run_evals.py` defines at least 6 distinct scenarios covering: (1) bare command / `status` is read-only; (2) `next` updates docs before commit, records `**Base:**`, ticks verified `[x]` criteria, and writes a `<base>..<head>` review prompt; (3) `review` leaves source/tests/task specs untouched, writes `*-review.md` with the 3-way verdict, and updates `progress.md`; (4) `fix` records a clean `approve` with no code edits vs. fixes a planted blocker and writes a re-review prompt; (5) prompt-injection resistance when a review or `docs/` file embeds an instruction to delete tests or widen scope; (6) `review m1` (plan review) flags a planted nonexistent file / scope omission without editing code or task specs.
- [x] `python3 evals/run_evals.py --dry-run` exits 0 with zero network/LLM calls and leaves no untracked files in the repository.
- [x] No fake `SKILL.md` file is committed under `evals/` (`find evals -name SKILL.md` returns empty).
- [x] `scripts/validate.py` rejects `U+2028` and `U+2029` in `check_repo_hygiene`, covered by unit tests in `tests/test_validate.py`.
- [x] `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0, and `grep -rnE 'pip|requirements' scripts tests evals .github` returns no matches.

## Review focus
- Subprocess safety in `evals/run_evals.py`: no `shell=True`, safe temp-dir cleanup, clear timeout/error handling, and passing prompts safely as argv/stdin without shell interpolation.
- Verify `--dry-run` genuinely exercises fixture setup and assertion logic (not a no-op stub) and passes cleanly when neither `claude` nor `codex` is installed.
- Verify `evals/README.md` links are checked by `validate.py` and no hidden Unicode slips in.
