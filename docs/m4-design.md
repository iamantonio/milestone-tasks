# Milestone 4 design: lessons from comparable projects

Date: 2026-12-30. Why `m4` exists, and the decisions its tasks share. Task specs link here instead of repeating it.

## What the comparison found

The skill at v1.8.0 was compared with seven similar projects by reading their source at the commits below. "Read" means its main workflow files were read; "checked" means only specific features were looked up.

| Project | Commit | Depth | Fresh context per task | Separate reviewer per task | Final whole-feature check | Settles open questions before planning | Test-first |
| --- | --- | --- | --- | --- | --- | --- | --- |
| milestone-tasks v1.8.0 | `8537e21` | read | yes | yes | **no** | only in `init` | no |
| [obra/superpowers](https://github.com/obra/superpowers) | `522986d` | read | yes | yes | yes | yes | yes |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `558baad` | read | yes | no | yes | yes | yes |
| [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) | `e2a0c67` | read | yes | yes | yes | yes | yes |
| [seropaski/lets-build](https://github.com/seropaski/lets-build) | `9e7eef9` | read | yes | yes | yes | yes | no |
| [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) | `744bc3b` | checked | yes | per phase | yes | yes | optional |
| [github/spec-kit](https://github.com/github/spec-kit) | `571736d` | checked | no | no | optional | yes | optional |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | `7c853de` | checked | no | no | optional | yes | no |

Evidence behind the five changes:

1. **No final milestone review.** Every compared project has some whole-feature check. Defects at the seams between tasks have no reviewer here, because each review is told to stay inside one task's scope.
2. **`run` and `next` ignore a failed plan review.** Only [status.md](../skills/milestone-tasks/references/status.md) reports unresolved plan-review findings. [run.md](../skills/milestone-tasks/references/run.md) and [task.md](../skills/milestone-tasks/references/task.md) never look at `docs/reviews/m<N>-plan-review.md`, so a run starts on a plan already marked broken.
3. **Reviews may have gone soft.** All 8 reviews of `m1` and `m2` listed findings (13 should-fix, 33 nits). In `m3`, 6 of 7 listed none, not even a nit. One of those six was `m3-03`, the change that left the gap in item 2. This is a signal, not proof: the later changes may simply be cleaner.
4. **`plan` never asks.** [plan.md](../skills/milestone-tasks/references/plan.md) has no step for unclear requirements and doesn't show the task breakdown before writing it.
5. **Nothing requires a failing test first, or the full suite.** Superpowers' release notes report that sessions given one named test file ran only that file in 11 of 12 trials, so a broken neighbouring test went unseen.

What the outside evidence says about how much to add:

- [A 50-ticket comparison](https://uvik.net/spec-driven-development-benchmark/) merged 80–84% of tickets with spec tools against 72% without, inside a stated noise band of plus or minus 10 points.
- [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) found 92 of 98 skills made no measurable difference. The ones that helped supplied steps the agent would otherwise skip.
- [Extra review rounds by the same model](https://arxiv.org/abs/2603.16244) added more noise than recall in a small synthetic study. So `m4` adds one review with a new scope, not more rounds over the same diff.

## Decisions

Chosen while planning. The user approved the five changes; these details are defaults the user can still change.

### D1. A plan-review blocker stops work; a should-fix doesn't

- A milestone is **blocked by its plan review** when `docs/reviews/m<N>-plan-review.md` lists one or more `blocker` findings and nothing below clears them.
- Two things clear a blocker: a later plan review that no longer lists it, or a dated `docs/progress.md` entry `### <date> — m<N> plan review blockers accepted` that names it. Only the user can accept a blocker, and an entry covers only the blockers it names.
- `run`, `next` and `<task id>` stop before changing anything, name the blockers, and print `/milestone-tasks review m<N>`.
- Open `should-fix` findings are named once and don't stop work.
- No plan review file means nothing to check. Plan review stays optional.

### D2. Milestone closeout lives in its own file

The **Starting a new milestone** section of `SKILL.md` moves to `references/closeout.md`, read only at the step that closes a milestone. That frees room under Codex's 8,000-byte limit. The move changes no behavior.

### D3. The milestone review comes before closeout

- **When it's due:** every task of `m<N>` is `done` with a settled review, the milestone has two or more tasks, and it has no milestone summary yet. A one-task milestone skips it, because the task review already covered the same diff.
- **Command:** `/milestone-tasks review m<N>`. The files decide what it means: all tasks done and settled is a milestone review; anything else is the existing plan review.
- **State:** the review adds one row to the status table, `| m<N> | Milestone review | done | <last task id> | <review> |`, using the existing Review values. The row appears only once a review has run, so `next` never picks it up and older projects need no migration.
- **Files:** the report goes to `docs/reviews/m<N>-review.md`, committed as `m<N> (milestone review):`.
- **Question it answers:** does the finished milestone meet its goals, and do the tasks work together? It doesn't repeat each task's acceptance criteria.
- **Fixes:** `/milestone-tasks fix m<N>` fixes all findings in one session, committed as `m<N> (milestone fix):`. Should-fix only settles as `fixes applied`. A fixed blocker gets one re-review of the fix diff. If a blocker is still open after that, stop and ask the user.
- **Closeout** happens when the milestone review settles, or with the last task review for a one-task milestone.
- **Pull requests:** under a per-task pull request rule, the review, its fixes and the closeout share one branch, `m<N>-review`, and one pull request.

### D4. Reviewers must show how they tried to break it

- Reviewers start from "this misses its goal until the evidence says otherwise". The task file's ticks and the progress entry are claims, not evidence.
- Every report gains a **Probes** section: at least three attempts to break the work beyond its acceptance criteria, each with the input or starting state and the observed result, then a line saying what wasn't checked.
- For instructions and docs, a probe is a starting state followed through the text to see where it ends.
- Behavior the spec doesn't mention is judged by what a reasonable user would expect. A crash on an unnamed input isn't a nit.
- The rule against inventing defects stays. An approval with no findings is still a good result; it now has to show its work.

### D5. `plan` settles open questions once, then shows the breakdown

- Facts are looked up on disk. Only decisions go to the user, all in one round, each with a recommended answer.
- The task breakdown (id, title, what it delivers, dependencies) is shown for a yes before any file is written.
- If no one can answer, the session uses its recommended answers and records each as `Assumption:` in the plan entry and in the affected task's `## Context`.
- If nothing is open, it asks nothing. It never invents questions.

### D6. Failing test first, then the whole suite

- A task that adds or changes behavior in a project with a test runner writes the test first, sees it fail for the expected reason, then implements. The progress entry quotes both runs.
- Exempt: docs, configuration, refactors that keep behavior (existing tests pass before and after), and projects with no test runner. The entry says which exemption applies.
- Before a task or fix is `done`, the project's full test command runs, not just the new test file. Every failure is reported by name, including ones the task didn't cause.

## Constraints on every m4 task

- `npx skills` installs from the default branch, so each merged task must leave the skill consistent on its own.
- `SKILL.md` stays under 8,000 bytes (7,680 at the start of `m4`).
- A mode never opens another mode's file. A shared helper file is opened only at a step that names it, and `SKILL.md` links every file in `references/`.
- Zero dependencies in the skill, `scripts/`, `tests/` and `evals/`.
- Live evals make paid model calls. A spec that asks for one accepts `[unverified]` with the reason when the user hasn't approved live calls or the CLI isn't available.
- Rejected again for `m4`: parallel worktrees, a command-line tool, lifecycle hooks, agent personas and extra review rounds.

## After m4

The installed copy of the skill that runs `m4` is v1.8.0, which has no milestone review. After `m4-07` is merged, run the new review on `m4` itself by pointing a fresh session at this repository's `skills/milestone-tasks/SKILL.md`.
