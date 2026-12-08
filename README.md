# milestone-tasks

An agent skill for running software projects as **milestones** broken into small, single-session **tasks** — with a disk-backed handoff log and a self-contained code-reviewer prompt generated after every task.

## How it works

1. **Every milestone starts in a fresh context window** — plan the milestone into 4–10 dependency-ordered task files under `docs/tasks/` and initialize `docs/progress.md`.
2. **Every task runs in its own fresh context window** — one session never does two tasks, keeping context focused and scope tight.
3. **Every task ends with a code-reviewer prompt** — saved to `docs/reviews/` and printed ready to paste into a separate reviewer session.

## Installation

### Using `skills` CLI

```bash
npx skills add iamantonio/milestone-tasks
```

### Manual installation

Copy `skills/milestone-tasks/` into your agent's skills directory (for example, `~/.gemini/config/skills/milestone-tasks/`, `~/.claude/skills/milestone-tasks/`, or `.agents/skills/milestone-tasks/` inside a project).

## Usage

- **Plan a milestone:**
  ```
  /milestone-tasks plan m1
  ```
- **Run the next ready task (in a fresh session):**
  ```
  /milestone-tasks next
  ```
- **Run a specific task (in a fresh session):**
  ```
  /milestone-tasks m1-02
  ```
- **Generate a review prompt for a completed task:**
  ```
  /milestone-tasks review m1-02
  ```

## License

MIT
