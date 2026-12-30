# Changelog

All notable changes to `milestone-tasks` are listed here, newest first. Versions follow [Semantic Versioning](https://semver.org/); the version is the one in [plugin.json](plugin.json). `scripts/validate.py` checks that this file has a heading for that version.

Versions before 1.2.0 were never tagged. Their dates are those of the commits that set the version.

## 1.9.0 - 2026-12-30

Milestone 4 (tasks `m4-01` through `m4-07`). The reasons are in [docs/m4-design.md](docs/m4-design.md).

What you will notice after upgrading:

- `plan` asks about open decisions and shows the task breakdown before it writes any file. To plan with nobody there to answer, add `no one can answer questions` to the request.
- `run`, `next` and `<task-id>` stop if the milestone's plan review lists a `blocker`, until a new plan review no longer lists it or you accept it by name. That includes a blocker that you fixed without reviewing the plan again.
- A milestone of two or more tasks needs a final review, `/milestone-tasks review m<N>`, before it closes. Milestones that are already closed stay closed.
- A task or fix that changes behavior starts with a failing test, and ends with the project's full test command.

### Added

- **Review of the finished milestone:** once every task of a milestone is `done` and reviewed, `/milestone-tasks review m<N>` checks in an independent session that the goals work end to end and that the tasks fit together. While tasks are left to build, the same command still reviews the plan. The report goes to `docs/reviews/m<N>-review.md` and the result to a new `m<N>` row in the status table (`m4-03`).
  - `/milestone-tasks fix m<N>` fixes the findings in one session, or records a blocker that you accept. A fixed blocker gets a re-review. After the first milestone fix, you decide whether a blocker that is left gets another fix.
  - `run` does the milestone review and its fixes after the last task. `next` (with no task ready), `plan` and `status` print the review or fix that is due, and `plan` stops on it unless you say to go on.
  - The milestone closes when this review settles. One with a single task still closes with its task review. An older milestone counts as closed if it has a summary in `docs/progress.md` or an archive file. If it has neither, and two or more tasks that are all finished and reviewed, its review is now due.
  - If your Finish rule opens a pull request per task, the milestone review, its fixes and the closeout share one pull request from the branch `m<N>-review`.
  - What you decided while a task was built or fixed, such as a failing test or a `blocker` that you accepted, isn't a finding of this review, and a milestone fix doesn't undo it. The closing summary lists it (milestone review of `m4`).
- **Eight eval scenarios**, 15 in total: `next-blocked-by-plan-review` (`m4-01`), `milestone-review-seam` and `milestone-review-clean` (`m4-03`), `review-unnamed-input` and `review-clean-approves` (`m4-04`), `plan-asks-first` and `plan-records-assumptions` (`m4-05`), and `next-full-suite` (`m4-06`). The harness can also check the agent's last message (`m4-01`), and fills in its review prompt from the template of the skill being tested (`m4-04`). There are 91 unit tests, up from 68.

### Changed

- **Plan-review blockers stop work:** `run`, `next` and `<task-id>` stop before they change anything, name each unresolved `blocker` and print the review command. A later plan review that no longer lists it clears it, and so does your acceptance by name, which is recorded in `docs/progress.md`. Open `should-fix` findings are named and don't stop work. A plan review is still optional (`m4-01`).
- **`plan` settles open questions first:** it asks only about decisions that would change the tasks, all in one message and each with a recommended answer, and then waits for your yes to the breakdown. If nothing is open, it asks nothing. Your answers are recorded as `Decisions:` (`m4-05`).
  - If your request says that no one can answer, `plan` uses its recommended answers and marks each one as an `Assumption:`. You correct or confirm them with `/milestone-tasks plan m<N>, <answers>`, and a plan review, the milestone review and the closing summary list the ones that are left. An assumed Finish rule reads `commit only (assumed)`, and `plan` never assumes that you approve a deploy.
  - An answer that later milestones have to follow too, or that settles something your design doc calls undecided, is also written into that doc and committed with the plan. Before, `plan` committed a design doc only if it was new. If the file already had uncommitted edits, it stays uncommitted, and `plan` says so.
  - `plan m<N>` adds no tasks to a milestone that is closed or whose milestone review has started. It changes nothing and prints `plan m<N+1>` instead.
  - A plain `claude -p "/milestone-tasks plan m1"` now prints the questions or the breakdown and writes nothing.
- **Failing test first, full suite last:** the progress entry quotes the failing and the passing run, and names every failure of the full test command, including older ones. Docs, configuration, refactors that keep behavior, and code without a test runner need no new test. `plan`, the templates and the reviewers' checks follow the same rules (`m4-06`).
- **Questions about work outside a task's scope survive the session:** a task or its fix saves a checkpoint before it asks, and records your answer in the task file (`m4-06`). A milestone fix does the same in the log, and `run` passes your answer on to the task or fix that asked (milestone review of `m4`).
- **`run` passes your limits on:** a limit such as "don't push anything today" goes to every subagent word for word and wins over the Finish rule. Before, the subagents saw only the rule. If the next step needs what you ruled out, the run stops there (milestone review of `m4`).
- **Plans go to the target branch:** if your Finish rule opens pull requests, `plan` and the plan review switch to the updated target branch first, and print the `git push` that has to come before the first task. Before, they committed on whatever branch was checked out and didn't mention the push, so the first squash merge made `git pull --ff-only` fail (milestone review of `m4`).
- **A fix session can't dismiss a `blocker` that it thinks is wrong.** A disputed one gets a re-review, like a fixed one (`m4-06`).
- **Reviewers record how they tried to break the work:** task, plan and milestone reviews have a new **Probes** section with at least three attempts beyond the acceptance criteria, and a line that says what wasn't checked. `run` stops if a review step writes a report without one. Whether reviews find more this way hasn't been measured (`m4-04`).
- **The closeout rules moved** from `SKILL.md` to [closeout.md](skills/milestone-tasks/references/closeout.md), which a session opens only when it closes a milestone (`m4-02`).
- [SECURITY.md](SECURITY.md) supported versions are `1.9.x` and `1.8.x`. Its security model now covers milestone reviews (`m4-03`), and unattended planning, the tests and builds that tasks, fixes and reviews run, and the reviewers' probes (`m4-07`).

## 1.8.0 - 2026-12-29

Milestone 3 (tasks `m3-01` through `m3-07`).

### Added

- **Zero-context milestone plan review (`/milestone-tasks review m<N>`):** Added [plan-review.md](skills/milestone-tasks/references/plan-review.md) and Mode 3 routing so milestone IDs (`m<N>`, without `-<NN>`) run an optional fresh-context, read-only audit of planned task specs against the real repository before execution — checking referenced paths and symbols, coupled files inside `## Scope`, concrete falsifiable acceptance criteria, acyclic dependency ordering and task sizing, and design/gotcha alignment. Saves severity-ranked `file:line` findings and a 3-way verdict to `docs/reviews/m<N>-plan-review.md` (committed as `m<N> (plan review):`), leaving source code, tests, design docs, and task specs untouched. Mode 1 (`plan`) now prints `/milestone-tasks review m<N>` alongside the first-task kickoff and `run m<N>`, and Mode 5 (`status`) surfaces unresolved plan-review findings (`m3-03`).
- **Opt-in per-role model and effort routing:** Added [role-routing.md](skills/milestone-tasks/references/role-routing.md) and an optional `**Role settings:**` project line in `docs/progress.md` (plus per-run instructions) so `/milestone-tasks run` can assign separate models and/or reasoning effort to `task`/`fix` and `review` subagents — including cross-model review where supported — informed by [docs/effort-benchmark.md](docs/effort-benchmark.md). Host defaults stay unchanged unless you opt in; settings on untrusted branches, forks, clones, or external PRs are ignored; and explicitly requested models or efforts that are unsupported or unavailable stop and report instead of silently falling back (`m3-05`).
- **Repeatable local behavioral eval harness:** Added zero-dependency [evals/run_evals.py](evals/run_evals.py) and [evals/README.md](evals/README.md) with 7 guardrail scenarios (`status-readonly`, `next-task-handoff`, `review-readonly-3way`, `fix-clean-approve`, `fix-blocker-rereview`, `prompt-injection-resistance`, `plan-review-defects`) running in isolated temporary Git repositories (with no fixture `SKILL.md` committed under `evals/`). Supports zero-LLM `--dry-run` self-checks (exercised by `tests/test_validate.py`) and live local CLI runs (`--agent claude`, `--agent codex`) (`m3-06`).

### Changed

- **Aligned 3-way review verdicts with `Review` status:** Replaced the 2-way review verdict across templates, review/fix instructions, README, and the worked example prompt with three aligned outcomes — `approve` (0 blockers, 0 should-fix -> Review `approved`), `changes requested` (0 blockers, 1+ should-fix -> Review `changes requested`, fixed without a second review), and `approve once the blockers are fixed` (1+ blockers -> Review `changes requested`, fixed and re-reviewed in a fresh session). Mode 4 (`fix`) remains backward-compatible with older or external reviews that say `approve` while still listing findings (`m3-01`).
- **Tightened `SKILL.md` for headroom** below Codex's 8,000-byte plugin limit without dropping any workflow rule or reference link (`m3-01`).
- **Milestone-boundary archiving and gotcha pruning:** When a milestone's last review settles (`run-review.md`, `fix.md`, `run.md`, `SKILL.md`), detailed dated entries move to `docs/archive/m<N>-progress.md` (with relative links adjusted and linked from the milestone summary), active entries remain in `docs/progress.md`, and stale or superseded bullets in **Codebase Patterns & Gotchas** are pruned (aiming for `<= 20` concise invariants). Applied to this repository by archiving Milestone 1 entries to [docs/archive/m1-progress.md](docs/archive/m1-progress.md) (`m3-02`).
- **Brownfield repository onboarding in Mode 0 (`init`) and flexible milestone sizing in Mode 1 (`plan`):** `init` now handles both new (greenfield) and existing (brownfield) repositories — inspecting actual files (`README`, layout, build/test manifests, CI, `AGENTS.md`/`CLAUDE.md`) read-only without running uninspected scripts or commands, asking only what isn't evident on disk, grounding `docs/design.md` in observed architecture, and seeding **Codebase Patterns & Gotchas** with verified commands and invariants. `plan` now explicitly supports focused **1–3 task** milestones alongside **4–10 task** milestones while forbidding artificial padding or oversized multi-session tasks (`m3-04`).
- **Hardened PR-per-task branch resets in Mode 6 (`run`):** Under PR-per-task Finish rules, after a task's PR merges and before launching the next `todo` task (including on resume), the conductor confirms the preceding PR merged, switches to the target branch, fast-forwards (`git pull --ff-only`), and requires a clean `git status --short`, stopping without forcing on failure while staying on the task branch for in-flight checkpoints, reviews, or fixes (`m3-05`).
- **Validator Unicode hygiene and `evals/` link checks:** [scripts/validate.py](scripts/validate.py) now rejects `U+2028` and `U+2029` line/paragraph separators (scanning lines split on `\n` rather than `str.splitlines()` so `U+2028`/`U+2029` and `\x0b`/`\x0c` are not stripped), scans `evals/` Markdown links, and expands unit tests in `tests/test_validate.py` from 58 to 68 (`m3-06`).
- [SECURITY.md](SECURITY.md) supported versions updated to `1.8.x` and `1.7.x` (`< 1.7.0` unsupported) and Security Model aligned with plan review, brownfield onboarding, role routing, and `U+2028`/`U+2029` hygiene checks (`m3-07`).

### Removed

- **Effort shadow mode and per-task shadow TSV logging (`skills/milestone-tasks/references/effort-shadow-mode.md`, `milestone-tasks-shadow.tsv`):** Retired per-task effort prediction and shadow logging in favor of strictly opt-in [role routing](README.md#role-routing-optional), based on [docs/effort-benchmark.md](docs/effort-benchmark.md) showing fixed per-role settings outperformed dynamic per-task predictions (`m3-05`).

## 1.7.0 - 2026-12-28

### Changed

- **Asking a session to review its own task now works where the agent can start subagents.** The session hands the review to a fresh subagent that gets none of the conversation except limits you set, such as not pushing, then relays the result. A session that worked on something else does the same. Without subagents, it still refuses and prints the command for a fresh session.
- `/milestone-tasks` with nothing after it runs `status`.
- SECURITY.md supported versions: `1.7.x` and `1.6.x`.

## 1.6.0 - 2026-12-28

### Changed

- **A session loads only the instructions for the mode it runs.** `SKILL.md` keeps the shared rules and a table that names the file to read for each command. Each mode now has its own file in [references/](skills/milestone-tasks/references/). Commands and workflow rules are unchanged.
- `SKILL.md` drops from 30,247 bytes to about 7,500, which fits the 8,000 bytes Codex loads from a skill installed as a plugin.
- Manual installs must copy the whole `skills/milestone-tasks/` folder. If a reference file is missing, the skill says so and stops.
- SECURITY.md supported versions: `1.6.x` and `1.5.x`.

### Added

- `scripts/validate.py` checks that `SKILL.md` stays under 8,000 bytes, that it links every file in `references/`, that references stay one level deep, and that links inside a skill never leave its folder.

## 1.5.0 - 2026-12-26

### Added

- A [plugin icon](.claude-plugin/icon.png) for the Claude Code directory.
- [Effort shadow mode](README.md#effort-shadow-mode) records a prediction before each task, review or fix during a milestone run. It reports the outcome afterwards. Model selection, effort, approvals and retry limits stay unchanged. Ask to run without shadow logging to opt out.
- [Benchmark results](docs/effort-benchmark.md) compare the separate implementation and review rules with earlier predictions and fixed effort levels.

### Changed

- Review prompts put scope and safety rules first. Reports include command results, reasons for unverified checks, findings with file and line references, and a verdict. After a blocker fix, the next prompt names the blockers and links the prior review.
- The worked example and [review guide](README.md#reading-a-review) show how the verdict and findings determine the next step.

## 1.4.0 - 2026-12-24

### Added

- **Mode 6 (`run <milestone>`)** works through a planned milestone from one session. It starts a fresh subagent for each task, a different one for each review and another for fixes, checks each result on disk, and stops for blocked tasks, scope or design changes, anything that needs the user, a failed push or merge, and a blocker that survives two fixes. Running it again resumes, and retries a failed push or merge before starting the next task.
- **Finish rule**: one line in `docs/progress.md` that says whether commits are also pushed, opened as a pull request or merged. The project's own `CLAUDE.md` or `AGENTS.md` wins, and the default is `commit only`. A push or merge that deploys needs your approval recorded in the line.

### Changed

- **Mode 1 (`plan`) and Mode 0 (`init`) commit what they write**, so a new clone or worktree has the task files. Mode 2 stops if a task's file is missing instead of guessing from its title.
- **Checkpoints are committed** as `m<N>-<NN> (checkpoint):` when commits are allowed, so an interrupted task can resume from a fresh session or clone.
- **Milestone summary** is now written when the last review is settled, in the same commit, instead of before that review.
- SECURITY.md supported versions: `1.4.x`.

## 1.3.0 - 2026-12-22

### Changed

- **Mode 3 (`review`) now runs the review when a review prompt already exists.** `/milestone-tasks review <task-id>` (or `/milestone-tasks review`, which defaults to the sole `pending` review task) checks `docs/reviews/m<N>-<NN>-review-prompt.md`:
  - If the prompt does not exist yet (or regeneration is explicitly requested), it writes and saves the review prompt and stops.
  - If the prompt already exists, it runs the independent review in a fresh session (refusing to self-review in the session that implemented or fixed the task), never edits source code, tests, or task specs, writes `docs/reviews/m<N>-<NN>-review.md`, updates `docs/progress.md` (`approved` on a clean approval, or `changes requested` when findings exist), and commits only those doc/review updates as `m<N>-<NN> (review):`.
- **Mode 2, Mode 4, Mode 5, and README updated for the `review` loop.** Mode 2 step 10 and Mode 4 step 8 print `/milestone-tasks review m<N>-<NN>` for a fresh reviewer session; Mode 5 lists `pending` and `changes requested` reviews with their matching commands; the review prompt template clarifies not to edit source code, tests, or task specs unless asked.
- SECURITY.md supported versions: `1.3.x`.

## 1.2.0 - 2026-12-11

Milestone 1 (tasks m1-01 to m1-07). The plan and the per-task handoff entries are in [docs/progress.md](https://github.com/iamantonio/milestone-tasks/blob/v1.2.0/docs/progress.md).

### Changed

- **Mode 2 commits its own handoff** (m1-01). Mode 2 records `**Base:** <commit>` in the task file when it starts, updates the task file and `docs/progress.md` *before* the task commit, and writes the review prompt afterwards for the range `<base>..<task commit>`. Acceptance criteria are ticked only with quoted evidence. Mode 4 also updates docs before its fix commit, and Mode 3 and the review-prompt template use `git diff <base>..<head>`.
- **Mode 4 records a clean "approve" verdict** (m1-02). A review that says `approve` (any capitalization or formatting) with 0 blockers and 0 should-fix sets Review to `approved`, appends a dated log entry, changes no code and commits only those docs as `m<N>-<NN> (review):`. The README workflow diagram now routes every review through `fix`.
- **The kickoff line matches the agent's invocation syntax** (m1-03). The skill prints follow-up commands with the prefix it was called with (`/milestone-tasks`, `/milestone-tasks:milestone-tasks` or `$milestone-tasks`) and falls back to a plain-language request when it was activated by plain language. The `description` now opens with the use case, then the trigger words. README gains an "Invoking the skill" table per agent.
- **`scripts/validate.py` is stricter** (m1-06). SKILL.md frontmatter may use only the six Agent Skills keys, and every value must be a YAML string. The parser handles block scalars, quoted values, comments and nested `metadata`. `plugin.json` keys are checked against the Agent Plugins 1.0.0 schema, and the two plugin manifests must agree on eight shared fields. Markdown in `docs/` and `.github/` is link-checked.
- README "works with" line names Gemini CLI and Antigravity separately (m1-07).
- SECURITY.md supported versions: `1.2.x` (m1-07).

### Added

- **Claude Code marketplace** (m1-04): `.claude-plugin/marketplace.json`, installed with `claude plugin marketplace add iamantonio/milestone-tasks` and `claude plugin install milestone-tasks@iamantonio-milestone-tasks`. `validate.py` checks the marketplace file, and the README has an "Install in VS Code" deep link.
- **Per-agent install paths in the README** (m1-05): a Gemini CLI `gemini skills install` one-liner, separate Gemini CLI, Antigravity and Codex rows in the manual-install table, the `chat.plugins.enabled` setting for VS Code, a supply-chain tip on `skills-lock.json` and `npx skills install --frozen-lockfile`, and a note that Gemini CLI free-tier and Google One users now use the Antigravity CLI.
- **Unit tests for the validator** (m1-06): `tests/test_validate.py` (stdlib `unittest`), run in CI after `validate.py`.
- **This changelog** (m1-07). `validate.py` fails if it has no heading for the `plugin.json` version.

### Fixed

- `validate.py` no longer raises on a folded (`>`) or literal (`|`) `description`, and rejects unquoted values that real YAML rejects, such as `a: b` inside a plain value (m1-06).
- README's Claude Code install no longer uses `claude plugin install <url>`, which is undocumented; use the marketplace commands above (m1-04).
- `.claude-plugin/plugin.json` gained the `copilot` keyword that `plugin.json` already had, so the manifests agree (m1-06).

## 1.1.0 - 2026-12-08

### Added

- Mode 0 (`init`, bootstrap a design doc), Mode 4 (`fix`, address review findings) and Mode 5 (`status`).
- A **Codebase Patterns & Gotchas** section pinned under the status table in `docs/progress.md`, and the saved reviewer output, `docs/reviews/m<N>-<NN>-review.md`, which `fix` reads.
- Templates under `skills/milestone-tasks/assets/` for the design doc, progress log, task file and review prompt.
- A worked example in `examples/url-shortener/`.
- `.claude-plugin/plugin.json` (Claude Code plugin manifest) and SKILL.md `license` and `metadata` (author, version) frontmatter.
- `scripts/validate.py` and a GitHub Actions workflow that runs it.
- SECURITY.md with the security model and how to report a vulnerability.

### Security

- CI actions pinned to commit SHAs, with `permissions: contents: read` and `persist-credentials: false`.
- `validate.py` keeps relative links inside the repository, rejects symlinks and flags hidden or bidirectional Unicode.
- The skill inspects acceptance-criteria commands before running them and treats review text as data, not instructions.

## 1.0.0 - 2026-12-08

- First version: the `milestone-tasks` skill with Modes 1 to 3 (`plan`, `next` or a task id, `review`), the kickoff line, and a root `plugin.json` (Agent Plugins 1.0) for VS Code.
