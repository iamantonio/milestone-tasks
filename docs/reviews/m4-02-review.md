# Review — m4-02: Move milestone closeout into its own reference file

Independent review on 2026-12-30 of `git diff 6a038e5..d017945` (one commit, PR #19), against D2 and the constraints in `docs/m4-design.md`, the task spec, and `SKILL.md`, `closeout.md`, `run-review.md`, `fix.md` and `run.md` read in full. The other mode files were checked for uses of the old section. No source, test or spec was changed.

## Verification

1. **`closeout.md` contains every rule from the old section:** **PASS.** Each line of the old section was searched for in `closeout.md` with `grep -cF`. The three bullets (summary contents; archive with updated links and active entries kept; pruning to 20 or fewer) match word for word. The condition is the same sentence, followed by a new "Otherwise change nothing here" (`closeout.md:5`). "Then tell the user" is now "When that mode ends, tell the user" (`closeout.md:11`), which fits, because the caller still has to commit.
2. **The old name is gone:** **PASS.** `grep -rn "Starting a new milestone" skills README.md` -> no output, exit 1.
3. **Every closing place opens `closeout.md` at that step, and the archive stays in the same commit:** **PASS.** The pointer is at `run-review.md:12` (step 5), `fix.md:6` (step 3) and `fix.md:13` (step 6), each with "before you commit". The word-level diff of both files shows only that sentence changed. The commit instructions that include the archive (`run-review.md:14`, `fix.md:7`, `fix.md:14`) are identical to `6a038e5`.
4. **`SKILL.md` is 7,300 bytes or less:** **PASS.** `wc -c skills/milestone-tasks/SKILL.md` -> `7239` (7,680 at the base).
5. **The three checks exit 0:** **PASS.**
   - `python3 scripts/validate.py` -> `Validation passed (89 markdown files checked).`
   - `python3 -m unittest discover -s tests -v` -> `Ran 72 tests`, `OK`
   - `python3 evals/run_evals.py --dry-run` -> all 8 scenarios `PASS`, exit 0

**Constraints:** the step numbers in `fix.md` and `run-review.md` are unchanged. `closeout.md` has no links, so none can leave the skill folder. In a scratch copy, removing its links from `SKILL.md` makes `validate.py` fail with "not linked from SKILL.md", and deleting the file fails with five broken links. The diff touches only files in `## Scope`, plus the task's own spec and progress log.

**Cases followed through the text:**

| Case | Result |
| --- | --- |
| Last review approved | `run-review.md` step 5 closes the milestone before its commit; that commit includes the archive; step 6 still applies the Finish rule and prints `plan m<N+1>`. |
| Approved, other tasks unfinished | The pointer's condition is false. If the file is opened anyway, `closeout.md:5` says to change nothing. |
| `changes requested` on the last task | That branch of step 5 has no pointer. The milestone stays open. |
| Last fix, should-fix only | `fix.md` step 6 closes; the `(fix)` commit includes the archive; step 8 still runs. See nit 2 for the rest of step 6. |
| Last fix includes a blocker | Review is `pending`, so nothing closes. The re-review or a later fix closes it. |
| Clean external approval recorded by `fix` | Step 3 closes before its `(review)` commit, then applies the Finish rule. |
| Reviews settle out of order | The one that settles last closes the milestone. |
| Review handed to a fresh subagent, or started by `run` | It reads `SKILL.md` and `run-review.md`, so it reaches the same step. |

**[unverified]:** that an agent follows the new pointers. No eval scenario closes a milestone, and live evals make paid model calls, which the user hasn't approved.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits

1. **`skills/milestone-tasks/references/run.md:41` — `run`, `next` and `status` no longer see two rules they had from `SKILL.md`.**
   - **What is wrong:** `run.md:41` tells the conductor to put the milestone summary in its report if it is missing. What a summary contains was defined only in the old section, and is now in a file `run` never opens. The task's Context says `run.md` "only checks the result", which overlooks this. The rule to send the user to `plan m<N+1>` once a milestone is closed was also in every session; now only `run-review.md`, `fix.md` and `closeout.md` have it, and `task.md` and `status.md` don't say what to print when no task is left. A pinned gotcha says that rules a mode relies on must be in `SKILL.md`, its own file or a file it opens.
   - **Concrete failure scenario:** the last review subagent forgets to close the milestone. The conductor writes the missing summary into its report without knowing that it should cover what works now, open issues carried forward and unresolved findings. Or the user runs `next` on a finished milestone, and nothing on hand says to print `plan m<N+1>`.
   - **Why only a nit:** the first case needs an earlier failure, and `run.md:41` already asks for findings, verdicts and deferred items per task. In the second, the mode table still shows `plan <milestone>`, and the closing session already printed the command. The old rule to close a finished milestone didn't work outside the three steps either: `m2` in this repository was never closed, although every later session had that rule loaded.
   - **Suggested fix:** in `m4-03`, which already changes these files, have `run.md:41` name the summary's contents, and have `task.md` and `status.md` print `plan m<N+1>` when the last milestone is closed.

2. **`skills/milestone-tasks/references/closeout.md:3` — "They have their own next step … go back to it" can skip the end of `fix.md` step 6.**
   - **What is wrong:** `fix.md:13` opens `closeout.md` in the middle of step 6. The rule about ticking acceptance criteria only with evidence comes after the pointer, in the same step. "Next step" points to step 7, the commit.
   - **Concrete failure scenario:** the last fix of a milestone is for a criterion that was ticked but not met. The session closes the milestone, goes on to step 7 and commits without updating the ticks in the task file.
   - **Suggested fix:** say "go back to where you left off in that step and finish it".

## Verdict
**`approve`**

0 blockers, 0 should-fix, 2 nits. The rules moved without a change, and all three closing steps still reach them before their commit.
