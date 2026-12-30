# Milestone review — m4

Independent review on 2026-12-30 of the finished milestone, `git diff d7e7a2e..fca2b42`. `m4` was already closed; the owner asked for this review anyway.

- **Range:** the start is `git merge-base --octopus` of the seven `**Base:**` lines (`d7e7a2e 6a038e5 bb84ad3 1130684 0a7eadf b957455 238b680`). The end is `main` after pull request #25. No `**Base:**` is missing.
- **Commits:** 36. All are `m4-01` to `m4-07` commits or merges of their pull requests (#18 to #25). None belongs to another milestone.
- **Read in full:** `docs/m4-design.md`, the seven task specs, `docs/progress.md`, `docs/archive/m4-progress.md`, the seven task reviews, `SKILL.md`, every file in `references/`, all templates, `README.md`, `SECURITY.md`, `evals/README.md` and the `1.9.0` section of `CHANGELOG.md`. `evals/run_evals.py` was read in part: the milestone, handoff and full-suite scenarios and the live runner.

No source, test, spec or design doc was changed, and no paid model call was made.

## Verification

1. **Goals.** Each goal was followed through the mode files that take part in it.

   | Goal | Result |
   | --- | --- |
   | `m4-01`: `run`, `next` and `<task id>` stop on an open plan-review blocker | **Holds.** Same check in `run.md:8-13` and `task.md:17-20`, before anything is written. |
   | `m4-02`: closeout has its own file | **Holds.** Every closing step opens it: `run-review.md` step 5, `fix.md` steps 3 and 6 and **Fix a milestone review**, `milestone-review.md` steps 1 and 6. |
   | `m4-03`: the finished milestone gets its own review before it closes | **Holds** for routing, state, fix limit and closing. It doesn't know what `m4-05` and `m4-06` record: should-fix 1 and 4. |
   | `m4-04`: reviewers show how they tried to break the work | **Holds** in all five files that define a report. |
   | `m4-05`: `plan` settles open questions and marks its assumptions | **Holds** while planning. The marks are lost when the milestone closes (should-fix 4), and the plan can land on the wrong branch (should-fix 5). |
   | `m4-06`: failing test first, full suite last, questions survive the session | **Holds** for tasks and their fixes. A milestone fix doesn't keep its question, and `run` drops the answer to a fix: should-fix 3. |
   | `m4-07`: ready to release as `v1.9.0` | **Holds** for versions, changelog and docs. The findings below should be fixed before the tag. |

2. **Real entry point.** This session followed the repository's `SKILL.md` for `review m4`: **Mode 3** led to `milestone-review.md`, and its steps gave the branch, the range, the archive and this report without a gap. That is one run of one mode. For every other mode, whether an agent follows the text is `[unverified]`, because the live evals make paid model calls that the owner hasn't approved.
3. **Seams, compared by script:**
   - The **Unfinished milestone review** block in `task.md`, `plan.md` and `status.md` -> one `md5sum`. The definition of "unresolved" in `run.md`, `task.md`, `status.md` and `plan-review.md` -> one `md5sum`.
   - Every "step N" pointer in `skills/` leads to the step it means.
   - `grep -c 'Decisions:'` and `grep -ci 'assum'` per mode file: `milestone-review.md` and `closeout.md` have neither label. `git log` shows that `m4-05` and `m4-06` changed neither file. That led to should-fix 1 and 4.
4. **Leftovers:** no unused function or constant in `evals/run_evals.py` or `tests/test_validate.py`. The example's review prompt has every line of the template that isn't a placeholder. All `#` anchors in the 48 Markdown files that `m4` changed exist, except `README.md#effort-shadow-mode` at `CHANGELOG.md:92`, which is from 2026-12-26 and describes an older version.
5. **Deferred items:**

   | Item | Now |
   | --- | --- |
   | Both nits of `m4-02` | Done in `m4-03`: `run.md:56`, `task.md:10`, `status.md:17`, `closeout.md:8` |
   | `run` doesn't pass an answer on to a task's fix (`m4-06` nit 1, `m4-07` nit 1) | Finding: should-fix 3 |
   | A milestone fix asks without a checkpoint (`m4-06`) | Finding: should-fix 3 |
   | Plan commits on the local target branch break `git pull --ff-only` after a squash merge (open item of `m4-01`) | Finding: should-fix 5 |
   | `fix <task id>` records a pasted approval without a **Probes** section (`m4-04`) | Carried forward. The saved prompt asks an outside reviewer for the section. |
   | Whether stricter reviews find more | Carried forward. Not measured, and nothing claims it. |
   | No scenario for `fix m<N>`, its limit, an accepted blocker, a due review in `next` and `plan`, or a `run` that reaches the milestone review | Carried forward |
   | Reviews can take longer than the default 300 s of the evals (`m4-03`, `m4-04`) | Carried forward. The owner's step 3 uses `--timeout 900`. |
   | D1 to D6 not confirmed by the owner | Carried forward |
   | `claude plugin validate` and `skills-ref` in CI, `scripts/status.py`, installs in real clients | Carried forward from `m3` |

6. **Whole project:** all exit 0; failures: none.
   - `python3 -m unittest discover -s tests -v`, as one command -> `Ran 90 tests in 28.444s`, `OK`
   - `python3 scripts/validate.py` -> `Validation passed (102 markdown files checked).`
   - `python3 evals/run_evals.py --dry-run` -> `15/15 passed`, also with `--agent codex`
   - `claude plugin validate .` -> `Validation passed`
   - `wc -c skills/milestone-tasks/SKILL.md` -> `7808`; the three version fields -> `1.9.0`; `git tag -l v1.9.0` -> no output; CI on `fca2b42` -> success
   - There is no build command.

## Probes

1. **The user accepts a failing test during a task, then the milestone is reviewed.** In the `next-full-suite` fixture, `m1-02` was set to `done` and `approved` with the user's words "leave the receipt test failing" on a `Decisions:` line. The full suite at the end of the range -> `FAILED (failures=1)`, `test_line_keeps_the_category_as_entered`. At the start of the range, the test file doesn't exist. So neither `milestone-review.md` nor `fix.md` lets the failure pass: should-fix 1.
2. **An unattended plan, then a closed milestone.** In the `plan-records-assumptions` fixture, the plan's `Assumption:` (CSV, not JSON) is in `docs/progress.md`. After the closeout rules were applied, that file has no `Assumption:` line, and the design doc still calls the format undecided: should-fix 4.
3. **Pull request per task with squash merges, following only the printed commands.** In a throwaway repository with a bare remote: `plan m1` commits on local `main`, `m1-01` is squash-merged, and `git pull --ff-only` before `m1-02` -> `fatal: Not possible to fast-forward`, exit 128. With the plan pushed first -> exit 0. Should-fix 5.
4. **`plan m2, m1 can wait` while the review of `m1` waits for a fix.** Same setup. The checkout is still on `m1-review`, so the plan is committed there. A task branch cut from the updated `main` has no `m2-01` spec: should-fix 5.
5. **`review m1` after the last task was merged on the host, with local `main` not pulled.** The status table on disk still says `todo`, so `SKILL.md` leads to the plan review. After `git pull --ff-only` it leads to the milestone review: should-fix 5.
6. **`run m1, don't push anything today`, in a project whose rule pushes.** Followed through `run.md`: the closed list of what a subagent gets has no place for the limit: should-fix 2.
7. **`fix m1` finds that a should-fix needs a change outside the tasks' scope.** Followed through `fix.md:50` and `run.md`: the question is asked with half the work uncommitted, and the next `run m1` refuses to start: should-fix 3.
8. **A milestone blocker that the fixer disputes.** `fix.md:50-51` sets `pending` and logs the evidence. The re-review tries the failure scenario again and either drops the blocker or lists it, and then the fix limit asks the user. Holds.
9. **A closed milestone that is reviewed again, as here.** With findings, `next`, `plan m5` and `status` all print `fix m4`, although `m4` is closed, and nothing closes it twice. Holds, except for nit 1.

Not checked: how an agent follows any mode other than this one (needs the live evals), installs in real clients, `gh release create`, a project without git, and an actual `run` that reaches the milestone review.

## Findings

### Blockers
None.

### Should-fix

1. **`skills/milestone-tasks/references/milestone-review.md:30`, `milestone-review.md:40` — The milestone review doesn't honor what the user decided during the tasks.**
   - **What is wrong:** since `m4-06`, the user can accept a failing test or a `blocker` while a task is built or fixed (`task.md:27`, `fix.md:17-18`). It is recorded on a `Decisions:` line, and task reviewers don't count such a test as a finding (`run-review.md:11`). The milestone review, written in `m4-03`, requires that the full test command passes, and leaves out only blockers named in a `milestone review blockers accepted` entry. A failure that a task recorded as older than itself (`task.md:39`) isn't covered either.
   - **Failure scenario:** the user says "leave the receipt test failing, I will update it". `m1-02` is `done` and approved. The milestone review runs the suite, sees the failure (probe 1) and asks for changes. `fix.md:50` doesn't count the failure as older, because the test passed or didn't exist at the start of the range. In a `run`, the first milestone fix "may fix a blocker without asking" (`fix.md:49`), so it can undo what the user decided. Otherwise the run stops to ask the same question again.
   - **Suggested fix:** in `milestone-review.md`, leave out of the findings what a `Decisions:` line in a task file says the user accepted, and failures that a task's entry shows were there at its base. List them in the report, as with accepted blockers. Say the same in step 5 of **Fix a milestone review**.

2. **`skills/milestone-tasks/references/run.md:40` — `run` doesn't pass the user's limits on to its subagents.**
   - **What is wrong:** "Give it only" is a closed list, and limits such as "don't push" aren't in it. The same milestone review gets them word for word when it is handed over by hand (`milestone-review.md:14`), and so do task and plan reviews. `SECURITY.md:19` says that review subagents carry them. The gap in `run` is older than `m4`, but `m4-03` rewrote this list and added the limits only to its other hand-over.
   - **Failure scenario:** the Finish rule is `merge to main and push when the task's review is settled`. The user sends `/milestone-tasks run m1, don't push anything today`. The review subagent sees only the rule, merges and pushes. If `main` deploys, that is live.
   - **Suggested fix:** add "any limits the user set for this run, word for word, which win over the **Finish rule**" to the list, and say in the check after each step that a push or merge the user ruled out isn't expected.

3. **`skills/milestone-tasks/references/run.md:40`, `skills/milestone-tasks/references/fix.md:50` — A question from a fix gets lost, in a `run` and in every milestone fix.**
   - **What is wrong:** D6 says that a question alone leaves nothing on disk for the next session. `m4-06` solved that for tasks and their fixes, but two parts were out of its scope and were carried forward to `m5`:
     - `run.md` passes an answer on to a task, and to a milestone fix only if it is about a blocker. An answer to a task's fix isn't passed on, although `run.md:44` prints the `run` line as the way to resume. `fix.md:28` and `README.md:183` only warn about it.
     - A milestone fix that needs a change outside the tasks' scope has to "stop and ask", with no checkpoint, no commit and no place to record the answer.
   - **Failure scenario:** `run m1` reaches the milestone fix. Two findings are fixed, and the third needs a file outside the scope. The subagent stops with the changes uncommitted. The user answers `/milestone-tasks run m1, yes, change that file`. The run refuses to start, because `git status --short` isn't empty (`run.md:14`). Once the user has cleaned up by hand, the answer still isn't passed on, because it is about a should-fix.
   - **Suggested fix:** in `run.md`, pass every answer the user gives to the next Mode 4 subagent word for word, for a task and for `m<N>`. In step 5 of **Fix a milestone review**, write and commit a checkpoint entry before asking, as step 5 of a task's fix does, and record the answer in the entry. The checkpoint must not count as a milestone fix for the fix limit.

4. **`skills/milestone-tasks/references/closeout.md:14-15` — Unconfirmed assumptions disappear when the milestone closes.**
   - **What is wrong:** `plan` marks a choice that nobody confirmed as an `Assumption:` (`m4-05`). Only the plan's last message and the optional plan review list them. The milestone review, the final report of `run` and the closing summary don't mention them, and closeout moves the plan entry to the archive, which `plan` doesn't read. The `m4-05` review found the same problem for the **Finish rule** and had it fixed. The other assumptions still have it.
   - **Failure scenario:** a script runs `plan m1, no one can answer questions` and then `run m1`. The export is built as CSV, `m1` is approved and closed, and the summary doesn't say that nobody chose CSV (probe 2). `plan m2` finds CSV in the code and takes it as a fact, while the design doc still says "undecided".
   - **Suggested fix:** have the closing summary list every assumption that is still unconfirmed, with the definition in `plan-review.md:16`, and have the milestone review and the final report of `run` name them. They aren't findings.

5. **`skills/milestone-tasks/references/plan.md:43`, `skills/milestone-tasks/references/plan-review.md:34` — With a pull request per task, planning doesn't say which branch it belongs on.**
   - **What is wrong:** `plan` and the plan review commit on whatever branch is checked out, and never say that the target branch has to be up to date or that the plan has to be pushed. The other modes rely on both: `task.md:21` and `milestone-review.md:6` start from the updated target branch. The pinned gotcha at `docs/progress.md:55` says that instructions must not commit on the local target branch under this rule. The missing push is older than `m4`. The way to plan past an unfinished review (`plan.md:5`) is new, and so is routing `review m<N>` by the state of the tasks.
   - **Failure scenarios**, all reproduced (probes 3 to 5):
     - The user runs only the printed commands in a project with squash merges. After `m1-01` is merged, `git pull --ff-only` exits 128, so `run` stops, and `next` can't update the target branch. The user has to repair `main` by hand.
     - `plan m2, m1 can wait` commits the plan to `m1-review`. `m2-01` can't start from `main`, so the plan can't be used until `m1` is merged, which is what the user wanted to avoid.
     - On a `main` that wasn't pulled, `review m1` reviews the plan of a finished milestone and commits that review to the stale branch.
   - **Suggested fix:** in both files, if the **Finish rule** opens pull requests, first switch to the target branch and update it, as `milestone-review.md` step 1 does. A plan review then checks again whether the milestone still has open tasks. After the commit, say that it has to be on the remote before the first task starts, and print the push command (or push, if the user allows it).

### Nits

1. **`skills/milestone-tasks/references/closeout.md:10` — A review of an already closed milestone leaves its entries in the active log.**
   - **Failure scenario:** this review. Its entry, and that of its fix, stay in `docs/progress.md` for good, because a closed milestone isn't closed out again. The summary of `m4` keeps saying that nobody has checked yet that the seven tasks work together. A blocker accepted at this point wouldn't be listed there as unresolved.
   - **Suggested fix:** when the review of a closed milestone settles, move its entries to the existing archive and correct the summary in place. The heading stays.

## Verdict
**`changes requested`** (0 blockers, 5 should-fix, 1 nit)

Each task does what it promised, and the shared definitions agree word for word. The gaps are between tasks: `m4-05` and `m4-06` introduced records of what the user decided, or didn't, and the milestone review, the closeout and `run` don't read them yet. I recommend fixing this before `v1.9.0` is tagged.
