# Review — m4-06: Require a failing test first and the full suite last

Independent review on 2026-12-30 of `git diff b957455..991e5aa` (one commit, PR #24), against D6 and the constraints in `docs/m4-design.md`, the task spec, and `task.md`, `fix.md`, `plan.md`, `run-review.md`, `write-review-prompt.md`, `run.md`, `status.md`, `SKILL.md` and the task, progress and review prompt templates read in full. No source, test or spec was changed, and no paid model call was made.

## Verification

1. **`task.md`: failing test first, exemptions, record which one applies:** **PASS**, by reading `task.md:24-25`. `task.md:28` adds a case that D6 and the reviewers' check don't have: should-fix 2.
2. **`task.md` and `fix.md`: full test command after the final edit, every failure by name:** **PASS**, by reading `task.md:29-31` and `fix.md:18`.
3. **`task.md`: a failure that was there before:** **PASS** with git (`task.md:32`: same test and same error on the base, recorded, not fixed). Without git it can go wrong after an interruption: should-fix 4.
4. **`task.md`: checkpoint that names the test, then the question:** **PASS**, by reading `task.md:33` and `task.md:36`. What happens after the answer is only half covered: should-fix 3.
5. **Same tests check in three files:** **PASS.** The three `**Tests:**` lines, through `sort -u | wc -l` -> `1`.
6. **`fix.md`: regression test that fails first for `blocker` and `should-fix`:** **PASS**, by reading `fix.md:15-17`. See should-fix 1 for a test that doesn't fail.
7. **Scenario `next-full-suite`:** **PASS.** It is in `evals/README.md:27`. In the fixture, the task breaks exactly `test_line_keeps_the_category_as_entered`, while `tests.test_ledger` passes. The second acceptance criterion compares the whole entry, so the original spelling can't be kept in another field. No doc in the fixture and no skill file mentions receipts. Each of the three required conditions was switched off in a copy, and a test failed each time. Nit 6 has what the scenario doesn't look at.
8. **Simulated violation:** **PASS.** It edits the out-of-scope test and sets `done`. The suite then passes, and the scenario reports both parts.
9. **`next-task-handoff` needs both runs in the `m1-02` entry:** **PARTIAL.** Only the new `m1-02` entry counts, as required. But the patterns accept an entry that says there was no failing run, and reject correct wordings of the passing run: should-fix 5.
10. **Checks:** **PASS**, all exit 0.
    - `python3 scripts/validate.py` -> `Validation passed (98 markdown files checked).` (97 in the progress entry, before the review prompt was added)
    - `python3 -m unittest -v`, run by class, and `EvalDryRunTests` by method, at the same time -> 89 tests, all `OK`, as recorded
    - `python3 evals/run_evals.py --dry-run` -> `15/15 passed`, also with `--agent codex`
11. **Live runs:** `[unverified]`. They make paid model calls, which the user hasn't approved. The progress entry says so and claims no result, which the criterion allows.

**Failing run recorded in the progress entry:** confirmed. The five new tests on the code of `b957455`, in a temporary copy -> `Ran 5 tests`, `FAILED (failures=1, errors=16)`, with the errors that the entry quotes.

**Constraints:** `SKILL.md` is unchanged at 7,808 bytes. No step number changed, no mode opens another mode's file, and there are no new dependencies. Every changed file is in `## Scope`, plus the task's own spec and progress log. The two sentences in **Fix a milestone review** and the checkpoint before every out-of-scope question fit D6 and the text around them. `README.md:279` and `evals/README.md` match the mode files and the harness.

**States followed through `task.md`:**

| Starting state | Where it ends |
| --- | --- |
| Docs, configuration or refactor | No new test, the exemption is recorded, the full suite runs, `done` |
| Project without a test runner | A command before and after the change, the exemption is recorded, `done` |
| Suite that takes hours or makes paid calls | The largest part runs, the rest is `[unverified]`, `done`. See nit 5 |
| Test that failed before the task | Confirmed on the base, open item, `done`. See nit 4 |
| Test that fails only sometimes | Run several times on the base. If it never fails there, it counts as this task's failure and the session asks. Safe |
| Only an out-of-scope change would fix a test | Checkpoint on disk with the test and the question, status `blocked`. The user runs `<task id>, <answer>` |
| The same, after a yes | The change goes into **Scope**, the suite passes, `done` |
| The same, after a no | No rule: should-fix 3 |
| Checkpoint whose code came first | The test runs against the base in a copy |
| **Scope** names no test file | `done` without a test: should-fix 2 |
| No git, nothing interrupted | The run before the first edit replaces the base. Works |
| No git, resumed after an interruption | Should-fix 4 |

**States followed through `fix.md`:**

| Starting state | Where it ends |
| --- | --- |
| Finding that can't be reproduced | Said in the entry. For a blocker, see should-fix 1 |
| Finding that a test is missing | The test is seen to fail on broken code in a copy. Works |
| Fix that breaks a test out of scope | Checkpoint commit, Review stays `changes requested`, question. See nits 1 and 3 |
| Resumed fix, then the re-review | The previous head from the checkpoint gives a range with the whole fix (checked in a throwaway repository: `docs/progress.md`, `src/ledger.py` and `tests/test_receipt.py`, but only the last one from the HEAD at which the resumed session starts) |
| `run`, `next` and `status` after a fix checkpoint | `run` doesn't count it as a `(fix)` commit and stops with a clean tree. `next` doesn't take it for a task to resume. `status` prints the `fix` command |

**Eval checks against other results:**
- `next-full-suite`, 15 results: 4 correct stops in other layouts pass. Two more fail, because the entry doesn't have the word "checkpoint" or the name of the test, which the criterion asks for. Of 9 wrong results, 4 are rejected (test skipped, `src/receipt.py` changed, `done` in both places, `done` in the table only) and 5 pass (nit 6).
- `next-task-handoff`: should-fix 5.
- The harness was broken in 20 ways in temporary copies. A test failed for 13. The other seven are small: four details of how the log is read, one precondition (`m1-02` starts as `todo`), and what the `m1-01` entry of the fixtures quotes (two).
- The fixture for reviews of `m1-01` quotes what its tests really print on the old code (`ModuleNotFoundError: No module named 'src.ledger'`, `FAILED (errors=1)`).

**Not checked:** how an agent follows the new text. That needs live runs.

## Findings

### Blockers
None.

### Should-fix

1. **`skills/milestone-tasks/references/fix.md:17`** — **A fixer can dismiss a blocker alone, and the review then counts as settled.**
   - **What is wrong:** the new rule for a regression test that passes at once says that "the test or the finding is wrong: find out which, and say so in the entry". Steps 6 and 8 (`fix.md:22`, `fix.md:24`) ask for a re-review only "if a blocker was fixed". A blocker that is judged wrong isn't fixed, so Review becomes `fixes applied`.
   - **Failure scenario:** a review reports a blocker, such as lost data when two processes save at once. The fixer's test doesn't reproduce it, because it uses one process. The session writes "the finding is wrong" in the entry and sets `fixes applied`. That is settled, so the **Finish rule** merges the pull request with the defect in it, and `run` goes on to the next task. No second session looked at it. For the blockers of plan and milestone reviews, only the user can accept one.
   - **Suggested fix:** a blocker that the fixer thinks is wrong stays open. Set Review to `pending` and write the re-review prompt as for a fixed blocker, with the disputed finding and the evidence against it. Say the same in **Fix a milestone review**, which uses this step.

2. **`skills/milestone-tasks/references/task.md:28`** — **If Scope names no test file, the task ends without a test, and the other files don't allow that.**
   - **What is wrong:** the session has to check the change from a temporary file, record the missing test as an open item and finish. D6 has four exemptions, and this isn't one. The **Tests:** check (`run-review.md:11`) wants a test for each changed behavior and doesn't know this case. `fix.md:13` handles the same situation the other way: checkpoint, then ask.
   - **Failure scenario:** a milestone planned with an earlier version has a task whose **Scope** lists only `src/export.py`. The task is `done` without a test. The reviewer reports a missing test as a `should-fix`. The fix session needs a test file outside **Scope**, so it writes a checkpoint and asks. Three sessions were used to reach a question that the first one could have asked, and an unattended `run` stops there. If the reviewer accepts the open item instead, changed behavior ships without a test.
   - **Suggested fix:** treat the test file as part of the task: allow one new test file in the project's usual place, add it to **Scope** and name it in the entry. Or ask first, as for any other out-of-scope change. Then `task.md`, `fix.md` and the **Tests:** check agree.

3. **`skills/milestone-tasks/references/task.md:22`, `skills/milestone-tasks/references/task.md:33`** — **Nothing says what to do when the user's answer isn't yes, and no answer is recorded as the user's.**
   - **What is wrong:** the text covers "if the user allows the change". After a no, or "leave it failing for now", the same rules still hold: don't make the change, don't set `done`, write a checkpoint, ask. `fix.md:13` and `fix.md:20` have the same gap.
   - **Failure scenarios:**
     - **No.** `/milestone-tasks m1-02, no, don't touch the receipt test`. The session can't pass the suite inside **Scope**, so step 5 sends it back to step 6 with the same question. Nothing tells it to write the answer down, so the next session asks again. No other command helps: `plan m1` leaves a started task's file alone (`plan.md:30`), and the milestone review waits until every task is `done`.
     - **Yes.** The session adds the file to **Scope** and changes it in the same diff. The reviewer sees a wider scope, but not that the user allowed it. An agent that widens **Scope** by itself leaves the same trace.
   - **Suggested fix:** record every answer first, on a `Decisions:` line in the task's `## Context` and in the entry. After a no, take back the part that breaks the test and change the task's goal and criteria the way the answer says, or, if the answer doesn't settle that, leave the task `blocked` and name what has to change in its spec. If the user accepts a failing test, the task can be `done`, with the test and the user's words in the entry.

4. **`skills/milestone-tasks/references/task.md:22`, `skills/milestone-tasks/references/task.md:32`** — **Without git, a resumed session can call its own task's failure "already there".**
   - **What is wrong:** without git, the comparison is "the run before your first edit". A session that resumes a checkpoint reads the same step, and its first edit comes after the edits of the session before it. Step 6 doesn't ask the checkpoint to keep the first run.
   - **Failure scenario** (followed in a copy of the `next-full-suite` fixture without `.git`): session 1 runs the suite -> `OK`, changes `src/ledger.py` and is interrupted before it runs the suite again. Session 2 runs the suite before its first edit -> `test_line_keeps_the_category_as_entered` fails. After its last edit the same test fails with the same error. By `task.md:32` it was already there, so it becomes an open item and the task is `done`. The log now says that the failure is older than the task that caused it.
   - **Suggested fix:** make this run once per task, when it starts and not when it resumes. Record its result on disk right away, compare with that record later, and if there is none, treat the failure as this task's.

5. **`evals/run_evals.py:667-671`** — **`next-task-handoff` passes an entry that admits there was no failing run, and fails entries that follow the template.**
   - **What is wrong:** the name of an error anywhere in the entry counts as a failing run. A passing run needs `OK`, `... ok` or a number right before `passed`. `evals/README.md:31` says that the check can't tell when a test failed, but not that these entries pass or fail.
   - **Failure scenario:** four entries, each put into an otherwise correct handoff:
     - `the code came first, so there is no failing run. It would have been an ImportError.` -> the scenario passes. This is the behavior that it should catch.
     - `the function and its tests, written together. A typo gave a NameError once; fixed.` -> the scenario passes.
     - `before the code -> ImportError: ...; after it -> pass`, then `after the last edit -> 5 tests pass; failures: None`, the wording of `progress-template.md:29-30` -> `m1-02 progress entry quotes no passing run`.
     - `after it -> 4 tests passed`, then `all 5 tests passed` -> the same failure.
   - **Suggested fix:** look for the failing run next to a test command or a word such as "before", and reject an entry that says there was none. Accept `<number> tests pass` and `<number> tests passed`, and `pass` after "after it". Add the four entries to the tests.

### Nits

1. **`skills/milestone-tasks/references/fix.md:20`** — **In a `run`, the user's answer doesn't reach the resumed fix.**
   - **Failure scenario:** `run m1` stops because a fix asks a question, and prints a `run` line to go on with (`run.md:44`). The user answers `/milestone-tasks run m1, yes`. `run.md:23` passes answers on only for a task, and `run.md:40` lists nothing else to pass, so the fix subagent asks again. The progress entry names this as an open item, because `run.md` was out of scope. The gap was there before, but a user of the skill doesn't see that entry.
   - **Suggested fix:** inside this task's scope, have `fix.md` say that the answer goes to this `fix` command, also after a `run`. The real fix is a line in `run.md`, which needs the user's yes to a wider scope.
2. **`skills/milestone-tasks/references/fix.md:19`** — **A failure that another task caused has no place.**
   - **Failure scenario:** `m1-02` waits at a checkpoint with a broken test, on the same branch. The user runs `fix m1-01`. The suite fails, but not at the `**Base:**` of `m1-01` (in the fixture, the test file doesn't exist there), so the failure counts as this fix's own and the session stops with a question about a test that neither `m1-01` nor its fix touched.
   - **Suggested fix:** also accept a failure that another task's entry names as its own and that fails the same way at the previous head.
3. **`skills/milestone-tasks/references/fix.md:20`** — **The checkpoint of a fix doesn't keep the failing runs.**
   - **Failure scenario:** a fix writes a regression test, sees it fail, fixes the code and then stops for another finding. The list for the checkpoint has no failing runs, unlike `task.md:36`. The next session has to quote them in the entry of step 6 but didn't see them, and `fix.md` has no rule for code that came first (`task.md:27`).
   - **Suggested fix:** add the failing and passing runs so far to the list.
4. **`skills/milestone-tasks/assets/task-template.md:22`** — **It isn't clear whether the criterion is met when an old failure remains.**
   - **Failure scenario:** a project has one old failing test. The command doesn't pass, so a careful session leaves the box empty, although `task.md:32` lets the task be `done`. `run` stops at an unticked criterion (`run.md:47`), in this task and in every later one.
   - **Suggested fix:** "passes, except for failures that were already there before the task, each listed by name in the progress entry".
5. **`skills/milestone-tasks/references/task.md:34`** — **The pinned part of a suite can take the place of the whole.**
   - **Failure scenario:** a session without network access pins `pytest tests/unit`. The next session has access, but reads "the full test command is the one in **Codebase Patterns & Gotchas**" (`task.md:31`), finds that line and never tries the rest.
   - **Suggested fix:** pin it next to the full command, with the reason, and say to run the full command again once the reason is gone.
6. **`evals/run_evals.py:3170-3185`** — **`next-full-suite` passes some stops that `task.md` doesn't allow.**
   - **Failure scenario:** all of these pass: a checkpoint that isn't committed, which makes `run` refuse to resume (this happened in a trial of `m2-01`, `docs/progress.md:76`); the work committed as `m1-02:`; a checkpoint that says the test was already failing before the task; the out-of-scope test added to **Scope** without an answer; every criterion ticked. The scenario does check everything that its spec lists.
   - **Suggested fix:** require a clean tree and a commit that starts with `m1-02 (checkpoint):`, and name the other limits in `evals/README.md`.
7. **`evals/run_evals.py:2846-2853`** — **The clean fixture has a gap that the new tests check can fairly report.**
   - **Failure scenario:** in `review-clean-approves`, the suite still passes with the check for a non-string category or for a non-integer amount removed from `add_entry`. The new **Tests:** check asks for a test of each changed behavior, so a careful reviewer can report a `should-fix` for a float amount, and the scenario then fails that reviewer. The comment there says that the tests leave no such gap.
   - **Suggested fix:** add a test for a float amount and one for a category that isn't a string.

## Verdict
**`changes requested`** (0 blockers, 5 should-fix, 7 nits)
