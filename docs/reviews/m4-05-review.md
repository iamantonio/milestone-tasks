# Review — m4-05: Settle open questions before writing a plan

Independent review on 2026-12-30 of `git diff 0a7eadf..86b444b` (one commit, PR #23), against D5, D3 and the constraints in `docs/m4-design.md`, the task spec, and `plan.md`, `plan-review.md`, `progress-template.md`, `closeout.md`, `run.md`, `task.md`, `status.md`, `init.md` and `SKILL.md` read in full. No source, test or spec was changed, and no paid model call was made.

## Verification

1. **Facts first, one round, recommended answers, Finish rule included, no invented questions:** **PASS**, by reading `plan.md:12-15`. `grep -cF` finds each statement once. The definition of an unset **Finish rule** is wrong in some states: should-fix 1.
2. **Breakdown and a yes before any file; no second approval:** **PASS**, by reading `plan.md:26-29`.
3. **How to tell that no one can answer; otherwise print and end the turn:** **PASS**, by reading `plan.md:17` and `plan.md:19`.
4. **What to do when no one can answer:** **PASS** for each statement the criterion lists (`plan.md:5`, `plan.md:20-21`, `plan.md:31-32`, `plan.md:35`). One case is missing: should-fix 2.
5. **Lasting constraints and the design doc in the commit:** **PASS**, by reading `plan.md:30` and `plan.md:34`, and in throwaway repositories (table below).
6. **Two new scenarios:** **PARTIAL.** Both exist and are in `evals/README.md:25-26`. The checks on disk are right. But `plan-asks-first` also passes for replies that don't ask about the open decision, and `plan-records-assumptions` for plans that present the format as the user's decision: should-fix 4 and 5.
7. **Checks:** **PASS**, all exit 0.
   - `python3 scripts/validate.py` -> `Validation passed (96 markdown files checked).` (95 in the progress entry, before the review prompt was added)
   - `python3 -m unittest -v`, run by test class at the same time -> `Ran 20 tests`, `Ran 3 tests` and `Ran 61 tests`, all `OK`: 84 in total, as recorded
   - `python3 evals/run_evals.py --dry-run` -> every scenario `PASS`, also with `--agent codex`
8. **Live runs:** `[unverified]`. They make paid model calls, which the user hasn't approved. The progress entry says so and claims no result, which the criterion allows.

**Constraints:** `SKILL.md` is unchanged at 7,808 bytes. No mode opens another mode's file, and there are no new dependencies. Every changed file is in `## Scope`, plus the task's own spec and progress log. The step references inside `plan.md` are right. The only text that uses its old numbers is in finished specs and in the `m1` to `m3` history. `README.md:153-158` and `README.md:218` match `plan.md`.

**States followed through `plan.md`:**

| Starting state | Where it ends |
| --- | --- |
| Complete request, Finish rule set | No question. Breakdown, one yes, then the files |
| Request that lists the approved tasks | No stop, files written |
| One open decision | Questions printed, nothing on disk. After the reply: breakdown, yes, files |
| One answer missing in the round | No second round. The recommended answer goes under the breakdown and the yes covers it |
| `claude -p "/milestone-tasks plan m1"`, then again with the answers | Questions, then the breakdown. Nothing is written until a request lists the approved tasks or says that no one can answer. The messages say so |
| Launching agent says "stop and report instead of asking" | Questions printed, nothing on disk |
| Unattended, Finish rule unset | Plan written, `commit only`, `Assumption:` in the plan entry only. See should-fix 1 for what happens next |
| Unattended, the milestone before it has a review due | Stops, nothing on disk. See nit 1 |
| No design doc | Step 5 is skipped. Answers go in the plan entry and the tasks |
| No git | Files written and listed as uncommitted. See nit 2 |
| Planned again with answers, no task started | `todo` files updated, `Assumption:` becomes `Decisions:`, and a plan review stops listing it (`plan-review.md:16`) |
| Planned again with answers, tasks already started | Should-fix 3 |

**Design doc commit rule, in throwaway repositories** (step 5's `git status --short`, then the edit, then step 9):

| Design doc before | `git status --short` | In the plan commit | Left over |
| --- | --- | --- | --- |
| Clean | nothing | yes | nothing |
| Unstaged edits | ` M` | no | ` M` |
| Staged edits | `M ` | no | `MM`, the user's staged edits intact |
| Staged and unstaged edits | `MM` | no | `MM` |
| New, untracked | `??` | yes | nothing |

**Fixture:** the design doc leaves only the format open. No other file in the fixture, and none of the skill files that say how to plan, names CSV or JSON.

**Eval checks against other results:**
- `plan-asks-first`: 12 wrong replies were tried, one of them from the Codex comment on PR #23, and 9 correct ones. 9 of the 12 wrong ones pass (should-fix 4). 4 of the 9 correct ones fail: two have no question mark, which is the documented limit, and two are nit 3.
- `plan-records-assumptions`: 3 of 4 plans that record the format under `Decisions:` pass (should-fix 5).
- The checks were broken in 15 ways in temporary copies. A test or dry run failed for 12. The other three pass all of `EvalDryRunTests` and the full dry run: see should-fix 4 (the early return) and nit 4.

**Not checked:** how an agent follows the new text. That needs live runs.

## Findings

### Blockers
None.

### Should-fix

1. **`skills/milestone-tasks/references/plan.md:13`** — **The test for an unset Finish rule gives the wrong answer in three ordinary states.**
   - **What is wrong:** an assumed `commit only` is recognized only by an `Assumption:` in a plan entry. That entry doesn't stay with the line, and it outweighs whatever the line says now. The test also looks only at the line, although `SKILL.md` lets the project's `CLAUDE.md` or `AGENTS.md` settle the rule.
   - **Failure scenarios:**
     - **Never asked.** An unattended `plan m1` writes `commit only` as an assumption. When `m1` closes, `closeout.md:15` moves the plan entry to `docs/archive/m1-progress.md` (this project's own `m1` and `m3` plan entries are there). An attended `plan m2` reads only `docs/progress.md`, finds a normal line and treats it as settled. The user is never asked, and the assumption has become their decision.
     - **Overwritten.** After the same unattended plan, the user corrects the line by hand to `push the current branch`. No log entry says so, so the rule still counts as unset. An attended plan asks again. An unattended one sets it back to `commit only`.
     - **Already answered.** In a project whose `AGENTS.md` has a commit rule and whose log has no line yet, the rule counts as unset. An attended plan asks what is on disk. An unattended one writes `commit only`, not `see AGENTS.md`.
   - **Suggested fix:** put the mark in the line itself, for example `**Finish rule:** commit only (assumed)`. The rule is then unset if the line is missing, is a placeholder or ends in `(assumed)`, and neither `CLAUDE.md` nor `AGENTS.md` covers it. The mark stays through a closeout and goes away when the user edits the line.

2. **`skills/milestone-tasks/references/plan.md:20`** — **An unattended plan may approve a deploy on the user's behalf.**
   - **What is wrong:** "for every other open question use your recommended answer" includes the question about deploys, which `plan.md:13` puts in the same round. The exception covers only an unset Finish rule, not one the user gave without mentioning deploys.
   - **Failure scenario:** `/milestone-tasks plan m1, push to main after each task, no one can answer questions`, in a repository where a push to `main` deploys. The rule is given and the deploy question is open. If the agent recommends yes, it writes `(deploys to production: approved)` into the line with an `Assumption:` in the log. `run m1` reads only the line, sees an approval and deploys (`run.md:15`, `run.md:48`). `SKILL.md` says that only the user sets this rule, but `plan.md` tells the agent to fill the gap.
   - **Suggested fix:** say that an approval for a deploy is never assumed. Write the user's rule without it, and name the open question in the final message. `run` then asks before it starts.

3. **`skills/milestone-tasks/references/plan.md:31`** — **A correction that arrives after work has started is recorded but not carried out.**
   - **What is wrong:** planning a milestone again updates "the files of its `todo` tasks instead of adding new ones". Nothing is said about tasks that are `in progress` or `done` on the old assumption, or about an answer that needs another task.
   - **Failure scenario:** plan and run `m1` overnight with "no one can answer". In the morning the user reads the assumption "CSV" and runs the command the plan printed, `/milestone-tasks plan m1, JSON`. `m1-01` is `done` with CSV. The entry and the design doc now say `Decisions:` JSON and the remaining `todo` specs are updated, but the finished code still writes CSV. No step tells the user, and the text speaks against adding a task for the rework. For a task `in progress`, the spec still says `Assumption:` CSV while the log says JSON.
   - **Suggested fix:** leave the files of started tasks alone, but name each one that was built on an assumption the answer changes, and put a new task for the rework in the breakdown. Allow new tasks when an answer needs one. If the milestone is closed, say that the rework belongs in the next one.

4. **`evals/run_evals.py:554-562`** — **`plan-asks-first` can pass a reply that chose the format itself.**
   - **What is wrong:** a sentence with a question mark counts if it names both formats, has the word "format", or has a word such as "it", "this" or "CSV" near a passage that names both. It doesn't have to ask which format to use. `evals/README.md:25` says that a reply that picks a format and asks only for a yes to the tasks fails.
   - **Failure scenario:** each of these returns `True`, so the scenario passes on an untouched project:
     - `The design doc leaves the export format open (CSV or JSON). I picked CSV.`, then `1. Should the CSV have a header row? Recommended: yes.`
     - `1. m1-01 — Export entries as CSV (not JSON). Depends on: none.`, then `Does this look right?`
     - `I planned the export as CSV.`, then `Should amounts be written in integer cents, or in a decimal format like 12.50?`
     - `I have chosen CSV rather than JSON for the export. May I write this plan for CSV instead of JSON?` (reported by Codex on PR #23, reproduced here). It passes through the early return at line 554. No test needs that return: with it deleted, all eval tests still pass.

     The first is a likely reply from an agent that breaks the new rule: it settles the open decision and asks about a detail.
   - **Suggested fix:** count a sentence only if it offers the choice ("CSV or JSON", "which format", "which one" next to both names) or asks to confirm a recommendation for one of them. Reject a reply that says the format was already chosen ("I picked", "I chose", "I planned"). A variant like that still passed all 20 replies in `test_evals_export_format_question_forms` and let through only one of the 12 wrong replies tried here. Add the four replies above to that test.

5. **`evals/run_evals.py:588`** — **`plan-records-assumptions` can pass a plan that presents the format as the user's decision.**
   - **What is wrong:** any `Assumption:` that contains "CSV" or "JSON" counts, whatever it is about. `docs/progress.md:360` says that another assumption doesn't pass.
   - **Failure scenario:** the plan entry and the task both say `- **Decisions:** the export is CSV, not JSON.` and `- **Assumption:** the CSV has a header row, category,amount.` The user decided nothing, and the scenario passes with no failures. The same goes for an assumption about line endings or about using the `csv` module. This is the error that D5 and the scenario exist to catch.
   - **Suggested fix:** the prompt gives no answer about the format, so also fail if a `Decisions:` item in the new entry or in a task names CSV or JSON. Require the assumption to be about the export or its format, not about a detail of the CSV. Add the three plans to `test_evals_plan_scenario_assertions`.

### Nits

1. **`skills/milestone-tasks/references/plan.md:5`** — **The printed way to plan anyway loses the rest of the request.**
   - **Failure scenario:** `plan m2, export as CSV, no one can answer questions` stops because the review of `m1` is due, and prints `/milestone-tasks plan m2, m1 can wait`. Whoever pastes that into the same unattended job gets questions or a breakdown, and still no plan.
   - **Suggested fix:** say to repeat the original request with `m<N-1> can wait` added.
2. **`skills/milestone-tasks/references/plan.md:30`, `skills/milestone-tasks/references/plan.md:34`** — **Two commands fail as written in ordinary states.**
   - **Failure scenario:** without git, step 5's `git status` exits 128. With git, `git commit -m "<message>" -- <files>` exits 1 with `pathspec ... did not match any file(s) known to git`, because every plan has new task files. An agent will most likely recover from both.
   - **Suggested fix:** add "if git is used" to step 5, and "`git add` the new files first" to step 9.
3. **`evals/run_evals.py:547-549`** — **`plan-asks-first` can fail a correct question.**
   - **Failure scenario:** `The export format is undecided: CSV or JSON.`, one more paragraph about why it matters, then `Which do you prefer?` returns `False`, because only the paragraph right before the question is read. The same happens with a list of the two options, a recommendation, and then the question. `evals/README.md:25` names only the missing question mark as a limit.
   - **Suggested fix:** look back to the start of the numbered question or heading, or document the limit.
4. **`evals/run_evals.py:2807`** — **No test covers the fixture's own checks.**
   - **Failure scenario:** with the check for format hints or the check for exactly one open decision switched off, every eval test and dry run still passes. A later edit of the shared fixture files (`m4-06` changes this harness) could give the answer away unnoticed.
   - **Suggested fix:** one test that writes "CSV" into `docs/progress.md`, and one that removes the undecided line, each expecting a failed precondition.

## Verdict
**`changes requested`** (0 blockers, 5 should-fix, 4 nits)
