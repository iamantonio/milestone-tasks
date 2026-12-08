---
name: milestone-tasks
description: Run a project as milestones broken into small tasks, each worked in its own fresh context window, with a handoff log on disk and a ready-to-paste code-reviewer prompt after every task. Use when the user says "/milestone-tasks", asks to plan a milestone into tasks, to start/do the next task, to work task X, or to write a review prompt for a finished task, and in any project that already has docs/progress.md and docs/tasks/.
---

# milestone-tasks

A project is built as **milestones**, each split into **tasks**. The rules:

1. **Every milestone starts in a new context window.**
2. **Every task is worked in its own context window.** One session never does two tasks.
3. **Every task ends with a code-reviewer prompt** for a separate reviewer session.

A fresh session knows nothing except what's on disk, so everything goes through files.

## Files (under the project root)

- `docs/<design doc>.md`: the design, if one exists. It holds the decisions; the task files refer to it and never duplicate it.
- `docs/tasks/m<N>-<NN>-<slug>.md`: one file per task (e.g. `m1-02-catalog-extractor.md`).
- `docs/progress.md`: the handoff log. A status table of every task at the top, then dated entries, newest last.

If the project already has its own conventions for these (another folder, a TASKS.md), use them instead and say so once.

## Mode 1: plan a milestone (`/milestone-tasks plan <milestone>`)

1. Read the design doc and `docs/progress.md` if they exist.
2. Split the milestone into tasks a single session can finish and a reviewer can check in one sitting. Usually 4–10. Order them by dependency.
3. Write one task file per task, using this template:

   ```markdown
   # m<N>-<NN>: <title>

   **Status:** todo | in progress | done | blocked
   **Depends on:** <task ids, or none>

   ## Goal
   One paragraph: what exists after this task that didn't before.

   ## Context
   Design decisions that apply (link sections of the design doc), and facts from earlier tasks it relies on (link progress entries).

   ## Scope
   Files and folders this task may create or change. What is explicitly out of scope.

   ## Inputs / outputs
   What it reads, what it produces (files, commands, data), with paths.

   ## Acceptance criteria
   A checklist the reviewer can verify: commands that must run, tests that must pass, numbers to report.

   ## Review focus
   The specific things most likely to go wrong in this task.
   ```

4. Create or update `docs/progress.md`: add the milestone's tasks to the status table, plus a dated entry saying the plan was written.
5. If the project isn't a git repo, suggest `git init` once. One commit per task makes review a diff.
6. **Stop.** Don't start a task in this session. Print the kickoff line for the first task (see below).

## Mode 2: do a task (`/milestone-tasks next` or `/milestone-tasks <task id>`)

1. **Fresh-context check.** If this session has already worked a different task, or has done substantial unrelated work, don't start. Print the kickoff line and tell the user to open a new session. (If the harness can start a new session itself, offer that instead.)
2. Read the design doc, `docs/progress.md`, and the task file. `next` means the first `todo` task whose dependencies are all `done`.
3. Set the task's status to `in progress` in its file and in the progress table.
4. Do the work, staying inside **Scope**. If the task turns out to need out-of-scope changes or a design change, stop and ask. Don't silently widen it.
5. Verify every acceptance criterion yourself, and report honestly which passed and which didn't.
6. Commit if the project uses git and the user allows commits. One commit per task, with the message starting `m<N>-<NN>:`.
7. Update the files:
   - Task file: status `done` (or `blocked`, with the reason).
   - Progress log entry: date; what was built; files changed; acceptance results; **discoveries the next tasks need** (schema quirks, counts, gotchas); anything left open.
   - Later task files whose plan changed because of what you learned.
8. Write the **review prompt** (Mode 3) and print it in a fenced block. Also save it as `docs/reviews/m<N>-<NN>-review-prompt.md`.
9. Print the kickoff line for the next task. Don't start it.

## Mode 3: review prompt (`/milestone-tasks review <task id>`)

Write a self-contained prompt for a reviewer who has no context. It must include:

- **Role and scope:** "You are reviewing task m<N>-<NN> of <project>. Review only this task's changes." Include the exact diff command (`git diff <base>..<head>` or `git show <commit>`), or the list of files if there's no git.
- **What to read first:** paths to the design doc sections, the task file, and the task's progress entry.
- **Acceptance criteria:** copied from the task file, each to be verified, re-running commands and tests where possible.
- **Design constraints** that must hold (quoted from the design doc).
- **Review focus:** the task's own list, plus the defaults below.
- **Defaults to check every time:** correctness bugs and edge cases; error handling; data loss or destructive operations; secrets or personal data in code or logs; tests that actually test the behavior; scope creep beyond the task; code that later tasks will trip over.
- **Output format:** findings ranked by severity (blocker / should-fix / nit), each with file:line, what's wrong, a concrete failure scenario, and a suggested fix. End with a verdict: approve, or approve once the blockers are fixed. The reviewer reports only and makes no edits unless asked.

## Kickoff line

What the user pastes into a new session to run a task:

```
/milestone-tasks m<N>-<NN>
```

When the skill isn't installed where the new session runs, use the long form instead: "Read docs/<design>.md, docs/progress.md and docs/tasks/m<N>-<NN>-<slug>.md, then do that task following its acceptance criteria. When done, update the progress log and write a code-reviewer prompt."

## Starting a new milestone

When the last task of a milestone is `done`, add a milestone summary entry to the progress log: what now works, the open issues carried forward, and the review findings still unresolved. Then tell the user to open a new session and run `/milestone-tasks plan m<N+1>`.
