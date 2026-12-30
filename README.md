# milestone-tasks

[![Validate Skill & Plugin](https://github.com/iamantonio/milestone-tasks/actions/workflows/validate.yml/badge.svg)](https://github.com/iamantonio/milestone-tasks/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An agent skill for running new or existing software projects as **milestones** broken into small, single-session **tasks** — backed by a disk-based handoff log, pinned codebase gotchas, and a self-contained code-reviewer prompt after every task.

Zero dependencies. Plain Markdown. Works with VS Code (GitHub Copilot), Claude Code, Gemini CLI, Antigravity, Codex, or any chat-based coding agent.

## Why `milestone-tasks`?

Long coding-agent sessions degrade over time: context fills up, scope creeps, earlier decisions get forgotten, and self-reviews become rubber stamps.

`milestone-tasks` prevents that with three simple rules:

1. **Every milestone starts in a fresh context window.** Planning happens up front in its own session, producing dependency-ordered task specs (1–3 for focused changes, 4–10 for larger milestones).
2. **Every task runs in its own fresh context window.** One session never works two tasks, keeping context clean and scope tight.
3. **Every task ends with an independent code review.** The agent saves a self-contained reviewer prompt — with exact diffs, acceptance criteria, and failure checks — that a separate session runs via `/milestone-tasks review <task-id>` (or by pasting the prompt), plus a structured `fix` loop for addressing findings. Once all tasks of a milestone are done, one more independent review checks that they work together before the milestone closes.

The task specs, progress log and reviews carry the handoff between sessions. For automated runs, optional [role routing](#role-routing-optional) lets you assign separate models or reasoning effort to implementation and review while leaving host defaults unchanged unless you opt in.

## Workflow at a Glance

```mermaid
flowchart LR
    A["Fresh Session<br/>/milestone-tasks plan m1"] -->|"Your yes to the tasks"| B["docs/tasks/m1-*.md<br/>+ docs/progress.md"]
    B -.->|"Optional plan check"| P["Fresh Session<br/>/milestone-tasks review m1"]
    P -.->|"No open blocker"| C
    B --> C["Fresh Session<br/>/milestone-tasks next"]
    C --> D["Implement in scope,<br/>verify with evidence"]
    D --> E["Update progress.md, commit<br/>+ save review prompt"]
    E --> F["Fresh Session<br/>/milestone-tasks review m1-01"]
    F -->|"Blockers or should-fix"| G["Fresh Session<br/>/milestone-tasks fix m1-01"]
    G -->|"Blockers fixed"| F
    F -->|"Approved + more tasks"| C
    G -->|"Should-fix only + more tasks"| C
    F -->|"Approved + last task"| M["Fresh Session<br/>/milestone-tasks review m1<br/>(skipped with a single task)"]
    G -->|"Should-fix only + last task"| M
    M -->|"Blockers or should-fix"| X["Fresh Session<br/>/milestone-tasks fix m1"]
    X -->|"Blockers fixed"| M
    X -->|"Should-fix only, or blockers accepted"| H
    M -->|"Approved: milestone closes"| H["Fresh Session<br/>/milestone-tasks plan m2"]
```

## Installation

### VS Code (GitHub Copilot)

#### Option 1: Install directly in VS Code (no CLI required)

This repository includes an [Agent Plugins 1.0](https://agent-plugins.org) `plugin.json` manifest so VS Code can install it straight from GitHub. Agent plugins must be turned on first: enable the `chat.plugins.enabled` setting (if the plugin doesn't appear after installing, check that it is `true`).

1. Open the Command Palette (`Cmd+Shift+P` on macOS, `Ctrl+Shift+P` on Windows/Linux).
2. Run **`Chat: Install Plugin from Source`** *(or run **`Chat: Open Customizations`**, open **Plugins**, and click **`+`**)*.
3. Paste the repository URL:
   ```text
   https://github.com/iamantonio/milestone-tasks
   ```
4. Choose **User** (available in all workspaces) or **Workspace** (current project only).

Or open the install link, which needs the same `chat.plugins.enabled` setting and Copilot Agent Host support; VS Code asks you to confirm before it adds the marketplace and installs the plugin: [Install in VS Code](https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3Diamantonio%252Fmilestone-tasks%26plugin%3Dmilestone-tasks) (`vscode://chat-plugin/install?source=iamantonio%2Fmilestone-tasks&plugin=milestone-tasks`).

#### Option 2: Install via CLI

Install for the current project:

```bash
npx skills add iamantonio/milestone-tasks -a github-copilot
```

Or install globally across all your VS Code workspaces:

```bash
npx skills add iamantonio/milestone-tasks -a github-copilot -g
```

> **Supply-chain tip:** `npx skills` fetches the latest CLI from npm and installs from the repository's default branch. A project install (without `-g`) records the source commit and a `computedHash` of the installed files in `skills-lock.json`. Commit that file, then restore exactly that version elsewhere (for example in CI) with `npx skills install --frozen-lockfile`. In locked-down environments, prefer **Option 3 (Manual copy)** from a commit you have audited. Clone the repository, check out the full commit SHA with `git checkout --detach <commit-sha>`, then copy the skill folder.

#### Option 3: Manual copy (no Node.js required)

Copy the whole [`skills/milestone-tasks/`](skills/milestone-tasks/) folder, not just `SKILL.md`, to one of VS Code's auto-discovered skill folders:

| Scope | Destination path |
| --- | --- |
| Current workspace | `.github/skills/milestone-tasks/` *(or `.agents/skills/milestone-tasks/`)* |
| All workspaces (personal) | `~/.copilot/skills/milestone-tasks/` *(or `~/.agents/skills/milestone-tasks/`)* |

**Verify in VS Code:** Open Chat, type `/milestone-tasks`, and confirm it appears in the slash-command menu (you can also view or manage it via **`Chat: Open Customizations`**).

---

### Other Agents (Claude Code, Gemini CLI, Antigravity, Codex, etc.)

#### Using the `skills` CLI

```bash
npx skills add iamantonio/milestone-tasks
```

#### Claude Code plugin install

This repository is also a Claude Code plugin marketplace (`.claude-plugin/marketplace.json`). Add it, then install the plugin from it:

```bash
claude plugin marketplace add iamantonio/milestone-tasks
claude plugin install milestone-tasks@iamantonio-milestone-tasks
```

#### Gemini CLI skill install

Gemini CLI can install the skill straight from GitHub into `~/.gemini/skills/` (add `--scope workspace` for the current project only):

```bash
gemini skills install https://github.com/iamantonio/milestone-tasks.git --path skills/milestone-tasks
```

Run `/skills list` in a session to confirm it loaded. Free-tier and Google One users were moved from Gemini CLI to the Antigravity CLI on June 18, 2026; if that's you, use the Antigravity row below. The Antigravity CLI also reads `~/.gemini/skills/`; the Antigravity App and IDE don't, so use the manual path below for them.

#### Manual installation

Copy the whole [`skills/milestone-tasks/`](skills/milestone-tasks/) folder, not just `SKILL.md`, into your agent's skills directory:

| Agent / Environment | Destination path |
| --- | --- |
| Project-local (universal) | `.agents/skills/milestone-tasks/` |
| Claude Code | `~/.claude/skills/milestone-tasks/` |
| Gemini CLI | `~/.gemini/skills/milestone-tasks/` *(or `~/.agents/skills/milestone-tasks/`)* |
| Antigravity (App, CLI, IDE) | `~/.gemini/config/skills/milestone-tasks/` |
| Codex | `~/.agents/skills/milestone-tasks/` (all repositories) or `.agents/skills/milestone-tasks/` (one repository) |

### Using without installing

If a session runs in an environment where the skill is not installed, or you're not sure which command syntax your agent uses, paste the self-contained long-form kickoff prompt instead:

```text
Read docs/<design>.md, docs/progress.md and docs/tasks/m1-01-<slug>.md, then do that task following its acceptance criteria. When done, update the progress log and write a code-reviewer prompt.
```

## Quick Start

Here is a typical cycle across fresh sessions:

1. **Session 0 *(optional)* — Bootstrap a new or existing repo** *(if you don't have `docs/design.md` and `docs/progress.md` yet)*
   ```text
   /milestone-tasks init
   ```
   On an existing (brownfield) repo, inspects actual files on disk first (`README`, build/test manifests, CI, `AGENTS.md`/`CLAUDE.md`) without running uninspected commands, asks only what isn't already evident, writes `docs/design.md` grounded in the observed architecture and constraints, and seeds `docs/progress.md`'s **Codebase Patterns & Gotchas** with verified commands and invariants. On a new (greenfield) repo, asks concise clarifying questions to capture goals, non-goals, stack, constraints, and milestones.

2. **Session 1 — Plan Milestone 1** *(open a new session)*
   ```text
   /milestone-tasks plan m1
   ```
   Reads your design doc (and existing repo files as needed) and settles what they leave open: it asks only about decisions that would change the tasks, all in one message, each with a recommended answer. If nothing is open, it asks nothing. Then it shows the task breakdown and waits for your yes before it writes any file. After that it writes dependency-ordered task files under `docs/tasks/` (1–3 tasks for focused features, bug-fix batches, or refactors; 4–10 for larger milestones — always sized to finish and review in one sitting) and updates `docs/progress.md`. An answer that later milestones have to follow too, or that settles something your design doc calls undecided, also goes into that doc. Then it commits these files (if allowed), but not a design doc that already had uncommitted edits, and stops after printing the optional plan-review command, the kickoff line for `m1-01`, and `/milestone-tasks run m1`. If your Finish rule opens pull requests, it plans on the updated target branch and also prints the `git push` that has to come before the first task.
   - *Unattended planning:* say in the request that nobody can answer, and add any answers you already have:
     ```text
     /milestone-tasks plan m1, export as CSV, no one can answer questions
     ```
     The agent then writes the plan without waiting. It uses its recommended answer for everything still open, records each one as an `Assumption:` in `docs/progress.md` and in the tasks it affects, and lists them at the end so you can correct them before the first task starts. If you correct one later, work already built on it gets a new task for the rework, or belongs in the next milestone if this one is closed. Assumptions that nobody has confirmed by then are listed in the milestone review and in the closing summary. If the project has no Finish rule yet, it becomes `commit only (assumed)`, and the next plan that can ask you does. The agent never assumes that you approve a deploy: it leaves that question open and names it at the end. Without those words, `claude -p "/milestone-tasks plan m1"` only prints the questions or the breakdown, and writes nothing.
   - *Optional pre-flight check (open a fresh session):* run `/milestone-tasks review m1` to audit the planned specs against the real repository (missing scope files, stale paths/symbols, vague criteria, dependency or constraint conflicts) without editing code or specs, saving findings to `docs/reviews/m1-plan-review.md` before executing tasks. A `blocker` it lists stops `next`, `<task-id>` and `run m1` until a later plan review no longer lists it or you accept it by name (for example `/milestone-tasks run m1, I accept the plan-review blocker about the export format`). Your acceptance is recorded in `docs/progress.md`. If several are left, accept them all in one command: accepting only some records nothing. `should-fix` findings are named but don't stop work.

3. **Session 2 — Execute the next ready task** *(open a new session)*
   ```text
   /milestone-tasks next
   ```
   Picks the first ready task (or resumes an `in progress` checkpoint), stays strictly inside `## Scope`, starts a behavior change with a failing test, verifies every acceptance criterion with fresh evidence, runs the project's full test command, updates the task file and `docs/progress.md` (promoting durable gotchas), commits code and handoff together (if allowed), saves a review prompt to `docs/reviews/`, and prints the review and next-task kickoff lines.

4. **Session 3 — Independent code review** *(open a new session)*
   ```text
   /milestone-tasks review m1-01
   ```
   - Because `docs/reviews/m1-01-review-prompt.md` already exists, the agent runs the independent review without editing source code, tests, or task specs, writes severity-ranked findings (`blocker`, `should-fix`, `nit`) and a verdict (`approve`, `changes requested`, or `approve once the blockers are fixed`) to `docs/reviews/m1-01-review.md`, updates `docs/progress.md` (`approved` on a clean approval, including deferred nits, or `changes requested` for blockers or should-fix items), and commits only those doc/review updates.
   - If `docs/reviews/m1-01-review-prompt.md` does not exist yet (or you ask to regenerate it), the same command writes and saves the prompt and stops so a fresh session can run the review.
   - If `blocker` or `should-fix` findings are reported (or if you ran the review outside the skill by pasting `docs/reviews/m1-01-review-prompt.md`), open a fresh session and run:
     ```text
     /milestone-tasks fix m1-01
     ```
     This addresses findings, re-verifies, and commits (writing a new review prompt if blockers were fixed), or records a clean external `approve` without changing code.

5. **Or run the whole milestone with one command** *(open a new session after planning)*
   ```text
   /milestone-tasks run m1
   ```
   Start with a clean Git worktree and committed task files. The conductor starts a fresh subagent for each task, a different one for each review, and another for any fixes. By default it uses your host's model and reasoning effort; see [role routing](#role-routing-optional) to opt into separate settings for implementation and review. It stops when a task is blocked, needs a scope or design change, needs your own eye or approval, or still has a blocker after two fixes. After the last task it starts the milestone review and its fixes the same way, and stops for your decision if a blocker is left after the first milestone fix. Run the same command again to resume. If it stopped with a question, use the command it prints and add your answer: `run` passes your words on to the task or fix that asked. Limits you add, as in `/milestone-tasks run m1, don't push anything today`, go to every subagent and win over the Finish rule. If the next step needs what you ruled out, such as the merge of a pull request, the run stops there. It needs an agent that can launch isolated subagents (such as Claude Code, Codex, Antigravity, OpenCode, or another subagent-capable client).

6. **Repeat** until every task in `m1` is `done` and reviewed. Then review the milestone as a whole *(open a new session)*:
   ```text
   /milestone-tasks review m1
   ```
   An independent session checks that `m1` meets its goals and that its tasks work together, without editing code, tests or specs. It writes `docs/reviews/m1-review.md` and adds a `Milestone review` row for `m1` to the status table.
   - If it lists `blocker` or `should-fix` findings, run `/milestone-tasks fix m1` in a fresh session. A fixed `blocker` gets a re-review with `/milestone-tasks review m1`.
   - What you decided during the tasks, such as a failing test that you accepted, isn't reported as a finding again. If a fix needs a change outside the tasks' scope, it saves a checkpoint and asks. Answer with `/milestone-tasks fix m1, <answer>`.
   - If a blocker is left after the first milestone fix, you decide: `/milestone-tasks fix m1, fix again: <blocker>`, or `/milestone-tasks fix m1, I accept: <blocker>`. An accepted blocker is recorded and listed in the milestone summary.
   - Once that review settles, the milestone closes: the agent appends a summary to `docs/progress.md`, archives `m1`'s detailed entries to `docs/archive/m1-progress.md`, prunes stale gotchas, and tells you to open a fresh session for `/milestone-tasks plan m2`.

   A milestone with a single task skips this step and closes with its task review. Milestones closed with an earlier version stay closed.

> **Tip:** You don't have to memorize slash commands. The skill also activates on natural requests like *"plan milestone 2 into tasks"*, *"review m1 plan"*, *"review the finished milestone m1"*, *"check milestone status"*, *"start the next task"*, *"work on m1-03"*, *"review m1-01"*, *"fix review findings for m1-02"*, or in any project that already has `docs/progress.md` and `docs/tasks/`.

## Commands & Modes

### Invoking the skill

The command prefix depends on your agent and how the skill is installed:

| Install type | Invocation | Example |
| --- | --- | --- |
| Claude Code, standalone skill | `/milestone-tasks` | `/milestone-tasks next` |
| Claude Code, plugin | `/milestone-tasks:milestone-tasks` | `/milestone-tasks:milestone-tasks next` |
| Codex | `$milestone-tasks` | `$milestone-tasks next` |
| GitHub Copilot (VS Code) | `/milestone-tasks` | `/milestone-tasks next` |

The commands below are written with `/milestone-tasks`; swap in your prefix. With a Claude Code plugin install the namespaced form always works, and the bare `/milestone-tasks` also works unless another command uses that name. The skill prints each kickoff line with the prefix you called it with. In any agent you can also ask in plain language (see the tip above), or paste the [long-form kickoff prompt](#using-without-installing).

### Commands

| Command | Mode | What it does |
| --- | --- | --- |
| `/milestone-tasks init` | **Initialize** | Optional bootstrap for new (greenfield) or existing (brownfield) repos: on existing repos, inspects actual files (`README`, manifests, CI, `AGENTS.md`/`CLAUDE.md`) first without running uninspected commands, seeds **Codebase Patterns & Gotchas** with verified commands/invariants, writes `docs/design.md` and `docs/progress.md`, and stops with `/milestone-tasks plan m1`. |
| `/milestone-tasks plan <milestone>` | **Plan** | Asks about open decisions that would change the tasks, all at once and with recommended answers, and shows the task breakdown for your yes. Then splits the milestone (e.g. `m1`) into dependency-ordered single-session task files (1–3 for focused features, bug-fix batches, or refactors; 4–10 for larger milestones), updates `docs/progress.md`, and stops with the optional plan-review command and kickoff lines. For unattended planning, add `no one can answer questions` to the request: it then plans on its recommended answers and marks each one as an `Assumption:`. If the milestone before it still needs its milestone review or a fix, it stops and prints that command, unless you say to go on. |
| `/milestone-tasks next` | **Execute** | Resumes an `in progress` checkpoint or runs the first `todo` task whose dependencies are all `done`. Like `<task-id>`, it stops before changing anything if the milestone's plan review has an unresolved `blocker`. With no task ready, it prints what is due instead, such as the milestone review. |
| `/milestone-tasks <task-id>` | **Execute** | Runs or resumes a specific task (e.g. `m1-02`) in a fresh session. |
| `/milestone-tasks review <milestone>`, with tasks left to build | **Plan Review** | Optional fresh-context pre-flight check of a planned milestone (e.g. `m1`) against the real repository before execution: checks referenced paths/symbols, coupled scope files, acceptance criteria, dependencies, and design/gotcha alignment without editing code, tests, the design doc, or task specs, and writes severity-ranked findings and a 3-way verdict to `docs/reviews/<milestone>-plan-review.md`. An unresolved `blocker` stops `next`, `<task-id>` and `run` until a later plan review no longer lists it or you accept it by name. |
| `/milestone-tasks review <milestone>`, with every task done and reviewed | **Milestone Review** | Independent review of the finished milestone in a fresh session or subagent: goals work end to end, data and interfaces between tasks agree, nothing duplicated or left over, deferred nits triaged, and the full test and build commands pass. Writes `docs/reviews/<milestone>-review.md`, records the result in the `<milestone>` row of the status table, and closes the milestone when it approves. If a task's review is still open, it names that task instead. A milestone that is already closed is reviewed only if you ask again. |
| `/milestone-tasks review [task-id]` | **Review** | For a task id (e.g. `m1-01`, or bare `review` for the sole row with Review `pending`, which can also be a milestone review): if no review prompt exists yet (or regeneration is requested), generates and saves `docs/reviews/<task-id>-review-prompt.md` and stops. If a review prompt already exists, runs the independent review in a fresh session or subagent without editing code, tests, or task specs, writes `docs/reviews/<task-id>-review.md`, and updates `docs/progress.md` (`approved` or `changes requested`). |
| `/milestone-tasks fix <task-id>` | **Fix** | Takes the saved or pasted review. Addresses `blocker` / `should-fix` findings, re-verifies all acceptance criteria with fresh evidence, updates `docs/progress.md`, then commits code and handoff together. For an external review run outside the skill, a clean `approve` (no `blocker` or `should-fix` findings) is recorded as Review `approved` with a dated log entry and no code changes. |
| `/milestone-tasks fix <milestone>` | **Fix** | Fixes all findings of the milestone review in one session, and closes the milestone if no blocker had to be fixed. A fixed `blocker` gets a re-review of that fix. After the first milestone fix, it asks before fixing another blocker: name the blocker to fix again or to accept. |
| `/milestone-tasks run <milestone>` | **Run** | Works through every task, review and fix of a planned milestone, then the milestone review and its fixes, each in a fresh subagent (in subagent-capable clients such as Claude Code, Codex, Antigravity, or OpenCode), with optional [role routing](#role-routing-optional). Doesn't start if tasks are left to build and the plan review has an unresolved `blocker`. Stops for blocked tasks, scope or design changes, anything that needs you, failed pushes, merges, or target-branch fast-forwards, unavailable requested models/efforts, and repeated blockers. Stops before deploying or publishing unless you approved that exact step. |
| `/milestone-tasks status`, or `/milestone-tasks` alone | **Status** | Read-only snapshot of milestone progress, blockers, unresolved plan reviews, pending task and milestone reviews, and the next kickoff line. Never trips the fresh-context guard. |

### Reading a review

The [review prompt](skills/milestone-tasks/assets/review-prompt-template.md) defines the scope, the change to inspect and the checks to run. The reviewer leaves source files, tests and task specs untouched. For each acceptance check, **Verification** gives the command and result or marks it `[unverified]` with a reason. **Probes** lists at least three attempts to break the work beyond its acceptance criteria, each with what was tried and what happened, and then says what wasn't checked. A review can still approve with no findings, but it shows how it looked for them. **Findings** groups issues by severity, with a verified file and line, a failure scenario and a suggested fix.

The **Verdict** and the **Review** column in `docs/progress.md` align on whether changes are needed: only a clean review gets `approve` (Review `approved`); should-fix items without blockers get `changes requested` (fixed without a second review); blockers get `approve once the blockers are fixed` (Review `changes requested`, fixed and then re-reviewed).

| Findings | Verdict | Review | Next step |
| --- | --- | --- | --- |
| None or nits only | `approve` | `approved` | Record deferred nits and continue. |
| Should-fix items without blockers | `changes requested` | `changes requested` | Run `fix` and recheck the acceptance criteria (no re-review required). |
| One or more blockers | `approve once the blockers are fixed` | `changes requested` | Run `fix`, then review the fix in a fresh session. |

The milestone review uses the same sections, severities, verdicts and Review values, in the row of the milestone. The plan review uses the same sections, severities and verdicts, but calls the first section **Checks run** and doesn't change the Review column.

After a blocker fix, the new prompt links the prior review, names the blockers and identifies what to retest. The reviewer compares the pre-fix commit with the fix commit and checks for regressions. See the [example prompt](examples/url-shortener/docs/reviews/m1-01-review-prompt.md) and [example report](examples/url-shortener/docs/reviews/m1-01-review.md).

### Role routing (optional)

By default, `/milestone-tasks run` leaves your host's model and reasoning effort unchanged for every subagent. Standalone commands are unchanged.

If you want different settings for writing code versus reviewing it, you can opt into per-role model and/or reasoning-effort routing — including cross-model review on hosts that support per-subagent model selection. In the [historical effort benchmark](docs/effort-benchmark.md), a simple fixed role pairing (**Medium** effort for implementation, **Extra High** effort for review: 10/14 implementations passed, 28/43 historical findings recovered, 78.6 summed minutes) outperformed dynamic per-task predictions (10/14, 27/43, 98.8 min), High for both roles (24/43, 89.4 min), and Extra High for both roles (9/14, 28/43, 119.7 min).

Opt in either per project or per run:

- **Per project:** Add an optional `**Role settings:**` line near the top of `docs/progress.md` (next to `**Finish rule:**`):

  ```markdown
  **Role settings:** task/fix: effort=medium; review: effort=xhigh
  ```

  Or pair different models across roles (where supported by your host):

  ```markdown
  **Role settings:** task/fix: model=<impl-model>, effort=medium; review: model=<review-model>, effort=high
  ```

- **Per run:** Specify role settings directly in your prompt (which overrides `docs/progress.md` for that run):

  ```text
  Use milestone-tasks to run m1 with medium effort for tasks/fixes and extra high for review.
  ```

See the [role-routing rules](skills/milestone-tasks/references/role-routing.md) for precedence and safety guarantees: only the user sets or changes `**Role settings:**`; settings found in an untrusted branch, fork, or clone are ignored; unconfigured roles stay at host defaults; and if an explicitly requested model or effort is unsupported or unavailable on your host, the conductor stops and reports instead of silently falling back.

### Key Guardrails Built Into the Skill

- **Fresh-context guard:** Mode 2 refuses to start if the current session already worked another task or substantial unrelated work, printing the kickoff line for a clean session instead. Mode 3 never self-reviews in the session that implemented or fixed the task, planned the milestone, built any part of it (for the milestone review), or worked on something else: it hands the review to a fresh subagent that gets none of the conversation, or, if the agent can't start one, refuses and prints the review command for a clean session.
- **Pinned `Codebase Patterns & Gotchas`:** Durable invariants, build/test commands, and traps are promoted to the top of `docs/progress.md` right below the status table, so fresh sessions never miss an invariant discovered ten tasks ago.
- **Milestone review before closing:** Each task review stays inside one task, so nobody would see that two approved tasks don't fit together. A milestone of two or more tasks therefore closes only after a separate session has checked it as a whole. `run`, `next`, `plan` and `status` point to that review when it's due, and only you can accept a blocker it leaves open.
- **Milestone-boundary archiving & gotcha pruning:** Active milestone entries stay in `docs/progress.md`, while each finished milestone's detailed dated entries move to `docs/archive/m<N>-progress.md` (linked from the milestone summary) and stale or superseded bullets in **Codebase Patterns & Gotchas** are pruned (aiming for <= 20 concise active invariants).
- **Verification with fresh evidence:** Acceptance criteria can only be marked passed after running commands *after the final edit* and quoting the actual observed output. A task or fix that changes behavior starts with a test that fails for the expected reason, and the log quotes that run and the passing one. Docs, configuration, refactors that keep behavior, and projects without a test runner are exempt, and the log says which exemption applies. Before the work counts as done, the project's full test command runs, not only the tests the spec names (if it can't run whole, the log marks the rest as `[unverified]`), and every failure is reported by name, including ones that were already there. If only a change outside the task's scope would fix a failure, the session saves a checkpoint that names the test and asks you, and the task file records your answer (for a milestone fix, the log does). A fix session can't dismiss a `blocker` that it thinks is wrong: the re-review decides.
- **Committed plans:** Planning commits the task files, so a new clone or worktree can start any task.
- **One finish rule per project:** A `**Finish rule:**` line at the top of `docs/progress.md` says whether finished work is only committed, or also pushed, opened as a pull request, or merged. Rules in your `CLAUDE.md` or `AGENTS.md` win. The default is commit only. Fixes for `should-fix` findings are merged without a second review; only a fixed `blocker` gets one. If the rule opens a pull request per task, the milestone review, its fixes and the closeout share one pull request from the branch `m<N>-review`. If it can't be merged yet, for example because checks are still running, `/milestone-tasks review m<N>` tries again later. If pushing to a branch deploys it, say in the rule whether you approve that.
- **Mid-task checkpointing:** If a task hits context limits or an external blocker halfway through, the agent keeps status `in progress` (or `blocked`), writes a checkpoint note to `docs/progress.md`, commits it with the work so far (if allowed), and hands off cleanly to a fresh session.
- **Independent, zero-context code review:** Every review prompt includes the exact diff command, required reading, copied acceptance criteria, quoted design constraints, a standard security/correctness/scope checklist, and a clear verdict format (`approve`, `changes requested`, or `approve once the blockers are fixed`). Task, plan and milestone reviewers start from the assumption that the work misses its goal, treat ticked criteria and progress entries as claims, and record at least three attempts to break it. Every finding still needs a verified file and line and a real failure scenario, so reviewers don't add weak ones to look thorough. A reviewer doesn't record its verdict before the report has its **Probes** section, and `run` stops if a review was recorded without one. Running `/milestone-tasks review` saves `docs/reviews/<task-id>-review.md` and updates `docs/progress.md` without editing source code, tests, or task specs.

## Files Created in Your Project

```text
your-project/
└── docs/
    ├── design.md                        # Optional: architectural decisions & constraints (never duplicated)
    ├── progress.md                      # Status table + pinned Codebase Patterns & Gotchas + active log & summaries
    ├── archive/
    │   └── m1-progress.md               # Archived detailed log entries for completed milestones
    ├── tasks/
    │   ├── m1-01-project-scaffold.md    # One self-contained spec per task
    │   ├── m1-02-catalog-extractor.md
    │   └── ...
    └── reviews/
        ├── m1-plan-review.md            # Optional pre-execution milestone plan review findings & verdict
        ├── m1-review.md                 # Review of the finished milestone (written by review, read by fix)
        ├── m1-01-review-prompt.md       # Saved zero-context reviewer prompt
        ├── m1-01-review.md              # Saved reviewer findings & verdict (written by review, read by fix)
        └── ...
```

If your project already uses its own conventions (such as another docs folder or a `TASKS.md` file), the skill adopts them instead and notes the convention once.

## Worked Example & Starter Templates

The [Shorty example](examples/url-shortener/docs/) shows the handoff from planning through one approved task. The source paths, commit IDs and test output illustrate a fictional project.

- [Design doc (`design.md`)](examples/url-shortener/docs/design.md)
- [Progress log with pinned gotchas (`progress.md`)](examples/url-shortener/docs/progress.md)
- [Completed task spec (`m1-01-storage-and-shortener.md`)](examples/url-shortener/docs/tasks/m1-01-storage-and-shortener.md)
- Upcoming dependent tasks: [`m1-02-http-api-endpoints.md`](examples/url-shortener/docs/tasks/m1-02-http-api-endpoints.md), [`m1-03-integration-tests-and-cli.md`](examples/url-shortener/docs/tasks/m1-03-integration-tests-and-cli.md)
- [Generated zero-context reviewer prompt (`m1-01-review-prompt.md`)](examples/url-shortener/docs/reviews/m1-01-review-prompt.md)
- [Example independent review output (`m1-01-review.md`)](examples/url-shortener/docs/reviews/m1-01-review.md)

The canonical templates used by the skill are bundled under [`skills/milestone-tasks/assets/`](skills/milestone-tasks/assets/):
- [`design-template.md`](skills/milestone-tasks/assets/design-template.md)
- [`task-template.md`](skills/milestone-tasks/assets/task-template.md)
- [`progress-template.md`](skills/milestone-tasks/assets/progress-template.md)
- [`review-prompt-template.md`](skills/milestone-tasks/assets/review-prompt-template.md)

<details>
<summary><strong>Optional: Running fresh single-task sessions from the terminal</strong></summary>

If you use a CLI coding agent, each task can be kicked off in a guaranteed fresh context window with a single command:

```bash
# Claude Code (with a plugin install you can also use /milestone-tasks:milestone-tasks next)
claude -p "/milestone-tasks next"

# Codex CLI (Codex picks the skill from a plain-language request)
codex exec "Use the milestone-tasks skill to start the next task."

# Then run the independent review in another fresh session:
claude -p "/milestone-tasks review m1-01"

# Or, without the skill installed, pipe the saved review prompt via stdin:
claude -p "Follow the review instructions provided on stdin." < docs/reviews/m1-01-review-prompt.md > docs/reviews/m1-01-review.md
```

</details>

## Repository Structure

```text
.
├── README.md
├── CHANGELOG.md                             # Version history
├── LICENSE
├── SECURITY.md                              # Vulnerability reporting & security model
├── plugin.json                              # Agent Plugins 1.0 manifest (VS Code / Copilot)
├── .claude-plugin/
│   ├── icon.png                             # Claude Code directory icon
│   ├── marketplace.json                     # Claude Code marketplace entry
│   └── plugin.json                          # Claude Code plugin manifest
├── .github/
│   └── workflows/
│       └── validate.yml                     # CI check for manifests, frontmatter, links, and unit tests
├── docs/                                    # Project history and benchmark results
├── evals/                                   # Local behavioral eval harness (--dry-run + live CLI runs)
├── tests/                                   # Validator and eval dry-run unit tests
├── scripts/
│   └── validate.py                          # Zero-dependency validation script
├── examples/
│   └── url-shortener/                       # Worked handoff and review
└── skills/
    └── milestone-tasks/
        ├── SKILL.md                         # Shared rules and a table of modes, loaded on every use
        ├── references/                      # On-demand mode instructions and helpers, read only when needed
        └── assets/                          # Starter templates (progressive disclosure)
```

### Validating changes locally

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

CI runs both commands on Python 3.12. Two optional parser comparisons run when PyYAML is installed.

- **Local behavioral evals:** `python3 evals/run_evals.py --dry-run` builds isolated temporary Git repos and verifies fixture preconditions and assertion helpers with zero LLM or network calls (also exercised by `tests/test_validate.py`). Before a release, run live behavioral evals locally with `python3 evals/run_evals.py --agent claude` or `python3 evals/run_evals.py --agent codex` — see [`evals/README.md`](evals/README.md) for scenarios and options.

## License

MIT — see [LICENSE](LICENSE) for details.
