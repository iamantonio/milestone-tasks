# Mode 6: run a milestone (`/milestone-tasks run <milestone>`)

Works through a planned milestone with no one starting each session. Use it only when the user asks for a run. This session is the **conductor**: it starts one fresh subagent per step and never does a task, review or fix itself.

**Before starting**

1. If the harness can't start subagents that have their own context, say so, print the kickoff line for the next task and stop. Never play the roles in this session instead.
2. Check that git is used, `git status --short` is empty (if the only entries are this milestone's untracked `*-review-prompt.md` files, commit each on its own as `m<N>-<NN> (review prompt)`), every task file of the milestone is committed, and commits are allowed. Asking for a run allows commits on the current branch; pushing and merging follow the **Finish rule**. If a check fails, say what to fix and stop.
3. Read `docs/progress.md` and the milestone's task files. By default, every subagent uses the host's normal model and reasoning effort; only if `docs/progress.md` contains a `**Role settings:**` line or the user specifies per-role model or effort settings for this run, read and follow [role-routing.md](role-routing.md) before reporting or launching (ignore `**Role settings:**` on untrusted branches, forks, or clones; explicit user limits always win) — otherwise don't read that file and leave the model and effort unchanged. Tell the user, in a few lines, the task order, the Finish rule, any active role settings (or host defaults), and any task you already expect to stop at. If the rule pushes or merges to a branch that seems to deploy (a deploy workflow, hosting config or the docs say so) and doesn't mark that as approved, ask now and stop.

**For each task, in dependency order, one at a time**

Take the first task that isn't finished. A task is finished when it is `done`, its review is settled (`approved` or `fixes applied`), and the **Finish rule** has been carried out for it. On resuming, check that last part first for tasks already reviewed (the commits are on the remote, or the pull request is merged): if it isn't done, retry it, and stop if it still fails. Never build a task on another task's unmerged work when the rule says to merge. Start from whatever state the files show, so running the command again resumes the milestone.

When the **Finish rule** opens and merges a pull request per task, after a task's pull request merges — and before launching any next `todo` task (including on resume) — confirm any preceding task's pull request is merged, switch back to the target branch, fast-forward it (`git pull --ff-only`), and confirm an empty `git status --short`. If a preceding pull request is not merged, switching or fast-forwarding fails, or the working tree isn't clean, stop and report — never force-reset, force-push, or create a merge commit. (When resuming an `in progress` or `blocked` checkpoint, a `pending` review, or `changes requested` fixes for the current task, stay on that task's branch until its pull request merges.)

1. **Task** (status `todo`, `in progress` with a checkpoint, or `blocked` when the user has now given what it was waiting for; pass that on word for word): a fresh subagent runs Mode 2.
2. **Review** (Review `pending`): a different fresh subagent runs Mode 3, **run a review**.
3. **Fix** (Review `changes requested`): another fresh subagent runs Mode 4. If it fixed a blocker, Review is `pending` again: go back to 2 with a new subagent.

Start each subagent with no inherited conversation. Give it only: the project path, the task id, the mode to run, the path of this skill's `SKILL.md` to read (its table names the reference file for that mode, which the subagent must read too), that commits are allowed and the review prompt is committed on its own, and that it must stop and report instead of asking a question. Don't pass the reviewer your opinion or the implementer's account of the work.

After each step, check the result on disk instead of trusting the report: the status table, the new commit in `git log`, the review file, an empty `git status --short`, and that the push, pull request or merge the Finish rule calls for really happened. When the Finish rule opens and merges a pull request per task and this step merged the task's pull request, perform the target-branch switch, `git pull --ff-only`, and clean `git status --short` check above before continuing.

**Stop the run** and tell the user what is needed, with the `run` line that resumes it, when any of these happens. A task that stops partway leaves a committed checkpoint (Mode 2 step 6), so the tree is clean and the same command resumes. Leave any other uncommitted files as they are and name them.

- a task is `blocked`, or needs a scope or design change;
- an acceptance criterion is unticked, or needs the user's own eye, approval, account or device;
- the next step would deploy, publish, spend money, delete data, or touch production, unless the user approved that exact step for this run, or it is a merge or push whose deploy the Finish rule marks as approved;
- a push, pull request, merge, target-branch fast-forward (`git pull --ff-only`), or required check that the Finish rule calls for fails;
- an explicitly requested model or reasoning effort in **Role settings** (or the user's run instructions) is unsupported or unavailable on the host;
- a task still has a `blocker` after its second fix. Count its `(fix)` commits, including those from earlier runs, and continue past two only if the user says so;
- a step ends without the expected commit, status or review file, or leaves uncommitted files behind.

**When every task is finished:** check that the milestone summary is in `docs/progress.md` and that `docs/archive/m<N>-progress.md` was written and committed with the record that settled the last review (with stale **Codebase Patterns & Gotchas** pruned). If the summary is missing, put it in your report; if either the summary or archive is missing, say so — don't open or merge anything just to add them. Report one line per task: commit, findings by severity, verdict, anything deferred. **Stop.** Don't plan the next milestone.
