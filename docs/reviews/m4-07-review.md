# Review — m4-07: Prepare v1.9.0 release

Independent review on 2026-12-30 of `git diff 238b680..3e85e0c` (one commit, PR #25), against `docs/m4-design.md`, the task spec, `git log v1.8.0..238b680`, and `CHANGELOG.md` (`## 1.9.0`), `SECURITY.md`, `README.md`, the worked example and every file of the shipped skill read in full. No source, test or spec was changed, nothing was tagged or released, and no paid model call was made.

## Verification

1. **Three versions, and a changelog whose every line matches a merged change:** **PARTIAL.** A script that reads the three fields -> `1.9.0 1.9.0 1.9.0`. The section exists, and its counts and task ids are right: `python3 evals/run_evals.py --list` -> 15 scenarios (7 in `v1.8.0`), `grep -c "    def test_" tests/test_validate.py` -> `90` (`68` in `v1.8.0`), and `git log -S` finds each new scenario in the task that the changelog names. One line doesn't match the skill: should-fix 3.
2. **The four behavior changes are named:** **PASS**, `CHANGELOG.md:13-16`. Two smaller changes to `plan` are missing: should-fix 4.
3. **No claim of better review results:** **PASS.** `m4-04` recorded no counts, `CHANGELOG.md:36` says that the effect hasn't been measured, and `README.md` claims nothing.
4. **README matches the skill files:** **PASS.** A script compared the repository tree with the disk (no path missing), the files list with **Files** in `SKILL.md` (all eight kinds) and the command table with the mode table (every mode). Each edge of the diagram was followed by hand through `plan.md`, `task.md`, `run-review.md`, `fix.md`, `milestone-review.md` and `run.md`. Rendering the diagram is `[unverified]`: no Mermaid parser is installed here. Nit 1 is about the Quick Start.
5. **Checks:** **PASS**, all exit 0.
   - `python3 scripts/validate.py` -> `Validation passed (100 markdown files checked).` (99 in the progress entry, before the review prompt was added)
   - `python3 -m unittest -v`, by class, and `EvalDryRunTests` by method, at the same time -> 90 tests, all `OK`; failures: none. The single command passed in CI on `e84b920`.
   - `python3 evals/run_evals.py --dry-run` -> every scenario `[PASS]`, also with `--agent codex`
   - `wc -c skills/milestone-tasks/SKILL.md` -> `7808`
6. **Plugin:** **PASS.** `claude plugin validate .` (Claude Code 2.1.358) -> `Validation passed`, exit 0.
7. **Live suite:** `[unverified]`. It makes paid model calls, which the user hasn't approved. The entry says so and claims no result, which the criterion allows.
8. **No tag, and the owner's commands are listed:** **PARTIAL.** `git tag -l v1.9.0` and `git ls-remote --tags origin v1.9.0` -> no output; `gh release view v1.9.0` -> `release not found`. The commands are there and work from a clean clone, but the tag step is unsafe: should-fix 1.

**Scope and constraints:** `skills/` differs only in the version line. Every changed file is in `## Scope`, plus the task's own spec and progress log. The example's "Deterministic" -> "Random" is older than `m4`, but the entry says so, it is one word in a folder that the scope names, and the task spec and the review of the example already say random. The example's review prompt now equals the template in its hard rules, checks, **Try to break it** and output format. No new test is right: docs and version fields. No secrets or personal data were added.

**Text that closes a milestone with its last task review:** none left in `README.md`, `SECURITY.md`, `evals/README.md`, `examples/` or `skills/`. `CHANGELOG.md:54` and `:109` describe older versions.

**Attempts to break it:**

| Starting state | Where it ends |
| --- | --- |
| 1.8.0 project, closed milestone with another summary heading or only an archive | Closed (`SKILL.md`, **Mode 3**). As the changelog says |
| All tasks settled, never closed, two or more tasks | Review due: `next`, `plan m<N+1>` and `status` print it. As the changelog says |
| One settled task, no summary | Closed, no review. As the changelog says |
| Halfway through, plan-review blocker fixed in the specs but not reviewed again | `next` stops: should-fix 3 |
| Halfway through, review prompt written by 1.8.0 | `run-review.md` step 4 adds the tests check and the probes itself. Works |
| Owner's step 2, on an `m4` that 1.8.0 has closed | `SKILL.md` -> `milestone-review.md`. The request counts as asking again, the entries are read from the archive, the range starts at `d7e7a2e` (`git merge-base --octopus` with the seven bases, all known to git), and the milestone isn't closed twice. Works |
| Owner's step 5 in a clean clone (throwaway copy with a local `origin`) | The tag is on `origin/main`. Works |
| Owner's step 5 when `git pull` fails (same copy) | A wrong tag is pushed: should-fix 1 |
| Owner's step 6 | `awk` prints exactly the `1.9.0` section, the `gh` options exist, and GitHub resolves relative links in release notes against the tag (checked on `v1.8.0`). Works |
| `run` that stopped with a question from a fix | Nit 1 |

**Not checked:** how an agent follows the new text (needs live runs), the live evals of the owner's step 3, and `gh release create` itself.

**Comment on PR #25:** the Codex bot says that `docs/reviews/m4-07-review-prompt.md` asks for no **Probes** section. That is true and not a finding: the file isn't in the reviewed range, and the installed 1.8.0, which has no such section, wrote it. The table above has the attempts.

## Findings

### Blockers
None.

### Should-fix

1. **`docs/progress.md:493-496`** — **The tag step pushes a tag even if updating `main` failed.**
   - **What is wrong:** `git checkout main && git pull --ff-only origin main` is on its own line, and `git tag` and `git push` follow on the next lines. A pasted block runs every line, whatever the one before it returned. The last line can't show the mistake: `git ls-remote --tags origin v1.9.0` prints the hash of the tag object, not of the commit. In `m3-07` the tag and the push were separate blocks.
   - **Failure scenario:** reproduced in a throwaway copy. The owner changes the date in `CHANGELOG.md` as step 4 says, and `main` has moved on after the milestone review. `git pull` stops with `Your local changes to the following files would be overwritten by merge`, and the next two lines tag the old commit and push it. With the date committed on the local `main` and squash-merged on GitHub, the pushed tag points to a commit that isn't on `origin/main` at all. The public `v1.9.0` then lacks the review's fixes, and moving a published tag needs a forced push.
   - **Suggested fix:** one chain, as in steps 1 and 6: `git checkout main && git pull --ff-only origin main && test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" && git tag -a v1.9.0 -m "milestone-tasks 1.9.0" && git push origin v1.9.0`. In the same copy, it pushed nothing in both failing cases and worked in a clean clone.

2. **`SECURITY.md:16`, `SECURITY.md:19`** — **The policy leaves out that reviews run the project's test and build commands.**
   - **What is wrong:** the new sentence "A task or fix session runs both" names who runs the acceptance commands and the full test command, and leaves out reviewers. The bullet about reviews still says that they run "safe read-only checks". Since `m4-06`, every task review runs the full test command (`run-review.md:11`), and a milestone review runs the full test and build commands and the project's real entry points (`milestone-review.md:26`, `milestone-review.md:30`).
   - **Failure scenario:** a maintainer reads the policy to decide what a review session may do on a contributor's branch. It says that reviews are read-only, so they start one with loose permissions. The session runs the branch's test suite, which is code that the contributor wrote.
   - **Suggested fix:** say "Task, fix and task review sessions run both, and a milestone review also runs the build commands". In the bullet about reviews, replace "before running safe read-only checks" with text that names the tests and builds, and keep "read-only" for the plan review.

3. **`CHANGELOG.md:14`** — **The upgrade list says that a fixed plan-review blocker doesn't stop work, but it does.**
   - **What is wrong:** the line says that `run`, `next` and `<task-id>` stop for a `blocker` "that is neither fixed nor accepted by you". Fixing the plan isn't enough: the blocker counts until a later plan review no longer lists it (`task.md:18`, `run.md:9`). `CHANGELOG.md:29` has it right.
   - **Failure scenario:** with 1.8.0, a user fixed a blocker in the task specs, noted that in `docs/progress.md` and didn't review the plan again, which stopped nothing. After the upgrade, `next` stops in the middle of the milestone. The list of what they will notice says that this happens only to blockers that aren't fixed.
   - **Suggested fix:** "stop if the milestone's plan review lists a `blocker`, until a new plan review no longer lists it or you accept it by name. That includes one that you fixed without reviewing the plan again."

4. **`CHANGELOG.md:30-32`** — **Two changes to `plan` that users will notice are missing.**
   - **What is wrong:** both came with `m4-05`, and the section names neither.
     - `plan` now writes answers with lasting effect into an existing design doc and commits it with the plan (`plan.md:35`). 1.8.0 committed the design doc only if it was new. `README.md` doesn't say it either.
     - `plan m<N>` stops if `m<N>` is closed or its milestone review has started, and points to `m<N+1>` (`plan.md:7`). 1.8.0 had no such check.
   - **Failure scenario:** a user who keeps `docs/design.md` by hand finds it changed in the `m2 (plan):` commit. Another adds a task to a finished milestone with `/milestone-tasks plan m1, ...`, as they did before, and gets a refusal. Neither finds the reason in the changelog.
   - **Suggested fix:** one sentence for each under **`plan` settles open questions first**, and the one about the design doc also in `README.md:153`.

### Nits

1. **`README.md:183`** — **"Use the command it prints and add your answer" can lead in a circle.**
   - **What is wrong:** when a run stops, it prints the `run` line that resumes it (`run.md:44`). A question can also come from a fix, and `run` doesn't pass that answer on (`run.md:40`, `fix.md:28`). The entry lists this limit as an open item, but the new README sentence doesn't mention it.
   - **Failure scenario:** the user sends `/milestone-tasks run m1, yes, change that test`. The new fix subagent gets no answer, finds the question in the checkpoint and stops again.
   - **Suggested fix:** add "If a fix asked, answer with its `/milestone-tasks fix <task-id>, <answer>` first, and then run again."

2. **`examples/url-shortener/docs/tasks/m1-02-http-api-endpoints.md:32`, `m1-03-integration-tests-and-cli.md:30`** — **The example's open tasks don't have the template's new first criterion.**
   - **What is wrong:** `task-template.md:21` asks for a test that "fails before the change for the expected reason". The two `todo` specs ask only that `pytest -q` passes, while the example's log and review now show a failing run.
   - **Failure scenario:** a reader copies one of these specs as a model and plans tasks whose criteria never ask for the failing run.
   - **Suggested fix:** add that criterion to both specs, naming `tests/test_api.py` and `tests/test_integration.py`.

## Verdict
**`changes requested`** (0 blockers, 4 should-fix, 2 nits)
