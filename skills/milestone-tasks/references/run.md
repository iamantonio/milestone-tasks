# Mode 6: run a milestone (`/milestone-tasks run <milestone>`)

Works through a planned milestone with no one starting each session. Use it only when the user asks for a run. This session is the **conductor**: it starts one fresh subagent per step and never does a task, review or fix itself.

**Before starting**

1. If the harness can't start subagents that have their own context, say so, print the kickoff line for the next task and stop. Never play the roles in this session instead.
2. Check that git is used, `git status --short` is empty (if the only entries are this milestone's untracked `*-review-prompt.md` files, commit each on its own as `m<N>-<NN> (review prompt)`), every task file of the milestone is committed, and commits are allowed. Asking for a run allows commits on the current branch; pushing and merging follow the **Finish rule**. If a check fails, say what to fix and stop.
3. Read `docs/progress.md` and the milestone's task files. Tell the user, in a few lines, the task order, the Finish rule, and any task you already expect to stop at. If the rule pushes or merges to a branch that seems to deploy (a deploy workflow, hosting config or the docs say so) and doesn't mark that as approved, ask now and stop.

**For each task, in dependency order, one at a time**

Take the first task that isn't finished. A task is finished when it is `done`, its review is settled (`approved` or `fixes applied`), and the **Finish rule** has been carried out for it. On resuming, check that last part first for tasks already reviewed (the commits are on the remote, or the pull request is merged): if it isn't done, retry it, and stop if it still fails. Never build a task on another task's unmerged work when the rule says to merge. Start from whatever state the files show, so running the command again resumes the milestone.

Before **each** launch below, including a resume or re-review, record a prediction using **Effort shadow mode** (read [effort-shadow-mode.md](effort-shadow-mode.md) before the first launch). If the user opts out, skip all shadow predictions and results, and don't read that file. Leave the model and effort unchanged.

1. **Task** (status `todo`, `in progress` with a checkpoint, or `blocked` when the user has now given what it was waiting for; pass that on word for word): a fresh subagent runs Mode 2.
2. **Review** (Review `pending`): a different fresh subagent runs Mode 3, **run a review**.
3. **Fix** (Review `changes requested`): another fresh subagent runs Mode 4. If it fixed a blocker, Review is `pending` again: go back to 2 with a new subagent.

Start each subagent with no inherited conversation. Give it only: the project path, the task id, the mode to run, the path of this skill's `SKILL.md` to read (its table names the reference file for that mode, which the subagent must read too), that commits are allowed and the review prompt is committed on its own, and that it must stop and report instead of asking a question. Don't pass the reviewer your opinion or the implementer's account of the work.

After each step, check the result on disk instead of trusting the report: the status table, the new commit in `git log`, the review file, an empty `git status --short`, and that the push, pull request or merge the Finish rule calls for really happened. Record the shadow outcome even if the run must stop.

**Stop the run** and tell the user what is needed, with the `run` line that resumes it, when any of these happens. A task that stops partway leaves a committed checkpoint (Mode 2 step 6), so the tree is clean and the same command resumes. Leave any other uncommitted files as they are and name them.

- a task is `blocked`, or needs a scope or design change;
- an acceptance criterion is unticked, or needs the user's own eye, approval, account or device;
- the next step would deploy, publish, spend money, delete data, or touch production, unless the user approved that exact step for this run, or it is a merge or push whose deploy the Finish rule marks as approved;
- a push, pull request, merge or required check that the Finish rule calls for fails;
- a task still has a `blocker` after its second fix. Count its `(fix)` commits, including those from earlier runs, and continue past two only if the user says so;
- a step ends without the expected commit, status or review file, or leaves uncommitted files behind.

**When every task is finished:** check that the milestone summary is in `docs/progress.md` and that `docs/archive/m<N>-progress.md` was written and committed with the record that settled the last review (with stale **Codebase Patterns & Gotchas** pruned). If the summary is missing, put it in your report; if either the summary or archive is missing, say so — don't open or merge anything just to add them. Report one line per task: commit, findings by severity, verdict, anything deferred. **Stop.** Don't plan the next milestone.
