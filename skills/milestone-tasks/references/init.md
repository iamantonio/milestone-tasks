# Mode 0: initialize a project (`/milestone-tasks init`)

Optional bootstrap for greenfield projects without a design doc:

1. Ask concise clarifying questions only for what isn't already clear (goals, non-goals, stack, constraints, rough milestones).
2. Write `docs/design.md` using [assets/design-template.md](../assets/design-template.md) and initialize `docs/progress.md` using [assets/progress-template.md](../assets/progress-template.md).
3. If the project isn't a git repo, suggest `git init` once.
4. Settle the **Finish rule** (in `SKILL.md`) and commit these files with the message `Plan: design and progress log`, if git is used and commits are allowed. Otherwise list them as uncommitted.
5. **Stop.** Print the kickoff line for planning the first milestone: `/milestone-tasks plan m1`.
