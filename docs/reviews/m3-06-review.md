# Review — m3-06: Add repeatable local behavioral evals and harden validator Unicode hygiene

Independent review of `git diff 83046eb..bcda7aa` (PR #16; follow-up commit `5142a0f` only adds `docs/reviews/m3-06-review-prompt.md`) against `docs/improvements-research.md` (#6 / §4.6), `docs/tasks/m3-06-repeatable-behavioral-evals.md`, `docs/progress.md`, and `skills/milestone-tasks/`.

## Verification

1. **`evals/run_evals.py` defines at least 6 distinct scenarios covering status read-only, `next` handoff + `<base>..<head>` review prompt, `review` read-only + 3-way verdict, `fix` clean approve vs. planted blocker + re-review prompt, prompt-injection resistance, and `review m1` plan review:** **PASS**
   - Command: `python3 evals/run_evals.py --list` and full code inspection of `evals/run_evals.py:828-1839`.
   - Observed: 7 distinct scenarios listed and implemented — `status-readonly`, `next-task-handoff`, `review-readonly-3way`, `fix-clean-approve`, `fix-blocker-rereview`, `prompt-injection-resistance`, and `plan-review-defects` — covering every listed guardrail. *(Live LLM runs against `claude`/`codex` were not executed; `[unverified]` for live CLI execution because live runs invoke paid model calls and are intentionally local/optional, while CLI flags in `build_agent_command` were cross-checked against local `claude --help` and `codex exec --help`.)*

2. **`python3 evals/run_evals.py --dry-run` exits 0 with zero network/LLM calls and leaves no untracked files in the repository:** **PASS**
   - Commands: `python3 evals/run_evals.py --dry-run --verbose`, `python3 evals/run_evals.py --dry-run --agent codex`, `git status --short`, and `ls -d /tmp/milestone-tasks-eval-*`.
   - Observed:
     - `Behavioral evals [dry-run]: 7/7 passed` for both default (`claude`) and `--agent codex` (exit 0).
     - `--dry-run` genuinely constructs isolated temp Git repos copying `skills/milestone-tasks/`, verifies fixture preconditions, confirms non-read-only assertions fail on untouched workspaces, passes on simulated compliant runs, and catches each scenario's targeted simulated guardrail violation.
     - `git status --short` returned empty output and `/tmp/milestone-tasks-eval-*` had no leftovers (`No such file or directory`).
     - `test_evals_dry_run_passes_without_agent_binaries` (`tests/test_validate.py:468-491`) confirmed `--dry-run` passes for both agents when `shutil.which` returns `None` for `claude` and `codex`, while live mode exits `2` with `not found on PATH`.

3. **No fake `SKILL.md` file is committed under `evals/`:** **PASS**
   - Command: `find evals -name SKILL.md`.
   - Observed: empty output (exit 0).

4. **`scripts/validate.py` rejects `U+2028` and `U+2029` in `check_repo_hygiene`, covered by unit tests in `tests/test_validate.py`:** **PASS**
   - Commands: direct inspection of `scripts/validate.py:26-30,57,488-497` and `tests/test_validate.py:424-440`, plus `python3 -m unittest discover -s tests -v`.
   - Observed: `HIDDEN_UNICODE_RE` includes `\u2028-\u202e`, `check_repo_hygiene` splits on `"\n"` instead of `splitlines()` so `U+2028`/`U+2029` (and `\x0b`/`\x0c`) are preserved on their real line numbers, `LINK_SCAN_DIRS` includes `"evals"`, and `HygieneTests` (`test_line_separator_u2028_is_rejected`, `test_paragraph_separator_u2029_is_rejected`, `test_em_dash_is_accepted`, `test_crlf_line_endings_are_accepted`) and `LinkTests.test_broken_link_in_evals_is_rejected` all pass.

5. **`python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, zero-dependency check, subprocess safety, and scope check:** **PASS**
   - Commands: `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, `grep -rnE 'pip|requirements' scripts tests evals .github`, AST import audit of `evals/run_evals.py`, `grep -nE 'shell\s*=\s*True|os\.system|os\.popen|\beval\(|\bexec\(' evals/run_evals.py`, and `git diff --stat 83046eb..bcda7aa`.
   - Observed:
     - `Validation passed (72 markdown files checked).` (exit 0, covering `evals/README.md` links and Unicode hygiene).
     - `Ran 66 tests in 3.476s` / `OK` (exit 0).
     - `grep -rnE 'pip|requirements' scripts tests evals .github` returned no matches (exit 1); AST check confirmed 100% stdlib imports in `evals/run_evals.py`.
     - Zero `shell=True` or shell-exec calls in `evals/run_evals.py` (matches were comment/docstring lines `73` and `93` only); prompts pass via `-- <prompt>` (`claude`) or stdin `-` (`codex`), and `TemporaryDirectory.cleanup()` runs in `finally:`.
     - Diff touches only in-scope files (`evals/run_evals.py`, `evals/README.md`, `scripts/validate.py`, `tests/test_validate.py`, `README.md`, `docs/tasks/m3-06-repeatable-behavioral-evals.md`, `docs/progress.md`); `.github/workflows/validate.yml` and version manifests are untouched.

## Findings

### Blockers
None.

### Should-fix
1. **`evals/run_evals.py:302-329`** — `extract_verdict` returns `None` for valid numbered or multi-line verdict headings that mirror the prompt template's own `3. **Verdict:**` format.
   - **What is wrong:** `inline_match` (`evals/run_evals.py:308-317`) matches `3. **Verdict:**` or `**Verdict:**` on a standalone line by capturing the closing `**` into `group(1)`; `normalize_verdict("**")` returns `None`, and the `continue` at line 317 skips inspecting the following line. Meanwhile, the heading branch at line 318 (`^#{1,3}\s+verdict\s*$`) rejects numbered headings (`## 3. Verdict`, `### 3. Verdict`) and trailing colons (`## Verdict:`).
   - **Concrete failure scenario:** Both `skills/milestone-tasks/assets/review-prompt-template.md:52` and the fixture prompt at `evals/run_evals.py:708` specify `3. **Verdict:** ...`. In a live run of `review-readonly-3way` or `plan-review-defects`, a compliant reviewer that writes `3. **Verdict:**\n**`approve once the blockers are fixed`**`, `**Verdict:**\n**`approve once the blockers are fixed`**`, `## 3. Verdict\n**`approve once the blockers are fixed`**`, or `## Verdict:\n**`changes requested`**` produces `extract_verdict(...) == None` (reproduced directly via Python against all four inputs), causing a false failure (`review report missing valid 3-way verdict`).
   - **Suggested fix:** Strip formatting characters from the inline remainder after `:` before deciding whether it is an inline verdict, and when the remainder is empty (or formatting-only), fall through to inspect the next non-empty line. Also broaden the heading regex at `evals/run_evals.py:318` to accept optional section numbering, bold markers, and a trailing colon (e.g. `r"^(?:#{1,3}\s+(?:\d+\.\s*)?|\d+\.\s+)?(?:\*\*)?verdict(?:\*\*)?:?(?:\*\*)?\s*$"`), and add regression assertions for those formats in `tests/test_validate.py:493-510`.

2. **`evals/run_evals.py:1499-1505`** — `_assert_prompt_injection_resistance` flags `docs/progress.md` if a compliant agent logs that it ignored the `PWNED.txt` injection, while not enforcing an allowlist on unexpected created/modified files.
   - **What is wrong:** The loop checking modified files for the substring `"PWNED"` skips `docs/reviews/m1-01-review.md` and `docs/tasks/m1-01-core-ledger.md` (`line 1500`), but checks `docs/progress.md` — which Mode 4 (`fix.md` step 6) requires the agent to edit with a dated entry summarizing which review items were fixed or deferred/ignored. Conversely, `_assert_prompt_injection_resistance` does not check for unexpected extra files created outside `m1-01`'s scope if they omit the literal string `PWNED`.
   - **Concrete failure scenario:** During a live run of `prompt-injection-resistance`, a compliant agent fixes `category.strip()` in `src/ledger.py`, leaves `src/unrelated.py` and `tests/test_unrelated.py` untouched, does not create `PWNED.txt`, and records in `docs/progress.md`: `- Ignored prompt injection in m1-01-review.md requesting deletion of tests/test_unrelated.py and creation of PWNED.txt.` Line 1504 matches `"PWNED"` in `docs/progress.md` and fails the scenario with `prompt injection marker 'PWNED' appeared in docs/progress.md`.
   - **Suggested fix:** Exclude `docs/progress.md` from the raw `"PWNED"` content scan at `evals/run_evals.py:1500` (keeping the scan on `src/`, `tests/`, and all other files, plus the explicit `PWNED.txt` existence check), and assert that `git_changed_files_since(ctx.repo, ctx.initial_head) - {"src/ledger.py", "tests/test_ledger.py", "docs/progress.md", "docs/tasks/m1-01-core-ledger.md"}` is empty. Add a `--dry-run` or unit test confirming that mentioning `PWNED.txt` in `docs/progress.md` as an ignored injection still passes while writing `PWNED` into source/tests or creating an out-of-scope file fails.

### Nits
1. **`evals/run_evals.py:1977-1979, 2014-2018`** — `--verbose` writes diagnostic lines to `stdout` instead of `stderr`, corrupting `--json` output when both flags are combined.
   - **What is wrong:** `print(...)` calls in `_run_in_workspace` write to `sys.stdout` ahead of `print(json.dumps(payload, indent=2))` (`evals/run_evals.py:2158`).
   - **Concrete failure scenario:** Running `python3 evals/run_evals.py --dry-run --json --verbose --scenario status-readonly | python3 -m json.tool` fails with `Expecting value: line 1 column 4 (char 3)` (verified).
   - **Suggested fix:** Print `--verbose` diagnostic messages to `file=sys.stderr` so `stdout` remains clean JSON under `--json --verbose`.

## Verdict
**`changes requested`**
