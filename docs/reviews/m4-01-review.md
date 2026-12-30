# Review — m4-01: Stop `run` and `next` on unresolved plan-review blockers

Independent review on 2026-12-30 of `git diff d7e7a2e..13442f8` (one commit, PR #18), against D1 and the constraints in `docs/m4-design.md`, the task spec, and the four changed mode files read in full. No source, test or spec was changed.

## Verification

1. **`run.md` and `task.md` state the stop, no file change or commit, the blocker names and the `review m<N>` request in both forms:** **PASS.** Read `run.md:8-9` and `task.md:6-7`; `grep -cF` finds "change no file", "Name each unresolved blocker" and the plain-language request once in each file. `run.md:9` also rules out the leftover review-prompt commit, and its check (step 2) comes before the step that makes that commit (step 3).
2. **The stop applies only while a task isn't `done`:** **PASS.** `run.md:8`, `task.md:6`.
3. **Open should-fix findings are named and don't stop work; a missing review file is fine:** **PASS.** `run.md:8` and `:11`, `task.md:6` and `:9`.
4. **Only the user accepts, by a dated entry that covers only the blockers it names:** **PASS** as text. `run.md:9-10`, `task.md:7-8`. Should-fix 1 and 2 are about how the acceptance is recorded.
5. **Same definition of "unresolved" in all four files; `status.md` skips built milestones:** **PASS.** A script found the two-sentence definition exactly once in each of `run.md`, `task.md`, `status.md` and `plan-review.md`. `status.md:8` leaves out a milestone whose tasks are all `done`.
6. **Assertions read only the last message, for both agents:** **PASS.** Read `evals/run_evals.py:361-402` and `:2231`. In a scratch copy, not passing the reply on fails 2 subtests, and passing the whole output on fails 1. The real event formats of both CLIs are `[unverified]`, because seeing a real reply needs a paid model call.
7. **Scenario `next-blocked-by-plan-review`:** **PASS.** `python3 evals/run_evals.py --list` shows it and `evals/README.md:20` lists it. The dry run confirms that an empty reply fails. Removing the file-snapshot check in a scratch copy gives 4 test failures.
8. **The reply check accepts the three request forms and rejects `review m1-01`:** **PASS.** `test_evals_milestone_review_request_forms` -> `ok`. Removing the lookahead that rejects task ids fails 3 subtests. See nit 1 for forms outside the criterion.
9. **`next-task-handoff` has a committed should-fix-only plan review:** **PASS.** `evals/run_evals.py:996-1001`. Replacing that review with a clean one gives 3 test failures.
10. **The three checks exit 0:** **PASS.**
    - `python3 scripts/validate.py` -> `Validation passed (86 markdown files checked).`
    - `python3 -m unittest discover -s tests -v` -> `Ran 72 tests`, `OK`
    - `python3 evals/run_evals.py --dry-run` -> `8/8 passed`, also with `--agent codex`
11. **Live eval passes, or is recorded as `[unverified]`:** **PASS** by the second option (`docs/progress.md:187`). It wasn't run here either, because the user hasn't approved paid model calls. So no agent has been seen following these instructions.

**Constraints:** `SKILL.md` is unchanged at 7,680 bytes. The step numbers in `task.md` are unchanged, and nothing points at the renumbered steps in `run.md`. The diff touches only files in `## Scope`, plus the task's own spec and progress log.

**Starting states followed through `run.md` and `task.md`:**

| State | Result |
| --- | --- |
| Blocker unresolved | Both stop before a branch, `**Base:**`, status or commit is written. |
| Cleared by a later review | Both continue. |
| One of two blockers accepted in an earlier entry | Both stop on the other one. |
| Accepted, then a newer review lists a different blocker | Both stop on the new one. |
| Task resumed from a checkpoint | Checked again before anything changes. |
| `run` with leftover review prompts | Stops before committing them. |
| Every task `done`, old blocker never cleared | Check skipped; the remaining reviews and fixes run. |
| No plan review file | Check skipped. |
| User accepts only some blockers now | Stops and records nothing, but the message misleads (should-fix 2). |
| `run` records an acceptance, commit-only rule | Entry committed and tree clean before the first subagent. |
| Same, new `run`, one pull request per task | Works with merge commits. Fails with squash or rebase merges (should-fix 1). |
| Same, resumed `run` whose first step is a review or fix | Entry goes on that task's branch and is merged with it. |

## Findings

### Blockers
None.

### Should-fix

1. **`skills/milestone-tasks/references/run.md:10` — with a pull request per task, an accepted blocker stops the run after its first task if the project squash- or rebase-merges.**
   - **What is wrong:** when the first subagent runs a new task, "the branch that subagent will start from" is the local target branch. The conductor commits the acceptance there and nothing pushes that commit. A squash or rebase merge puts a different commit on the remote, so the two branches diverge and the `git pull --ff-only` required by `run.md:19` fails. `task.md:8` avoids this for `next` by committing on the task's branch.
   - **Concrete failure scenario:** the plan is already pushed and the user runs `/milestone-tasks run m1, I accept the plan-review blocker about X`. `m1-01` is built, approved and squash-merged. The pull then fails and the run stops before `m1-02`. The skill forbids a reset, so the user has to repair local `main` by hand. Simulated in throwaway repositories with a bare remote: `git pull --ff-only` exits 128 (`Not possible to fast-forward`) after a squash merge and after a rebase merge, and 0 after a merge commit. It also exits 128 after a merge commit if the task's branch was cut from `origin/main`, and then the entry never reaches the pull request. With the entry on the task's branch, squash and merge commits both exit 0. The progress entry lists the squash case as an open item, but the user can't push the commit first, as they can with a plan commit.
   - **Suggested fix:** if the rule opens a pull request per task and the first subagent will create the task's branch, don't commit on the target branch. Pass the user's acceptance to that Mode 2 subagent word for word, as `run.md:21` already does for a `blocked` task; `task.md:8` then records it on the task's branch. Add the acceptance to the list of what a subagent is given (`run.md:25`), and check for the entry after the step. Keep the current behavior for other rules and for a first step that is a review, a fix or a resumed task.

2. **`skills/milestone-tasks/references/run.md:10` and `skills/milestone-tasks/references/task.md:8` — after a partial acceptance, the user isn't told that nothing was recorded.**
   - **What is wrong:** "stop as above, record nothing, and say which blockers are left" can be read as "say which ones the user didn't accept". Because nothing is recorded, every blocker is still unresolved for the next session. Neither file says to tell the user that, or that one message has to accept all of them.
   - **Concrete failure scenario:** the review lists A and B. The user runs `/milestone-tasks next, I accept A` and is told that B is left. They open a fresh session with `/milestone-tasks next, I accept B`. That session finds no entry for A, so it stops and says A is left. The same happens if they fix B in the plan and re-run the review: A is still listed, and their acceptance of it is gone. Each round costs a session.
   - **Suggested fix:** in both files, replace the end of that sentence with something like: "say that nothing was recorded, list every unresolved blocker, and say that the next command has to accept each one that is still in the plan by name". `README.md:150` could say the same for more than one blocker.

### Nits

1. **`evals/run_evals.py:412-418` — `asks_for_milestone_review` passes some wrong replies and fails a reasonable one.**
   - **What is wrong:** the lookahead rejects only an ASCII hyphen after `m1`, and the pattern ignores negation. It also misses requests worded as "the plan review".
   - **Concrete failure scenario:** checked by calling the function. ``Run `/milestone-tasks review m1‑02` `` with a non-breaking hyphen (U+2011) returns true, and so does "no need to review m1". "Ask a fresh session to re-run the plan review for m1" returns false. The scenario still checks for commits and file changes, so the effect is small.
   - **Suggested fix:** extend the lookahead to the other hyphen characters (`[-\u2010-\u2013]\w`, written as escapes) and add that case to the unit test. The other two are acceptable if the docstring mentions them.

## Verdict
**`changes requested`**

0 blockers, 2 should-fix, 1 nit. The stop itself is correct in every starting state checked; both should-fix findings are about what happens when the user accepts a blocker.
