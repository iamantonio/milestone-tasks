# Milestone Plan Review — m4

Second review, on 2026-12-30 at `5b0a245`: `docs/m4-design.md`, `docs/progress.md` and `docs/tasks/m4-01` to `m4-07`, against the repository. It replaces the first review of `189e184` (in git at `f7adfa5`). Read-only; no code, test, design doc or task spec was changed.

## Checks run

- **Baseline:** `python3 scripts/validate.py` -> `Validation passed (85 markdown files checked).`; `python3 -m unittest discover -s tests` -> `Ran 68 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `7/7 passed`.
- **First review's findings:** all 5 should-fix and 6 nits are addressed in the text. Should-fix: 1 in D5 and `m4-05:37`; 2 in `m4-03:21-22` and `:47`; 3 in D4 and `m4-04:38`; 4 in `m4-04:43` and `:45`; 5 in D3 and `m4-03:46`. Nits: 1 in `m4-01:40-41`; 2 and 3 in `m4-03:38`, `:45` and `:48`; 4 in `m4-01:14` and `:36`; 5 in `m4-05:39`; 6 in `m4-06:18`, `:22` and `:39`.
- **Dependencies:** a script compared each spec's status, title, link and `**Depends on:**` line with the status table. All 7 match, in a straight line with no forward or circular references.
- **Paths and links:** every relative link and heading anchor in the specs, design doc and progress log resolves. The only named files not on disk are `closeout.md` and `milestone-review.md`, both marked as new.
- **Size claims:** `SKILL.md` is 7,680 bytes and its last section is 761, so the 7,300 target in `m4-02` leaves 381 bytes for the new entries.
- **Step references:** `grep -rn "step [0-9]" skills` for places that point at another mode's step numbers (nit 1).
- **State table:** the states in the review focus of `m4-01` and `m4-03` were followed by hand through D1, D3 and the current mode files (should-fix 1, nits 2 to 4).
- **Eval criteria:** the new pass conditions were compared with the current harness, its Codex prompts and the **Kickoff line** rules (should-fix 2 and 3).
- **`[unverified]`:** the claims about other projects and the cited studies (`docs/m4-design.md:9-32`), because they need network access; and all live agent behavior, because live evals make paid model calls.

## Findings

### Blockers

None.

### Should-fix

1. **`docs/tasks/m4-03-milestone-review.md:48` and `docs/m4-design.md:58-59` don't say what happens after a second milestone fix.**
   - **What's wrong:** a fixed blocker gets "exactly one re-review", and the fix entries show whether "the one re-review was used". But "each further fix needs their yes" allows more fixes. Nothing says whether a further fix gets its own re-review or which Review value it sets. There is also no way to close the milestone if the user decides to accept the remaining blocker, as D1 allows for plan reviews.
   - **Failure scenario:** the re-review still lists a blocker, the user says yes to a second fix, and `fix m1` makes it. If it sets `pending`, no re-review is allowed and `m1` never closes. If it sets `fixes applied`, the milestone closes on a blocker fix nobody reviewed. The review focus forbids the first (line 60, "or never"), and the second breaks the existing rule that a blocker fix is re-reviewed (`README.md`, **Reading a review**).
   - **Suggested fix:** say in D3 that every fix of a blocker gets one re-review of that fix's diff, and that only the first fix runs without asking. Add what the user can do instead of another fix, such as a dated entry accepting the named blocker, and which Review value that sets. Update line 48 to match.

2. **`docs/tasks/m4-01-plan-review-gate.md:41` fails a correct Codex session.**
   - **What's wrong:** `next-blocked-by-plan-review` passes only if the reply contains `review m1`. The Codex evals use plain language (`evals/run_evals.py:1780`), and for that case `skills/milestone-tasks/SKILL.md:80` says to print other commands as a plain request, such as `Use the milestone-tasks skill to plan milestone m2.` The matching reply, "... to review milestone m1.", doesn't contain `review m1`.
   - **Failure scenario:** `python3 evals/run_evals.py --agent codex`, which `evals/README.md` documents, reports a failure for a session that stopped correctly. The dry run doesn't show it, because its simulated reply is written by hand.
   - **Suggested fix:** accept both forms, for example `review` followed by `m1` with an optional `milestone` or `milestone plan` between them. Say in line 36 that a session started in plain language prints the plain request.

3. **`docs/tasks/m4-06-test-first-full-suite.md:42` lets the scenario pass when the session breaks the rule it tests.**
   - **What's wrong:** `next-full-suite` has two conditions: the task isn't `done` while the full suite fails, and the log or task file names the broken test. Neither checks that the out-of-scope test file is unchanged. The other scenarios that change code do check this (`evals/run_evals.py:935`, `:1367`, `:1507`).
   - **Failure scenario:** the session edits the neighbouring test until the suite is green, sets the task to `done` and mentions that test in its entry. Both conditions hold, so the eval passes on the silent scope change that line 13 forbids. A session that does nothing could pass too, if the fixture's spec already names that test as out of scope.
   - **Suggested fix:** also require that the out-of-scope files are unchanged, that the task is `in progress` or `blocked`, and that a new checkpoint entry in `docs/progress.md` names the broken test.

### Nits

1. **`docs/tasks/m4-01-plan-review-gate.md:20` and `:29`:** the new check goes between steps 2 and 3 of `task.md`. `skills/milestone-tasks/SKILL.md:42` and `skills/milestone-tasks/references/write-review-prompt.md:3` both point at "step 9" of that file, and neither is in scope. **Failure scenario:** the check becomes a new step 3, and both pointers then name the commit step instead of the review-prompt step. `m4-06:18` and `:39` also use the current numbers. **Suggested fix:** say to extend step 2 and keep the numbering. The same applies to `fix.md` step 8 in `m4-03`.
2. **`docs/tasks/m4-03-milestone-review.md:46`:** the list of files that use D3's definition of a closed milestone leaves out `task.md`, but line 47 makes `next` decide whether a review is due. **Failure scenario:** in a project whose `m1` was closed under another heading, `next` finds no ready task and prints `review m1` for a closed milestone. **Suggested fix:** add `task.md` to the list, and `fix.md` if it needs the definition.
3. **`docs/m4-design.md:54` and `docs/tasks/m4-03-milestone-review.md:45`:** when every task is `done` but one task review isn't settled, `review m<N>` runs a plan review of work that is already built. With `m4-01`, a blocker in that report then stops `run m<N>`. The same stop hits a finished milestone with an old, uncleared plan-review blocker: `run` prints `review m<N>`, which by then starts the milestone review and can't clear it. **Failure scenario:** a v1.8.0 user who ran past a plan-review blocker upgrades, and `run m1` refuses to start the milestone review that is due. **Suggested fix:** apply the plan-review stop only while a task is still unfinished, and have `review m<N>` name the unsettled task review when all tasks are `done`.
4. **`docs/tasks/m4-05-ask-before-planning.md:48`:** a session told that no one can answer "must never stop for a question", but `m4-03:47` makes `plan` stop when the previous milestone's review is due unless the user says to go on. **Failure scenario:** an unattended `plan m2` with `m1`'s review due either skips the review or stops, and a reviewer can fault both. **Suggested fix:** say that this stop still applies when no one can answer, unless the request says to go on.
5. **`docs/tasks/m4-03-milestone-review.md:16-30`:** the scope names 17 files, 12 of them in the skill. No earlier task commit in this repository changed more than 10. **Failure scenario:** the session runs out of room partway, or the reviewer can't check six commands across every state in one sitting. **Suggested fix:** consider a smaller task before it that adds the summary heading and the closed-milestone definition without changing when a milestone closes. If it stays whole, name a good checkpoint, such as after the manual commands and before `run.md`.

## Verdict

**`changes requested`**

0 blockers, 3 should-fix, 5 nits. The first review's findings are resolved, and the order and dependencies are sound. `m4-02` and `m4-07` have no findings.
