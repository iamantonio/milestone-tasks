# Mode 1: plan a milestone (`/milestone-tasks plan <milestone>`)

1. Read the design doc and `docs/progress.md` if they exist (and inspect relevant files on disk in an existing repo so task scopes, paths, and verification commands match the real codebase).
2. Split the milestone into dependency-ordered tasks that a single session can finish and a reviewer can check in one sitting:
   - **1–3 tasks** for focused milestones (small features, bug-fix batches, targeted refactors).
   - **4–10 tasks** for larger milestones.
   - Size by real scope, not a task-count quota: never pad a small change with artificial tasks, and never pack multi-session work into 1–3 oversized tasks — if a task cannot be implemented, verified, and reviewed cleanly in one sitting, split it.
3. Write one task file per task using [assets/task-template.md](../assets/task-template.md) (with sections: `Goal`, `Context`, `Scope`, `Inputs / outputs`, `Acceptance criteria`, `Review focus`).
4. Create or update `docs/progress.md` (using [assets/progress-template.md](../assets/progress-template.md) if new): add the milestone's tasks to the status table, plus a dated entry saying the plan was written.
5. If the project isn't a git repo, suggest `git init` once. One commit per task makes review a diff.
6. Settle the **Finish rule** (in `SKILL.md`) unless the user already has: the `commit only` in a new template is a default, not their answer. The line goes directly under the title, above `## Status`.
7. **Commit the plan** if git is used and commits are allowed: only the files this mode wrote (task files, `docs/progress.md`, and the design doc if it is new), with the message starting `m<N> (plan):`. Then run `git status --short docs/` and check that no task file is left untracked or ignored. A new clone or worktree can't see an uncommitted plan, so if you didn't commit, list the uncommitted files and say so.
8. **Stop.** Don't start a task in this session. Using the **Kickoff line** invocation prefix rules in `SKILL.md`, print `/milestone-tasks review m<N>` as an optional fresh-context check of the milestone plan before execution, the kickoff line for the first task, and `/milestone-tasks run m<N>` as the way to run the whole milestone.
