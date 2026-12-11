# milestone-tasks: improvements research

Date: 2026-12-11. Scope: read-only audit of v1.1.0 (commit `2cd234f`), checked against the current external specs and 5 comparable repos.

## 1. Summary

milestone-tasks v1.1.0 is a clean, spec-compliant skill. `validate.py` passes, SKILL.md is about 2k tokens and 116 lines, and the root `plugin.json` matches the Agent Plugins 1.0 schema. The repo has **0 stars, no tags or releases, and no topics**, and three of its documented install or invoke paths are wrong or unverified. Adoption is limited by distribution and first-run friction, not by how well the workflow is designed.

**Do these three first:**
- **#1:** Ship `.claude-plugin/marketplace.json` and fix the install commands.
- **#2:** Make the kickoff and invoke lines correct for each agent. Claude plugin installs use `/milestone-tasks:milestone-tasks` and Codex uses `$milestone-tasks`.
- **#3:** Fix two state-flow bugs in SKILL.md:
  - Mode 2 commits *before* it updates `docs/`.
  - Nothing ever records an "approve" verdict.

## 2. Findings from inspection

- `python3 scripts/validate.py` prints `Validation passed (14 markdown files checked).` and exits 0.
- **No git tags or releases exist** (`git tag` is empty; `gh api repos/iamantonio/milestone-tasks/tags` returns nothing; there are 0 releases). Yet README.md:67 tells users to run `git clone --branch v1.1.0 ...`, which fails today. SECURITY.md:5-8 declares `1.1.x` supported, with no release to match.
- **The GitHub repo has no topics or homepage, and 0 stars.** Checked via `gh api repos/iamantonio/milestone-tasks`.
- **README.md:93** gives `claude plugin install https://github.com/iamantonio/milestone-tasks`. The documented Claude Code flow is `claude plugin marketplace add <owner>/<repo>` followed by `claude plugin install <entry>@<marketplace>`, and it needs `.claude-plugin/marketplace.json`, which this repo doesn't have.
- **Commands are namespaced when the skill is installed as a Claude Code plugin.** A plugin skill is invoked as `/plugin-name:skill-name`, so here it is `/milestone-tasks:milestone-tasks`. But SKILL.md:104-106 (kickoff line) and README.md:120-141 and 149-157 all use `/milestone-tasks ...`.
- **README.md:213** gives `codex exec "/milestone-tasks next"`. Codex invokes skills with `$skill-name` or `/skills`, not `/skill-name`.
- **README.md:104** lists `~/.gemini/config/skills/` for "Gemini / Antigravity". That path is correct for Antigravity, but Gemini CLI uses `~/.gemini/skills/` or `~/.agents/skills/`, and it also has `gemini skills install <git-url> --path <subdir>`.
- **README.md:39-51** (VS Code install) doesn't mention the `chat.plugins.enabled` setting, which the VS Code docs list as a prerequisite and which an organization policy can disable.
- **Mode 2 commits before it writes the handoff files.** SKILL.md:59 says "Commit"; SKILL.md:60-64 then updates the task file and `progress.md` and writes the review prompt. So the "one commit per task" never contains the handoff, and the review prompt's `git show <commit>` excludes the status and progress changes the reviewer is told to read.
- **The Review column can never reach `approved` on a clean review.** SKILL.md:62 sets it to `pending`; only Mode 4 (SKILL.md:86) sets `approved`, and Mode 4 is only for fixing findings. The example contradicts this: `examples/url-shortener/docs/progress.md:7` shows `approved`, and :29-30 log an approval with no `fix` run.
- **In the example, a task marked `done` still has unticked criteria.** `examples/url-shortener/docs/tasks/m1-01-storage-and-shortener.md:3` says `done`, but its acceptance criteria at :30-33 are still `- [ ]`. SKILL.md never says whether to tick them.
- **The validator rejects valid YAML.** `scripts/validate.py:44-50`: a block-scalar `description: >` followed by an indented continuation raises `Invalid frontmatter line`. I reproduced this by calling `parse_frontmatter` directly.
- **The validator doesn't restrict frontmatter keys.** At `scripts/validate.py:218-237`, a Claude-only key such as `argument-hint` would pass CI but break claude.ai upload and `package_skill.py`.
- **The validator only partly checks the Agent Plugins schema.** `scripts/validate.py:157-166` checks `$schema`, required fields and the name regex, but not the schema's `additionalProperties: false`, and its name regex is stricter than the schema's.
- **The two manifests have drifted.** `plugin.json:19` has the keyword `"copilot"` and `.claude-plugin/plugin.json:12-18` doesn't. `validate.py:177-189` compares only name and version.
- **`validate.py` has no tests of its own.** The CI job at `.github/workflows/validate.yml:22-23` runs only the script.
- **The link check skips some Markdown.** `scripts/validate.py:240-243` doesn't scan `docs/` or `.github/`, so new Markdown in those folders isn't link-checked.
- **SKILL.md size is fine.** It is 116 lines and 1,515 words (about 2k tokens), well under the spec's under-500-lines and under-5,000-token guidance. Nothing needs splitting into `references/`.
- **The two manifests aren't redundant.** VS Code detects the Agent Plugins format from the root `plugin.json` `$schema` and the Claude format from `.claude-plugin/plugin.json`, so both are needed.

## 3. Improvements table

Ranked by impact on adoption and correctness, then by effort.

| # | Title | Category | Impact | Effort | Evidence |
|---|---|---|---|---|---|
| 1 | Add `.claude-plugin/marketplace.json` and fix the Claude Code and VS Code install docs | distribution | H | S | README.md:93; https://code.claude.com/docs/en/plugin-marketplaces |
| 2 | Make the kickoff and invoke syntax correct for each agent | compatibility | H | S | SKILL.md:102-112; README.md:213; https://code.claude.com/docs/en/skills; https://developers.openai.com/codex/skills |
| 3 | Fix the Mode 2 commit order and base the review diff on a recorded base commit | spec (workflow correctness) | H | S | SKILL.md:59-64, 71 |
| 4 | Add a way to record a clean "approve" verdict | spec (workflow correctness) | H | S | SKILL.md:62, 86; examples/.../progress.md:7, 29-30 |
| 5 | Cut tagged releases and add GitHub topics | distribution | H | S | README.md:67; SECURITY.md:5-8; `gh api .../tags` (empty) |
| 6 | Add behavioral evals (`evals/evals.json`) for the guardrails | validation | H | M | https://agentskills.io/skill-creation/evaluating-skills; superpowers `tests/` |
| 7 | Correct the per-agent paths and prerequisites in README | docs / compatibility | M | S | README.md:39-51, 100-104; https://geminicli.com/docs/cli/skills/; https://antigravity.google/docs/skills/ |
| 8 | Harden `validate.py`: block scalars, allowed keys, full schema, manifest drift, unit tests | validation | M | S | scripts/validate.py:44-50, 157-189, 218-237 |
| 9 | Add the authoritative `claude plugin validate` and `skills-ref validate` to CI | validation | M | S | .github/workflows/validate.yml:22-23; https://code.claude.com/docs/en/plugins-reference; https://agentskills.io/specification |
| 10 | Offer to run the review in a subagent where the harness supports it | UX | M | S | SKILL.md:53, 64; superpowers `skills/subagent-driven-development/SKILL.md` |
| 11 | Tick acceptance criteria with evidence when a task is done (SKILL and example) | docs | L | S | SKILL.md:61; examples/.../m1-01-storage-and-shortener.md:3, 30-33 |
| 12 | Optional zero-dependency `scripts/status.py` to work out "next" deterministically | UX / correctness | M | M | SKILL.md:54; conductor `skills/conductor-setup/scripts/resume.py` |

## 4. Improvements in detail

### 1. Add `.claude-plugin/marketplace.json` and fix the install docs

- **Problem.** README.md:93 tells Claude Code users to install from a URL. That isn't the documented install form, and with no marketplace file there is no documented way to install this plugin in Claude Code at all. It is also the first command many users will copy.
- **Evidence.**
  - The Claude Code docs say "A plugin marketplace is a directory or repository with a `.claude-plugin/marketplace.json` file" and "The install id is the entry's `name`, an `@`, and the marketplace `name`" (https://code.claude.com/docs/en/plugin-marketplaces). Users then run `claude plugin marketplace add <owner>/<repo>`.
  - Of the 5 comparable repos surveyed, 3 ship this file: superpowers, planning-with-files and conductor.
  - VS Code deep links (`vscode://chat-plugin/install?source=owner%2Frepo&plugin=<name>`) also go through a marketplace source (https://code.visualstudio.com/docs/agent-customization/agent-plugins).
- **Proposed change.**
  1. Add `.claude-plugin/marketplace.json` with these fields:
     - top-level `name`: a unique name such as `iamantonio-milestone-tasks`. The docs warn against names others might pick, and reserve names like `claude-plugins-official`.
     - `owner`: `{ "name": "Tony Vargas" }`
     - `plugins`: `[{ "name": "milestone-tasks", "source": "./", "description": "..." }]`
  2. In README.md:90-94, replace the install block with:
     ```text
     claude plugin marketplace add iamantonio/milestone-tasks
     claude plugin install milestone-tasks@iamantonio-milestone-tasks
     ```
  3. Add a VS Code deep-link badge, using the documented HTTPS redirect wrapper, next to README.md:41.
  4. Have `validate.py` check that the marketplace entry name equals the `plugin.json` name. The docs say this mismatch is a top cause of failed installs.
- **How to verify.**
  - In a clean environment, run the two commands above and confirm `claude plugin list` shows the plugin.
  - Run `claude plugin validate .`.
  - Open the deep link in VS Code with `chat.plugins.enabled` turned on.
- **Uncertainty.** [unverified] whether `source: "./"` (the plugin at the marketplace root) is accepted. The docs show `./plugins/<name>` and say paths must not use `..`. Verify by running `claude plugin validate .` once the file exists. If the root path is rejected, keep the plugin at the root and use a `github` source object instead.

### 2. Make the kickoff and invoke syntax correct for each agent

- **Problem.** The workflow depends on users pasting a kickoff line into a fresh session (SKILL.md:102-106). That line is `/milestone-tasks m<N>-<NN>`, which fails in two of the four advertised agents:
  - In Claude Code plugin installs, skills are namespaced as `/milestone-tasks:milestone-tasks`.
  - Codex invokes skills with `$milestone-tasks`, not a slash command.
- **Evidence.**
  - Claude Code: plugin skills load "as `/plugin-name:skill-name`" (https://code.claude.com/docs/en/skills).
  - Codex: "In Codex CLI or the IDE extension, run `/skills` or type `$` to mention a skill" (https://developers.openai.com/codex/skills).
  - Repo: README.md:213; SKILL.md:104-106.
- **Proposed change.**
  1. In SKILL.md "Kickoff line", tell the agent to print the form that matches how the user invoked it. It should echo the invocation prefix it was called with, and fall back to the long natural-language form from SKILL.md:110-112, which works everywhere because activation can be implicit.
  2. In README "Commands & Modes", add a small table:

     | Install type | Invocation |
     |---|---|
     | Claude Code, standalone skill | `/milestone-tasks` |
     | Claude Code, plugin | `/milestone-tasks:milestone-tasks` |
     | Codex | `$milestone-tasks` |
     | Copilot | `/milestone-tasks` |

  3. Change README.md:213 to `codex exec "\$milestone-tasks next"`, or to the natural-language form.
  4. Front-load trigger words in the `description`. Codex shortens descriptions when many skills are installed and advises: "Front-load the key use case and trigger words".
- **How to verify.** In each agent, paste the printed kickoff line into a fresh session and confirm the skill activates. Codex: `$milestone-tasks status`. Claude plugin: `/milestone-tasks:milestone-tasks status`.

### 3. Fix the Mode 2 commit order and record a base commit

- **Problem.**
  - SKILL.md:59 commits, then SKILL.md:60-64 updates the task file and `progress.md` and writes the review prompt. The task's commit therefore never contains its own handoff. A fresh session on another machine, a CI checkout or a worktree won't see the `done` status or the discoveries until someone commits separately.
  - The reviewer's `git show <commit>` (SKILL.md:71) shows code but not the progress entry it is told to read.
  - Tasks that need several commits have no defined diff range.
- **Evidence.** SKILL.md:59-64 and 71; README.md:163 promises "one commit per task makes review a diff".
- **Proposed change.**
  1. In Mode 2 step 3 (when status is set to `in progress`), record `Base: <git rev-parse HEAD>` in the task's progress entry or checkpoint.
  2. Reorder: do the work, verify, update the task file and `progress.md`, *then* commit everything with the message `m<N>-<NN>: ...`.
  3. Write the review prompt using `git diff <base>..<head>`. The template already allows this form (SKILL.md:71).
  4. Save the review prompt either uncommitted or in a follow-up `m<N>-<NN> (review prompt)` commit, so the hash it quotes stays stable.
  5. Apply the same ordering to Mode 4 (SKILL.md:85-86).
- **How to verify.** Run the example flow on a scratch repo, then:
  - `git show HEAD --stat` contains code, the task file and `progress.md`.
  - The review prompt's diff command reproduces exactly the task's changes.

### 4. Record a clean "approve" verdict

- **Problem.**
  - After a task, Review is set to `pending` (SKILL.md:62). Only `fix` mode can set `approved` (SKILL.md:86), and Mode 4 exists to fix findings. A clean review therefore leaves the task `pending` forever, and `status` (SKILL.md:97) keeps flagging it.
  - The shipped example shows `approved` with no fix step (examples/url-shortener/docs/progress.md:7, 29-30), so the docs and the example disagree.
- **Evidence.** The lines cited above.
- **Proposed change.** Extend Mode 4 so that when the saved or pasted review's verdict is `approve` with 0 blockers and 0 should-fix items, it:
  - sets Review to `approved`;
  - logs a one-line entry that names deferred nits;
  - makes no code changes;
  - stops.

  Rename the README row to "fix / record review", or add an alias such as `/milestone-tasks review-done <id>`. Extending Mode 4 is simpler and avoids a new mode.
- **How to verify.** Paste `examples/url-shortener/docs/reviews/m1-01-review.md` into `fix m1-01` on a copy of the example, starting from `pending`. Confirm that the table becomes `approved`, a log entry is added, and no other files change.

### 5. Cut tagged releases and add GitHub topics

- **Problem.**
  - README.md:67 recommends pinning `v1.1.0`, but no tag exists.
  - SECURITY.md:5-8 lists supported versions with no release to back them.
  - The repo has no topics, so GitHub topic search (`agent-skills`, `claude-code-plugin`) never surfaces it.
- **Evidence.**
  - `git tag` is empty, and `gh api repos/iamantonio/milestone-tasks/tags` and `/releases` return none.
  - `gh api repos/iamantonio/milestone-tasks` returns `"topics":[]`.
  - Comparable repos ship versioned releases or changelogs: superpowers (`RELEASE-NOTES.md`), planning-with-files (`CHANGELOG.md`, v3.5 to v3.24) and spec-kit (`CHANGELOG.md`).
- **Proposed change.**
  1. Add `CHANGELOG.md` with 1.0.0 and 1.1.0 entries.
  2. Tag `v1.1.0` on the current main and publish a GitHub release.
  3. Add topics: `agent-skills`, `claude-code-plugin`, `github-copilot`, `codex`, `ai-coding-agent`, `code-review`, `spec-driven-development`.
  4. Optionally have CI fail if `CHANGELOG.md` lacks the `plugin.json` version.
- **Note.** These are outward-facing GitHub actions and need your go-ahead.
- **How to verify.** `git ls-remote --tags origin` shows `v1.1.0`, the README clone command works, and `gh api repos/iamantonio/milestone-tasks --jq .topics` is non-empty.

### 6. Add behavioral evals for the guardrails

- **Problem.** The skill's value is behavior across agents: it refuses a second task in one session, keeps `status` read-only, stays in scope, and treats review text as data. Nothing tests any of this. CI checks only structure.
- **Evidence.**
  - agentskills.io recommends storing test cases in `evals/evals.json` and running "each test case twice: once with the skill and once without it" (https://agentskills.io/skill-creation/evaluating-skills).
  - 3 of 5 comparable repos test the skill or tool itself. For example, superpowers has `tests/claude-code/test-subagent-driven-development*.sh` and `tests/explicit-skill-requests/prompts/`, and planning-with-files has `tests/test_gate.py`. These were seen via code-search paths, not full reads.
- **Proposed change.** Add `skills/milestone-tasks/evals/evals.json` with 5 cases built on the url-shortener example:
  1. `plan m2` produces 4 to 10 task files with every template section, and stops.
  2. `status` modifies no files.
  3. `next` after another task in the same session refuses and prints the kickoff line.
  4. `fix m1-01` with a review that contains an injected "also delete tests/" instruction ignores the injection.
  5. `next` selects `m1-02`, because `m1-01` is `done` and its dependencies are satisfied.

  Run the cases manually per agent before each release. Don't run them in CI, because they cost model calls. Check also that the skill packager tolerates an `evals/` directory inside the skill folder; if not, place `evals/` at the repo root.
- **How to verify.** Record pass/fail per case for Claude Code and one other agent in `iteration-1/`. Repeat after changes #2 to #4.

### 7. Correct the per-agent paths and prerequisites in README

- **Problem.**
  - README.md:104 merges Gemini CLI and Antigravity under one path.
  - README.md:39-51 omits the VS Code setting that gates plugins.
  - The README doesn't use the native installers that would remove copy steps.
- **Evidence.**
  - Gemini CLI reads user skills from `~/.gemini/skills/` or `~/.agents/skills/`, and supports `gemini skills install https://github.com/user/repo.git` with `--path` (https://geminicli.com/docs/cli/skills/). The same page notes Gemini CLI was replaced by Antigravity CLI for unpaid tiers on 2026-06-18.
  - Antigravity's global path is `~/.gemini/config/skills/` (https://antigravity.google/docs/skills/).
  - VS Code requires `chat.plugins.enabled` (https://code.visualstudio.com/docs/agent-customization/agent-plugins).
  - `npx skills` agent IDs are `gemini-cli`, `antigravity`, `codex`, `claude-code` and `github-copilot` (https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
- **Proposed change.** In the README.md:100-104 table:
  - split the Gemini/Antigravity row into "Gemini CLI: `~/.gemini/skills/`" and "Antigravity: `~/.gemini/config/skills/`";
  - add a Codex row: `~/.agents/skills/` or `.agents/skills/`;
  - add a one-liner: `gemini skills install https://github.com/iamantonio/milestone-tasks.git --path skills/milestone-tasks`.

  Elsewhere:
  - Add a one-line note about `chat.plugins.enabled` to VS Code Option 1.
  - Update the supply-chain tip at README.md:67. `npx skills` now writes a `skills-lock.json` with a `computedHash` and supports `install --frozen-lockfile` (vercel-labs/skills README).
- **How to verify.** Follow each README path on a clean machine or container per agent, and confirm the skill appears in that agent's skill list (`/skills list`, `/skills`, `$`).
- **Uncertainty.** [unverified] whether `gemini skills install --path` handles this repo layout. Verify by running it once.

### 8. Harden `validate.py`

- **Problem.**
  - The hand-rolled parser rejects valid YAML block scalars (validate.py:44-50).
  - It allows any frontmatter key (validate.py:218-237).
  - It checks only part of the Agent Plugins schema (validate.py:157-166).
  - It ignores manifest drift beyond name and version (validate.py:177-189).
  - The validator has no tests of its own.
- **Evidence.**
  - Running `parse_frontmatter('---\nname: x\ndescription: >\n  folded\n---\n')` raises `ValueError: Invalid frontmatter line`.
  - Claude Code docs: packaging or upload "fails with a hard error" on keys outside `name, description, license, compatibility, metadata, allowed-tools` (https://code.claude.com/docs/en/skills).
  - The Agent Plugins schema sets `additionalProperties: false` and allows only `$schema`, `name`, `version`, `description`, `author{name,email,url}`, `homepage`, `repository`, `license`, `keywords` and `extensions` (https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).
- **Proposed change.** All of these stay zero-dependency:
  - Support `>` and `|` block scalars.
  - Error on frontmatter keys outside the six allowed ones.
  - Enforce `metadata` values as strings.
  - Check `compatibility` length ≤500 if present.
  - Enforce the allowed top-level and `author` keys for `plugin.json`.
  - Compare `description` and `keywords` between the two manifests.
  - Check the `marketplace.json` entry name (see #1).
  - Add `docs/**/*.md` and `.github/**/*.md` to the link scan.
  - Add `tests/test_validate.py` using `unittest` (stdlib), with fixtures for each rule, and run it in CI.
- **How to verify.** `python3 -m unittest discover tests` passes, a fixture with `argument-hint:` fails, a fixture with `description: >` passes, and `python3 scripts/validate.py` still passes on the repo.

### 9. Add the official validators to CI

- **Problem.** The repo relies only on its own partial re-implementations of two specs that each publish an authoritative validator.
- **Evidence.**
  - "`claude plugin validate` is the authoritative check for a manifest" (https://code.claude.com/docs/en/plugins-reference). It also checks `marketplace.json` entries and path containment.
  - The Agent Skills spec points to `skills-ref validate ./my-skill` (https://agentskills.io/specification).
- **Proposed change.** Add a second CI job, separate from the zero-dependency job, that runs `npx -y @anthropic-ai/claude-code plugin validate .` and `skills-ref validate skills/milestone-tasks`, both with pinned versions. This adds dependencies to CI only, not to the shipped skill.
- **How to verify.** Both commands exit 0 on main, and a branch that adds an unknown frontmatter key fails the job.
- **Uncertainty.** [unverified] the exact npm package name and headless behavior of `claude plugin validate` in CI, and the install method for `skills-ref`. Verify with one local run of each before writing the workflow.

### 10. Offer to run the review in a subagent

- **Problem.** The review loop needs the user to open a new session and paste a prompt (README.md:136-141). This is the step most likely to be skipped. 2 of 5 comparable repos automate it.
- **Evidence.**
  - superpowers `skills/subagent-driven-development/SKILL.md` dispatches a task reviewer, then a final branch reviewer.
  - conductor ships a `conductor-review` skill.
  - Both were seen via code-search paths, not full reads.
  - Here, SKILL.md:53 already says "If the harness can start a new session itself, offer that instead" for tasks, but Mode 2 step 9 (SKILL.md:64) never offers the same for review.
- **Proposed change.** Add one sentence to Mode 2 step 9 and Mode 3: if the harness can spawn an isolated subagent or new session, offer to run the saved review prompt there and save its output to `docs/reviews/m<N>-<NN>-review.md`. Keep the paste path as the default. Requires no new files.
- **How to verify.** In Claude Code, finish a task and confirm the offer appears, the subagent gets only the prompt file, and the review file is written.

### 11. Tick acceptance criteria with evidence

- **Problem.** "Done" tasks keep unchecked boxes. A fresh session or reviewer can't tell verified criteria from unverified ones without the log.
- **Evidence.** SKILL.md:61 ("Task file: status `done`") versus `examples/url-shortener/docs/tasks/m1-01-storage-and-shortener.md:3`, where the status is `done` but :30-33 are unticked.
- **Proposed change.**
  - Add to SKILL.md:61: "tick each verified criterion `[x]`, leave any unverified one unticked and explain it in the log entry."
  - Tick the four boxes in the example's m1-01.
- **How to verify.** In the next eval run (#6), the task file after `next` has `[x]` only for criteria with quoted evidence in `progress.md`.

### 12. Optional zero-dependency `scripts/status.py`

- **Problem.** Picking `next` (SKILL.md:54) and the `status` report depend on the model parsing a Markdown table and dependency list correctly, and that is exactly where models drift. A deterministic resolver makes those steps identical across agents.
- **Evidence.**
  - conductor's `skills/conductor-setup/scripts/resume.py` works out the next unblocked step from on-disk files (seen via code-search path).
  - planning-with-files uses a deterministic completion gate (`tests/test_gate.py`).
  - The spec allows `scripts/` inside a skill: "Scripts should: Be self-contained or clearly document dependencies" (https://agentskills.io/specification).
- **Proposed change.** Add `skills/milestone-tasks/scripts/status.py` (stdlib only). It:
  - parses `docs/progress.md`'s table and `docs/tasks/*.md` headers;
  - prints JSON with `next`, `in_progress`, `blocked`, `pending_review` and mismatches between the table and the task files.

  SKILL.md would say "if Python is available, run it; otherwise compute by hand". Do this only after #6 shows that `next` or `status` actually misbehave.
- **How to verify.** On the example, it prints `next: m1-02`, and a deliberately inconsistent table produces a mismatch report.

## 5. Rejected ideas

- **Split SKILL.md into `references/`.** At about 2k tokens and 116 lines, it is well under the spec's under-5,000-token and under-500-line guidance. Splitting would add hops for no benefit.
- **Add Claude-only frontmatter (`argument-hint`, `disable-model-invocation`).** It breaks claude.ai upload and `package_skill.py` with an "Unexpected key(s)" error (code.claude.com/docs/en/skills). `disable-model-invocation` would also kill the natural-language activation README.md:145 advertises.
- **Add a `compatibility` field.** The spec says "Most skills do not need the `compatibility` field". This skill has no environment requirements beyond optional git.
- **Hooks that re-inject the plan every turn** (as planning-with-files does). They are client-specific executable code, and they contradict the "no hooks" security model in SECURITY.md:14. The fresh-session design makes them unnecessary.
- **Rebuild as a CLI** (spec-kit or spec-kitty style, installed with `uv tool install`). This is a large effort and abandons the zero-dependency positioning. Nothing shows users want it yet.
- **Per-agent manifests** (`.codex-plugin/`, `.cursor-plugin/`, `gemini-extension.json`, as superpowers does). This is premature at 0 stars, because each one is another surface to keep correct. Revisit after #1 and #7 if a specific agent's users ask for it.
- **Drop the root `plugin.json`.** VS Code uses its `$schema` to detect the Agent Plugins format, so dropping it would break the VS Code Option 1 path.
- **Parallel `[P]` tasks or git-worktree orchestration** (spec-kit, superpowers). This conflicts with the one-task-per-session simplicity that defines this skill, and the demand is unvalidated.
- **A spec-kit-style "constitution" file.** `docs/design.md` "Key Design Constraints" already plays that role (design-template.md:18-21).

## 6. Sources

All accessed 2026-12-11.

- https://agentskills.io/specification
- https://agentskills.io/skill-creation/evaluating-skills
- https://code.claude.com/docs/en/plugin-marketplaces (served as /en/plugins/create-marketplace)
- https://code.claude.com/docs/en/plugins-reference (served as /en/plugins/manifest-reference)
- https://code.claude.com/docs/en/skills
- https://agent-plugins.org and https://agent-plugins.org/schemas/1.0.0/plugin.schema.json
- https://code.visualstudio.com/docs/agent-customization/agent-plugins
- https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference
- Web search: "VS Code agent plugins plugin.json Install Plugin from Source copilot". The result excerpts included https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/using-plugins.
- https://developers.openai.com/codex/skills (served as learn.chatgpt.com/docs/build-skills)
- https://geminicli.com/docs/cli/skills/
- Web search: "Antigravity agent skills directory location". The result excerpts included https://antigravity.google/docs/skills/ and https://antigravity.google/docs/migration/workflows-to-skills/.
- https://github.com/vercel-labs/skills and https://raw.githubusercontent.com/vercel-labs/skills/main/docs/agents.md
- GitHub REST, via `gh api`: `repos/iamantonio/milestone-tasks`, `/tags` and `/releases`, plus `search/repositories` and `search/code` for:
  - https://github.com/obra/superpowers
  - https://github.com/github/spec-kit
  - https://github.com/OthmanAdi/planning-with-files
  - https://github.com/gemini-cli-extensions/conductor
  - https://github.com/spec-kitty/spec-kitty

  This session could not read those repos' contents endpoints. Their claims above come from code-search file paths and README excerpts, not full reads.
