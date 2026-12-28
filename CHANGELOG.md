# Changelog

All notable changes to `milestone-tasks` are listed here, newest first. Versions follow [Semantic Versioning](https://semver.org/); the version is the one in [plugin.json](plugin.json). `scripts/validate.py` checks that this file has a heading for that version.

Versions before 1.2.0 were never tagged. Their dates are those of the commits that set the version.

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
