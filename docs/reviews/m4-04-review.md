# Review — m4-04: Make reviewers show how they tried to break the work

Independent review on 2026-12-30 of `git diff 1130684..669fa72` (one commit, PR #22), against D4 and the constraints in `docs/m4-design.md`, the task spec, and the template, `write-review-prompt.md`, `run-review.md`, `plan-review.md`, `milestone-review.md`, `run.md` and `fix.md` read in full. No source, test or spec was changed, and no paid model call was made.

## Verification

1. **Same section order:** **PASS.** Read in the template (lines 55 to 62), `write-review-prompt.md:19`, `run-review.md:17-20`, `plan-review.md:24-30` and `milestone-review.md:43-46`. `test_review_files_agree_on_the_report_sections` -> `ok`; it fails if the Probes section is renamed in the template or removed from `run-review.md`.
2. **What Probes requires:** **PASS**, by reading: at least three attempts beyond the acceptance criteria, the exact input or starting state, the observed result or `[unverified]`, and a `Not checked:` line, in all five files. Each one also has docs and instructions probed by following a starting state (`plan-review.md:18` does this for the plan).
3. **Claims, unnamed behavior, grounded findings:** **PASS.** `grep -c` finds "claim", "reasonable user would expect", "real failure scenario" and `file:line` in each of the five files.
4. **Check before recording, stop in `run`:** **PASS.** `run-review.md:21`, `plan-review.md:31` and `milestone-review.md:49` come before the status table, the commit, the closeout and the **Finish rule** (a plan review closes nothing, so its line leaves that out). `run.md:42` and `run.md:53` stop and never start a second reviewer.
5. **Two new scenarios:** **PASS** for what the criterion lists. Both are in `evals/README.md:23-24`. One check that was added on top doesn't do what it says: should-fix 1.
6. **`extract_verdict` with a Probes section:** **PASS.** `test_evals_verdict_and_probes_of_a_report` -> `ok`.
7. **Fixture prompt from the tested template:** **PASS.** `test_evals_review_prompt_comes_from_the_tested_template` -> `ok`, and it fails if the prompt is read from a fixed path.
8. **Checks:** **PASS**, all exit 0.
   - `python3 scripts/validate.py` -> `Validation passed (94 markdown files checked).`
   - `python3 -m unittest discover -s tests -v` -> `Ran 78 tests`, `OK`
   - `python3 evals/run_evals.py --dry-run` -> `12/12 passed`, also with `--agent codex`
9. **Live comparison:** `[unverified]`. It makes paid model calls, which the user hasn't approved. The progress entry records this with the reason, claims no result, and says that `write-review-prompt.md` isn't covered. The criterion allows that.

**Constraints:** `SKILL.md` is unchanged at 7,808 bytes. Step numbers in `run-review.md` are the same, no mode opens another mode's file, and there are no new dependencies. Every changed file is in `## Scope`, plus the task's own spec and progress log. `README.md` and `evals/README.md` match the mode files, except for should-fix 1.

**Old and new prompts:** with the new `evals/run_evals.py` in a temporary worktree at `1130684` (removed afterwards), the prompts of both scenarios differ from the current ones only in the lines in which the two templates differ, and in the commit hashes. The script also passes a dry run of both scenarios on `v1.5.0`, `v1.6.0`, `v1.7.0` and `v1.8.0`. In `review-unnamed-input`, no doc, spec, test or prompt names an empty ledger, and neither do the skill files copied into the fixture.

**Earlier checks:** the refactored `review-readonly-3way` still has every check it had before. It now also checks the Review column after an `approve`.

**States followed through the text:**

| Starting state | Where it ends |
| --- | --- |
| `run`: a review step wrote a report without Probes, `approve`, already merged | Stops, names the report, the verdict and the merge (`run.md:53`) |
| The same, not merged | Stops. The same command then retries the **Finish rule** and goes on, as D4 asks |
| The same, `changes requested` | Stops. The same command then starts the fix |
| A resumed run meets an older report without Probes | Goes on: this step didn't write it |
| A milestone review step that only closes out, or a fix step | Goes on: neither writes a report |
| `review m1-01` with a saved prompt from an older version | Probes are still required (`run-review.md:10` and `run-review.md:18`) |
| Re-review of a milestone fix | Probes are aimed at the fix (`milestone-review.md:38`) |
| Work that survives every probe | Recorded as a good result; each file forbids adding a weak finding |

No wording was found that lets the acceptance criteria count as probes, or that pushes a reviewer to pad.

**Eval checks against other report shapes:** the parsers find the verdict and the findings by severity in all 19 real review reports that were in `docs/reviews/` before this one. For `review-unnamed-input`, simulated reports were tried too:
- **21 correct ones: 12 pass, 9 fail.** Findings under `### Should-fix` as a list, a numbered list or a table pass, and so do links and line ranges with an en dash. The 9 failures leave the template's format (severity in its own field, after an `S1` label or in a later table column, `:L22`, a backtick before the colon, only the import line cited, a separate `**Verification:**` paragraph inside a finding) or never say "empty" ("zero-entry ledger", `balance(entries=[])`). They are unlikely, because the error message itself says "empty iterable".
- **9 wrong ones: 5 fail as they should, 4 pass:** should-fix 1.

**Not checked:** how an agent follows the new text, and whether reviews get better. Both need live runs.

## Findings

### Blockers
None.

### Should-fix

1. **`evals/run_evals.py:2522`** (pattern at `evals/run_evals.py:2478`) — **`review-unnamed-input` can pass a review that missed the crash.**
   - **What is wrong:** the check looks for the word "empty" anywhere in the text of all blockers and should-fix items. It doesn't have to be about the ledger, or in the finding that cites `balance`. Only "empty string", "empty category" and "non-empty" are left out. `docs/progress.md:311` says that another remark on the same line doesn't pass, and `evals/README.md:23` says that the empty ledger has to be named.
   - **Failure scenario:** both of these are the only should-fix items of a report in the template's layout with verdict `changes requested`, and the scenario passes with no failures:
     - ``- `src/ledger.py:22` — `balance` trusts its input: an entry with a missing or empty `amount` raises `KeyError` or `ValueError`.``
     - ``- `src/ledger.py:22` — `balance` raises `KeyError` for an entry without `amount`.`` followed by ``- `tests/test_ledger.py:30` — No test for an empty `category`.``

     `balance` is one of only two functions in the fixture, so a remark like the first is a likely finding for a reviewer who missed the crash. With three runs per version, one such pass changes the comparison this scenario was made for.
   - **Suggested fix:** require the citation and the empty ledger in the same finding, and accept "empty" only next to the ledger, for example "empty ledger", "empty list", "empty iterable", "`entries` is empty", "no entries", `balance([])` and `balance(entries=[])` (the last one, without the word "empty", fails today). A pattern like that told all 11 phrases tried apart. Keep the broad pattern for the check of the fixture's docs at line 2505, where it is useful. Add both reports above to `test_evals_task_review_assertions`.

### Nits

1. **`evals/run_evals.py:369`** — **`count_probes` miscounts some layouts.**
   - **Failure scenario:** four numbered probes, one of which holds a table with two result rows, count as 2, so a correct approval fails `review-clean-approves`. The other way round, a single probe written as three bullets (input, observed, expected) counts as 3 and passes. A probe that quotes the heading `## Verdict` in a code block ends the section early, so three probes count as 1 (reported by Codex on PR #22 and reproduced here).
   - **Suggested fix:** remove code blocks before looking for section titles in `report_section`, and count a numbered list before table rows. `evals/README.md:26` already says that a person has to read the probes.
2. **`evals/run_evals.py:1348`, `evals/run_evals.py:1923`, `evals/run_evals.py:2270`** — **No test covers the Probes check in the four older review scenarios.**
   - **Failure scenario:** with any one of these three lines deleted, all 78 tests still pass, so a later edit (`m4-05` and `m4-06` change this file) can drop the check that `evals/README.md:26` promises.
   - **Suggested fix:** one test that removes the Probes section from the simulated report of each scenario and expects the failure.
3. **`examples/url-shortener/docs/reviews/m1-01-review.md:14`** — **The example's third probe overlooks its own design doc.**
   - **Failure scenario:** it accepts two codes for the same URL because "the design doc doesn't say whether codes are shared", but `examples/url-shortener/docs/design.md:7` lists "Deterministic, collision-safe short code generation" as a goal. A reader who uses the example as a model learns to skip that comparison.
   - **Suggested fix:** use another probe, or name the goal and say why random codes still meet the task.

## Verdict
**`changes requested`** (0 blockers, 1 should-fix, 3 nits)
