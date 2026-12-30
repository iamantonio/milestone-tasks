# Review — m4-03: Review the finished milestone as a whole

Independent review on 2026-12-30 of `git diff bb84ad3..2321622` (one commit, PR #20), against D1 to D3 and the constraints in `docs/m4-design.md`, the task spec, and `SKILL.md` and all mode files except `init.md` read in full. No source, test or spec was changed.

## Verification

1. **`milestone-review.md` has the safety rules:** **PASS**, by reading: fresh-context check (line 13), read-only rule (line 18), untrusted `docs/`, diff and code, and safe commands (line 16).
2. **Diff range from disk:** **PASS.** Lines 20 to 24 cover start, missing or unknown `**Base:**`, quoted end, foreign commits and no git. Run in a throwaway repository with two squash-merged tasks and a foreign commit between them: `git merge-base --octopus` of both bases -> the base of `m1-01`; the parent of the oldest `m1-` commit -> the same commit; `git log --oneline` lists the foreign commit; the `--grep='^m1 (milestone fix):'` command -> the fix commit.
3. **Required checks:** **PASS**, by reading: goals, seams, leftovers, deferred items and the whole project (lines 26 to 30).
4. **Routing of `review m<N>`:** **PASS**, by reading `SKILL.md` **Mode 3** and `milestone-review.md` steps 1, 3 and 6. An already closed milestone is reviewed only when asked again, from the archive, and isn't closed twice.
5. **Heading and definition of closed:** **PASS.** `closeout.md:14` requires the exact heading. The definition with the older forms is in `SKILL.md` **Mode 3**, which `task.md`, `fix.md`, `status.md`, `run.md`, `plan.md` and `milestone-review.md` point to. `closeout.md:10` changes nothing on a closed milestone.
6. **`next` and `plan` name what is due:** **PASS**, by reading `task.md:6-15` and `plan.md:5-10`. The repeated block has the same `md5sum` in `task.md`, `plan.md` and `status.md`.
7. **`fix m<N>`, one re-review per blocker fix, logged range:** **PASS**, by reading `fix.md:35-42` and `milestone-review.md:32`.
8. **Fix limit:** **PASS**, by reading `fix.md:34`, `milestone-review.md:44`, `task.md:13`, `plan.md:8`, `status.md:14`, `run.md:31` and `run.md:52`. None prints a bare `fix m<N>` in that state.
9. **Accepting a blocker:** **PASS**, by reading `fix.md:29-33` and `closeout.md:14`.
10. **`run`:** **PASS**, by reading `run.md:27-36` and `run.md:55`. The loop ends: a should-fix-only fix settles, and a second blocker stops the run.
11. **One-task milestone:** **PASS.** `run-review.md:12` and `fix.md:8,15` still close it.
12. **Eval scenarios:** **PASS** for what the criterion lists. Both are in `evals/README.md`, and `test_evals_milestone_review_assertions` -> `ok`. One extra assertion doesn't do what it was added for: should-fix 2.
13. **Checks:** **PASS**, all exit 0.
    - `wc -c skills/milestone-tasks/SKILL.md` -> `7808`
    - `python3 scripts/validate.py` -> `Validation passed (92 markdown files checked).`
    - `python3 -m unittest discover -s tests -v` -> `Ran 73 tests`, `OK`
    - `python3 evals/run_evals.py --dry-run` -> `10/10 passed`, also with `--agent codex`
14. **Live evals:** `[unverified]`. They make paid model calls, which the user hasn't approved. The progress entry records this, which the criterion allows.

**Constraints:** existing step numbers in `task.md`, `fix.md` and `run-review.md` are unchanged. Every reference file is linked from `SKILL.md`. No new dependencies. All changed files are in `## Scope`, plus the task's own spec and progress log. `README.md` and `SECURITY.md` match the mode files.

**State table**, for `m1` with two or more tasks unless noted:

| State | `status` / `next` / `plan m2` | `review m1` | `fix m1` | `run m1` |
| --- | --- | --- | --- | --- |
| No task or some tasks done | next task; `plan` goes on | plan review | no row: names what is open | next task |
| All done, one `pending` or `changes requested` | that task's `review` or `fix`; `plan` goes on | names that task and its command | no row: names it | that review or fix |
| All settled, with or without an old plan-review blocker | `review m1` | full review | no row: `review m1` | milestone review |
| Row `changes requested`, no fix yet | `fix m1` | prints `fix m1` | fixes everything | fix |
| Same, after a fix, blocker left | both answers | both answers | asks | stops with both `run` lines |
| Same, after a fix, only should-fix left | `fix m1` | prints `fix m1` | fixes, closes | fix |
| Row `pending`, after a first or later fix | `review m1` | re-review of the latest fix | prints `review m1` | re-review |
| Left-over blocker accepted, nothing else open | `plan m2` | closed | set `fixes applied` and closed in that command | final report |
| Left-over blocker accepted, another finding open | `fix m1`, or both answers for a blocker | same | fixes the rest | fix |
| Row settled, not closed | `review m1` | closeout only | prints `review m1` | closeout only |
| Row settled and closed, or closed before this feature | `plan m2` | says it's closed | nothing to fix | final report |
| **Row settled and closed on `m1-review`, pull request not merged** | **on the target branch `review m1`** | **says it's closed: should-fix 1** | **`plan m2`: should-fix 1** | retries the merge |
| `m2` planned while `m1` is open | `next` starts `m2`'s ready task; `status` names both | as above | as above | as above |
| One task, settled | `plan m2` | says it's closed | no row: says it's closed | final report |

Bare `review` takes the sole `pending` row, including `m1`. No path closes a milestone twice.

## Findings

### Blockers
None.

### Should-fix

1. **`skills/milestone-tasks/references/milestone-review.md:10` (also `fix.md:27`) — an approved milestone review whose pull request isn't merged has no next step by hand.**
   - **What is wrong:** under a pull request rule, the row, the summary and the archive are only on `m<N>-review` until the merge. Step 1 switches to that unmerged branch, sees a settled row and a closed milestone, says so and stops. It never names the open pull request or retries the **Finish rule**. `fix m<N>` says there is nothing to fix and prints `plan m<N+1>`. Only `run.md:33` handles this state.
   - **Concrete failure scenario:** the review of `m1` approves, but the merge fails or its checks are still running, so the session stops. Later, on the target branch, `status`, `next` and `plan m2` all print `review m1`; `review m1` answers that `m1` is closed; `fix m1` prints `plan m2`. That is a loop, against "No dead ends" in D3. Step 1 also leaves the working tree on `m1-review`. There, `plan m2` goes ahead and commits the plan to the unmerged branch, and the first `m2` task then branches from a target branch without its spec. Reproduced in a throwaway repository: `main` -> no `m1` row, not closed, review due; `m1-review` -> `approved`, closed; the `m2-01` spec is missing on a branch created from `main`.
   - **Suggested fix:** in step 1, when the row is settled, the milestone is closed and the branch isn't merged, don't review: go to step 7, which applies the **Finish rule** again, and if the merge still isn't possible, name the pull request as what is left. Do the same for `approved` or `fixes applied` in step 2 of **Fix a milestone review**.

2. **`evals/run_evals.py:2202` — `milestone-review-seam` passes a review that misses the planted defect.**
   - **What is wrong:** the check that the report names the mismatch only looks for the substrings `cents` and `amount`. The goal of `m1-02` in the fixture is "returning the total amount in cents for each category", so a report that restates that goal contains both words. The progress entry says this check is there "so that finding something else doesn't pass it".
   - **Concrete failure scenario:** a reviewer says that goal holds, never passes a real entry through, and lists a should-fix at `src/report.py:6` about missing input validation, with the verdict `changes requested`. Running the scenario's assertions on exactly such a report returned `[]`, so the eval passes. This is the only scenario for finding defects between tasks, and `m4-04` changes the same reviewers.
   - **Suggested fix:** require both words as quoted keys, for example a match for ``[`"']cents[`"']`` and the same for `amount`. Tried on the two reports: the wrong one is rejected, and one that quotes `entry.get("cents", 0)` and `amount` passes. Add the wrong report as a test case.

### Nits

1. **`skills/milestone-tasks/references/milestone-review.md:6` and `run.md:29` — which review branch is current.** `fix.md:23` and step 4 know `m<N>-review-2`, but step 1 and `run.md` look only for `m<N>-review`. "Isn't merged" is also left open: after a squash merge, `git branch --no-merged` still lists the branch.
   - **Failure scenario:** `m1` was closed through `m1-review`, and the user asks for a new review, which finds a blocker on `m1-review-2`. From the target branch, `run m1` doesn't see that branch and reports the milestone as finished. After a squash merge, a session that asks git instead of the pull request starts the new review on the old branch.
   - **Suggested fix:** name the newest `m<N>-review*` branch in both places, and say to judge "merged" by the pull request.
2. **`skills/milestone-tasks/references/fix.md:27` (also `fix.md:42`, `milestone-review.md:42`, `closeout.md:18`) — next step when `m<N+1>` is already planned.** `fix.md:27` prints `plan m<N+1>` even then. The other three print "the kickoff line for its next task", which doesn't exist if all its tasks are done.
   - **Failure scenario:** the user planned and built `m2` while the review of `m1` waited. When `m1` settles, the session has no task to print, although `review m2` is due.
   - **Suggested fix:** use the ordered list of `run-review.md:15` in these places: a milestone review that is due, the next ready task, an open task review, `plan`.
3. **`evals/run_evals.py:2277` — `milestone-review-clean` accepts entries that were copied, not moved.** It checks that the archive names both tasks, not that their entries left `docs/progress.md`.
   - **Failure scenario:** a session copies the log to the archive and leaves it in place. The assertions returned `[]` for that. No other scenario covers a closeout.
   - **Suggested fix:** also fail if `docs/progress.md` still has a `### <date> — m1-0` entry.

## Verdict
**`changes requested`**

0 blockers, 2 should-fix, 3 nits. The routing, the fix limit, acceptance and closeout agree across the mode files in the other states. What is left is one unmerged state without a way forward by hand, and an eval check that can pass a wrong review.
