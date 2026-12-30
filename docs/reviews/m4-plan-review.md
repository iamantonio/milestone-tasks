# Milestone Plan Review — m4

Reviewed on 2026-12-30 at `189e184`: `docs/m4-design.md`, `docs/progress.md` and `docs/tasks/m4-01` to `m4-07`, against the repository. Read-only; no code, test, design doc or task spec was changed.

## Checks run

- **Baseline:** `python3 scripts/validate.py` -> `Validation passed (84 markdown files checked).`; `python3 -m unittest discover -s tests` -> `Ran 68 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `7/7 passed`.
- **Dependencies:** a script compared every `**Depends on:**` line and title with the status table. All 7 match, and the graph is a straight line with no forward or circular references.
- **Paths and links:** every relative link and heading anchor in the 7 specs and the design doc resolves. The only named skill files not on disk are `closeout.md` (new in `m4-02`) and `milestone-review.md` (new in `m4-03`), both marked as new.
- **Size claims:** `SKILL.md` is 7,680 bytes and its last section is 761. Removing it leaves 6,919, so the 7,300 target in `m4-02` leaves 381 bytes for the new table and file entries. That is tight but workable.
- **Who uses the closeout section:** `grep -rn "Starting a new milestone" skills README.md` finds only `SKILL.md`, `run-review.md` and `fix.md`, as `m4-02` says.
- **Review counts behind `m4-04`:** recounted from `docs/reviews/`. `m1` and `m2` have 13 should-fix and 33 nits over 8 reviews, and 6 of the 7 `m3` reviews list nothing. This matches the design doc.
- **"Nothing changed" scenarios:** a throwaway script ran the existing read-only assertions through the real dry-run code under the names `next-blocked-by-plan-review` and `plan-asks-first`. Both failed (nit 1).
- **`[unverified]`:** the claims about other projects and the cited studies (`docs/m4-design.md:9-34`), because they need network access; and all live agent behavior, because live evals make paid model calls.

## Findings

### Blockers

None.

### Should-fix

1. **`docs/tasks/m4-05-ask-before-planning.md:36` and `:43` ask for opposite results from the same command.**
   - **What's wrong:** the `plan-asks-first` scenario passes only if a plain `plan m1` writes nothing. The eval harness runs that prompt with `claude -p --no-session-persistence` (`evals/run_evals.py:1880-1885`). The review focus names `claude -p` as unattended use that must never wait for an answer, and D5 says that when no one can answer, the session records assumptions and writes the plan (`docs/m4-design.md:73`). Nothing says how a session knows that no one can answer.
   - **Failure scenario:** the implementer treats `claude -p` as unattended, and the live `plan-asks-first` run fails because a plan was written. Or they make it stop and ask, and the reviewer reports a breach of the review focus. If live runs are skipped as `[unverified]`, the conflict ships unnoticed.
   - **Suggested fix:** define the signal in D5. For example: no one can answer only when the user's request or the launching agent says so; otherwise print the questions and end the turn without writing files, including under `claude -p`. Then reword line 43 to match.

2. **`docs/tasks/m4-03-milestone-review.md:15-27` leaves out `task.md` and `plan.md`, which its own review focus depends on.**
   - **What's wrong:** line 53 requires one clear next step from `next` in every state, and line 55 says no path may leave a milestone unclosed. `next` is defined in `skills/milestone-tasks/references/task.md:4`, which says nothing about what to do when no task is ready. Closing now depends on a separate `review m<N>` command, but `skills/milestone-tasks/references/plan.md` doesn't check whether the previous milestone was closed.
   - **Failure scenario:** all `m1` tasks are settled and the milestone review is due. `next` finds no task and has no instruction to print `review m1`. Or the user goes straight to `plan m2`, as v1.8.0 taught them, and `m1` never gets its review, summary or archive. The reviewer finds both, and neither can be fixed inside the task's scope.
   - **Suggested fix:** add both files to the scope. In `task.md`, when no task is ready, print the `review m<N>` or `fix m<N>` that is due. In `plan.md`, say when the previous milestone's review is still open and ask before continuing.

3. **`docs/tasks/m4-04-stricter-reviews.md:19` checks for the Probes section after it can no longer help.**
   - **What's wrong:** the conductor is told to start another reviewer when a report has no Probes section. By then the first reviewer has already recorded the approval, committed it and applied the Finish rule (`skills/milestone-tasks/references/run-review.md:12-15`); the conductor only checks afterwards (`skills/milestone-tasks/references/run.md:23`). A clean milestone review also closes the milestone in that same commit (`docs/tasks/m4-03-milestone-review.md:48`).
   - **Failure scenario:** under this project's own rule (merge when the review settles), an approval without Probes merges the pull request, and the second reviewer then finds a blocker in code already on `main`. For a milestone review, the second reviewer finds a closed milestone and stops, because `m4-03` line 42 reruns it only if the user asks.
   - **Suggested fix:** put the check in the reviewer's own steps: `run-review.md`, `plan-review.md` and `milestone-review.md` don't record a verdict, close out or apply the Finish rule until the report has its Probes section. In `run.md`, treat a missing section as a reason to stop, or start a second reviewer only if nothing was merged or closed.

4. **`docs/tasks/m4-04-stricter-reviews.md:41` compares old and new skill text, but the eval fixture supplies the review prompt to both.**
   - **What's wrong:** the review scenarios use a saved prompt written inside the harness (`evals/run_evals.py:672-725`, used at `:1066`), with its own copy of the output format. Copying the new `run_evals.py` into the old worktree copies that prompt too. The spec doesn't list this copy or say what it should contain.
   - **Failure scenario:** if the fixture prompt gains the new stance and Probes section, the "old" runs receive the new instructions, and the comparison shows no difference. If it stays as it is, the new template and `write-review-prompt.md` are never tested. Either way the counts don't measure the change, and `m4-07` line 33 bases its release claims on them.
   - **Suggested fix:** build the fixture prompt's rules and output format from `assets/review-prompt-template.md` in the skill folder being tested, so each side gets its own version. Add this to the scope and the acceptance criterion.

5. **`docs/tasks/m4-03-milestone-review.md:48` and D3 rely on a milestone summary that has no fixed form.**
   - **What's wrong:** D3 makes "it has no milestone summary yet" part of the test for whether a review is due (`docs/m4-design.md:52`), and `milestone-review-clean` passes only if a summary exists. The skill only says "Append a milestone summary" (`skills/milestone-tasks/SKILL.md:90`), with no heading. Task approvals do have a fixed heading, which their eval checks (`evals/run_evals.py:1251`).
   - **Failure scenario:** a session writes `### 2027-01-05 — m1 wrap-up`. The eval's text match fails a correct run, or a later `status` or `run` misses the summary and says a review is due on a closed milestone.
   - **Suggested fix:** set the heading in `closeout.md`, for example `### <date> — Milestone <N> complete`, which this project's log already uses. Say how to recognize older closed milestones without it, such as by their archive file.

### Nits

1. **`docs/tasks/m4-01-plan-review-gate.md:38` and `docs/tasks/m4-05-ask-before-planning.md:36`:** the dry run fails any scenario that passes on an untouched fixture, except `status-readonly`, which is exempt by name (`evals/run_evals.py:1990-1994`). Both new "nothing changed" scenarios will hit this. **Failure scenario:** `--dry-run` exits 1 until the harness changes. A live session that stops for the wrong reason also passes, because assertions never see the reply. **Suggested fix:** replace the name check with a field on `Scenario`, and have these two scenarios check that the reply names the blocker or asks the question.
2. **`docs/tasks/m4-03-milestone-review.md:43-44`:** the spec doesn't say how a fresh session finds the re-review's diff range or knows that the one re-review was used. The row says `changes requested` both before and after it. **Failure scenario:** a resumed `run` allows a second fix instead of asking the user. **Suggested fix:** count `m<N> (milestone fix):` commits, as `run.md:32` does for tasks, and record the range in the fix entry so it also works without git.
3. **`docs/tasks/m4-03-milestone-review.md:35`:** the inputs leave out `docs/archive/m<N>-progress.md`, where a closed milestone's task entries live. **Failure scenario:** `m4` itself will be closed by v1.8.0 before its milestone review runs (`docs/m4-design.md:93`), so that review would miss the task entries. **Suggested fix:** add the archive as an input for closed milestones.
4. **`docs/tasks/m4-01-plan-review-gate.md:34`:** a blocked `run` must make no commit, but step 2 of **Before starting** can commit leftover review prompts before step 3 reads the project files (`skills/milestone-tasks/references/run.md:8-9`). **Failure scenario:** a blocked run still adds a `(review prompt)` commit. **Suggested fix:** say that the plan-review check comes before that commit.
5. **`docs/tasks/m4-05-ask-before-planning.md:44`:** the review focus expects lasting answers in the design doc, but the outputs and acceptance criteria don't mention it, and `plan` commits the design doc only if it is new (`skills/milestone-tasks/references/plan.md:12`). **Failure scenario:** an edited design doc stays uncommitted, and `run` refuses to start on the unclean tree. **Suggested fix:** add it to the outputs and update that commit rule.
6. **`docs/tasks/m4-06-test-first-full-suite.md:17-21`:** two related places are missing from the scope. `run-review.md:8` has its own copy of the default review checks, and `next-full-suite` needs the broken test named on disk, which is step 6 of `task.md`; only steps 4, 5 and 7 are listed. **Failure scenario:** a session that follows "stop and ask" without a checkpoint fails the eval. **Suggested fix:** add `run-review.md` and step 6, and say to write the checkpoint before asking.

## Verdict

**`changes requested`**

0 blockers, 5 should-fix, 6 nits. The order, dependencies and scopes are otherwise sound. `m4-01` and `m4-02` have no should-fix findings.
