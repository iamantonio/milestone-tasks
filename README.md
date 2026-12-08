# milestone-tasks

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An agent skill for running software projects as **milestones** broken into small, single-session **tasks** — backed by a handoff log on disk and a self-contained code-reviewer prompt generated after every task.

## Why `milestone-tasks`?

Long coding-agent sessions degrade over time: context fills up, scope creeps, earlier decisions get forgotten, and self-reviews become rubber stamps.

`milestone-tasks` prevents that by enforcing three simple rules:

1. **Every milestone starts in a fresh context window.** Planning happens up front in its own session, producing 4–10 dependency-ordered task specs.
2. **Every task runs in its own fresh context window.** One session never works two tasks, keeping context clean and scope tight.
3. **Every task ends with an independent code review.** The agent writes a self-contained reviewer prompt — with exact diffs, acceptance criteria, and failure checks — ready to paste into a separate session.

Because a fresh session knows nothing except what is on disk, all state flows through plain Markdown files checked into your repository.

## Workflow at a Glance

```mermaid
flowchart LR
    A["Fresh Session<br/>/milestone-tasks plan m1"] --> B["docs/tasks/m1-*.md<br/>+ docs/progress.md"]
    B --> C["Fresh Session<br/>/milestone-tasks next"]
    C --> D["Implement in scope,<br/>verify, commit"]
    D --> E["Update progress.md<br/>+ save review prompt"]
    E --> F["Separate Session<br/>Paste review prompt"]
    F -->|"More tasks in m1"| C
    F -->|"Milestone complete"| G["Fresh Session<br/>/milestone-tasks plan m2"]
```

## Installation

### VS Code (GitHub Copilot)

#### Option 1: Install directly in VS Code (no CLI required)

This repository includes an [Agent Plugins 1.0](https://agent-plugins.org) `plugin.json` manifest so VS Code can install it straight from GitHub:

1. Open the Command Palette (`Cmd+Shift+P` on macOS, `Ctrl+Shift+P` on Windows/Linux).
2. Run **`Chat: Install Plugin from Source`** *(or run **`Chat: Open Customizations`**, open **Plugins**, and click **`+`**)*.
3. Paste the repository URL:
   ```text
   https://github.com/iamantonio/milestone-tasks
   ```
4. Choose **User** (available in all workspaces) or **Workspace** (current project only).

#### Option 2: Install via CLI

Install for the current project:

```bash
npx skills add iamantonio/milestone-tasks -a github-copilot
```

Or install globally across all your VS Code workspaces:

```bash
npx skills add iamantonio/milestone-tasks -a github-copilot -g
```

#### Option 3: Manual copy (no Node.js required)

Copy `skills/milestone-tasks/` to one of VS Code's auto-discovered skill folders:

| Scope | Destination path |
| --- | --- |
| Current workspace | `.github/skills/milestone-tasks/` *(or `.agents/skills/milestone-tasks/`)* |
| All workspaces (personal) | `~/.copilot/skills/milestone-tasks/` *(or `~/.agents/skills/milestone-tasks/`)* |

**Verify in VS Code:** Open Chat, type `/milestone-tasks`, and confirm it appears in the slash-command menu (you can also view or manage it via **`Chat: Open Customizations`**).

---

### Other Agents (Claude Code, Gemini / Antigravity, Codex, etc.)

#### Using the `skills` CLI

```bash
npx skills add iamantonio/milestone-tasks
```

#### Manual installation

Copy `skills/milestone-tasks/` into your agent's skills directory:

| Agent / Environment | Destination path |
| --- | --- |
| Project-local (universal) | `.agents/skills/milestone-tasks/` |
| Claude Code | `~/.claude/skills/milestone-tasks/` |
| Gemini / Antigravity | `~/.gemini/config/skills/milestone-tasks/` |

### Using without installing

If a session runs in an environment where the skill is not installed, `milestone-tasks` supports a self-contained long-form kickoff prompt:

```text
Read docs/<design>.md, docs/progress.md and docs/tasks/m1-01-<slug>.md, then do that task following its acceptance criteria. When done, update the progress log and write a code-reviewer prompt.
```

## Quick Start

Here is a typical cycle across fresh sessions:

1. **Session 1 — Plan Milestone 1**
   ```text
   /milestone-tasks plan m1
   ```
   The agent reads your design doc (if one exists), creates task files under `docs/tasks/`, initializes `docs/progress.md`, and stops after printing the kickoff line for `m1-01`.

2. **Session 2 — Execute the next ready task** *(open a new session)*
   ```text
   /milestone-tasks next
   ```
   The agent picks the first `todo` task whose dependencies are all `done`, stays strictly within its declared scope, verifies every acceptance criterion, commits (if enabled), logs discoveries to `docs/progress.md`, saves a review prompt to `docs/reviews/`, and prints the kickoff line for the next task.

3. **Session 3 — Independent code review** *(open a new session)*
   Paste the generated review prompt from `docs/reviews/m1-01-review-prompt.md` into a fresh reviewer session. The reviewer inspects the diff read-only and returns severity-ranked findings (`blocker`, `should-fix`, `nit`) with a clear verdict.

4. **Repeat** until every task in `m1` is `done`. After the final task, the agent appends a milestone summary to `docs/progress.md` and instructs you to open a fresh session for `/milestone-tasks plan m2`.

> **Tip:** You don't have to memorize slash commands. The skill also activates on natural requests like *"plan milestone 2 into tasks"*, *"start the next task"*, *"work on m1-03"*, or *"write a review prompt for m1-02"*, as well as in any project that already contains `docs/progress.md` and `docs/tasks/`.

## Commands & Modes

| Command | Mode | What it does |
| --- | --- | --- |
| `/milestone-tasks plan <milestone>` | **Plan** | Splits a milestone (e.g. `m1`) into 4–10 dependency-ordered task files, updates `docs/progress.md`, suggests `git init` if needed, and stops with the first kickoff line. |
| `/milestone-tasks next` | **Execute** | Runs the first `todo` task whose dependencies are all `done` in a fresh session. |
| `/milestone-tasks <task-id>` | **Execute** | Runs a specific task (e.g. `m1-02`) in a fresh session. |
| `/milestone-tasks review <task-id>` | **Review** | Generates (or regenerates) a standalone reviewer prompt for the specified task. |

### Mode 1: Plan a Milestone

- Reads `docs/<design doc>.md` and `docs/progress.md` if present. Task files link to sections of the design doc rather than duplicating decisions.
- Breaks the milestone into single-session tasks sized so a reviewer can verify each one in a single sitting.
- Creates one file per task under `docs/tasks/m<N>-<NN>-<slug>.md` and updates the status table and dated log in `docs/progress.md`.
- Stops without starting implementation so the first task gets a clean context window.

### Mode 2: Execute a Task

- **Fresh-context guard:** Refuses to start if the current session already worked another task or performed substantial unrelated work, prompting you to open a new session instead.
- **Strict scope:** Updates task status to `in progress`, stays inside the task's `## Scope`, and stops to ask if out-of-scope or design changes become necessary.
- **Honest verification:** Runs and reports every item in `## Acceptance criteria` explicitly.
- **Clean git history:** When git is used and commits are allowed, creates one commit per task prefixed with `m<N>-<NN>:`, making code review a single diff.
- **Rich handoff:** Marks the task `done` (or `blocked` with a reason), appends a dated entry to `docs/progress.md` highlighting **discoveries later tasks need** (schema quirks, counts, gotchas), and updates downstream task files if the plan shifted.
- **Review handoff:** Saves the reviewer prompt to `docs/reviews/m<N>-<NN>-review-prompt.md`, prints it in a fenced block, and prints the next task's kickoff line without starting it.

### Mode 3: Independent Review Prompt

Every generated review prompt is completely self-contained for a reviewer with zero prior context. It includes:

- **Role, scope, and exact diff command** (`git diff <base>..<head>` or `git show <commit>`, or an explicit file list if not using git)
- **Required reading** (design doc sections, task file, and progress log entry)
- **Acceptance criteria** copied directly from the task file to be re-verified
- **Design constraints** quoted from the design doc
- **Review checklist** combining task-specific risks with standard checks:
  - Correctness bugs and edge cases
  - Error handling
  - Data loss or destructive operations
  - Secrets or personal data in code or logs
  - Tests that genuinely exercise the intended behavior
  - Scope creep beyond the task boundary
  - Traps that later tasks could trip over
- **Structured output format:** Severity-ranked findings (`blocker` / `should-fix` / `nit`) with `file:line`, failure scenario, and suggested fix, ending with an explicit verdict (`approve` or `approve once the blockers are fixed`). The reviewer reports only and makes no edits unless asked.

## Files Created in Your Project

```text
your-project/
└── docs/
    ├── design.md                        # Optional: architectural decisions (referenced, never duplicated)
    ├── progress.md                      # Status table at top + chronological handoff log
    ├── tasks/
    │   ├── m1-01-project-scaffold.md    # One self-contained spec per task
    │   ├── m1-02-catalog-extractor.md
    │   └── ...
    └── reviews/
        ├── m1-01-review-prompt.md       # Saved reviewer prompts, ready to paste
        └── ...
```

If your project already uses its own conventions (such as another docs folder or a `TASKS.md` file), the skill adopts them instead and notes the convention once.

## Templates & Examples

<details>
<summary><strong>Task file template (<code>docs/tasks/m&lt;N&gt;-&lt;NN&gt;-&lt;slug&gt;.md</code>)</strong></summary>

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

</details>

<details>
<summary><strong>Example <code>docs/progress.md</code> structure</strong></summary>

```markdown
# Project Progress

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| m1-01 | Project scaffold | done | none |
| m1-02 | Catalog extractor | in progress | m1-01 |
| m1-03 | Index builder | todo | m1-02 |

## 2026-04-01 — Milestone 1 planned
Created 3 task specs for `m1` under `docs/tasks/` based on `docs/design.md`.

## 2026-04-01 — m1-01: Project scaffold
- **Built:** Initial package layout, test runner, and CLI entrypoint.
- **Files changed:** `pyproject.toml`, `src/app/cli.py`, `tests/test_cli.py`
- **Acceptance:** `pytest` passed (4/4); `app --help` exited 0.
- **Discoveries for next tasks:** Config paths resolve relative to `APP_HOME` when set; fixture catalog in `tests/fixtures/` uses UTF-8 with BOM on two legacy rows.
- **Open items:** None.
```

</details>

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── plugin.json            # Agent Plugins 1.0 manifest (enables native VS Code install)
└── skills/
    └── milestone-tasks/
        └── SKILL.md       # Skill definition and full agent instructions
```

## License

MIT — see [LICENSE](LICENSE) for details.
