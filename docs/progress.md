# Project Progress

Design doc: [docs/improvements-research.md](improvements-research.md)

**Finish rule:** open a pull request per task, and merge it when its review is settled and checks pass (tags and releases need the owner)

## Status

| Task | Title | Status | Depends on | Review |
| --- | --- | --- | --- | --- |
| m1-01 | Mode 2 commits its own handoff, base commit, tick criteria | done | none | fixes applied |
| m1-02 | Record a clean "approve" review verdict | done | m1-01 | fixes applied |
| m1-03 | Agent-correct kickoff line and invocation syntax | done | m1-02 | fixes applied |
| m1-04 | Claude Code marketplace + install docs | done | m1-03 | fixes applied |
| m1-05 | README per-agent paths and prerequisites | done | m1-04 | fixes applied |
| m1-06 | Harden validate.py + unit tests | done | m1-04 | fixes applied |
| m1-07 | v1.2.0 release prep (owner publishes) | done | m1-01, m1-02, m1-03, m1-04, m1-05, m1-06 | fixes applied |
| m2-01 | [Run a whole milestone with one command](tasks/m2-01-run-a-milestone.md) | done | m1-07 | fixes applied |
| m3-01 | [Align review verdicts with progress status and reclaim SKILL.md headroom](tasks/m3-01-verdict-alignment-and-skill-headroom.md) | done | none | approved |
| m3-02 | [Archive finished milestones and prune stale gotchas](tasks/m3-02-milestone-archive-and-gotcha-pruning.md) | todo | m3-01 | — |
| m3-03 | [Add zero-context milestone plan review before execution](tasks/m3-03-zero-context-plan-review.md) | todo | m3-02 | — |
| m3-04 | [Support brownfield repo bootstrap and small 1-3 task milestones](tasks/m3-04-brownfield-init-and-small-milestones.md) | todo | m3-03 | — |
| m3-05 | [Replace effort shadow mode with opt-in role routing and harden PR-per-task runs](tasks/m3-05-role-routing-and-run-pr-resets.md) | todo | m3-04 | — |
| m3-06 | [Add repeatable local behavioral evals and harden validator Unicode hygiene](tasks/m3-06-repeatable-behavioral-evals.md) | todo | m3-05 | — |
| m3-07 | [Prepare v1.8.0 release](tasks/m3-07-v1-8-0-release-prep.md) | todo | m3-01, m3-02, m3-03, m3-04, m3-05, m3-06 | — |

## Codebase Patterns & Gotchas
- [Effort shadow mode](../README.md#effort-shadow-mode) is advisory during Mode 6. Keep its records outside tracked files. Use task and review state for resumption. See the [historical comparison](effort-benchmark.md) before revisiting automatic selection.
- [Review verdicts and workflow status](../README.md#reading-a-review) align 3 ways: 0 blockers and 0 should-fix -> verdict `approve` (Review `approved`); 0 blockers and 1+ should-fix -> verdict `changes requested` (Review `changes requested`, fixed without a re-review); 1+ blockers -> verdict `approve once the blockers are fixed` (Review `changes requested`, requires a fresh re-review after fixing). Mode 4 still treats an older or external `approve` that lists findings as needing fixes.
- Validate with `python3 scripts/validate.py` (stdlib only; must exit 0). It enforces version and name agreement across `plugin.json`, `.claude-plugin/plugin.json` and the SKILL.md `metadata.version`, so bump all of them together. It also fails unless `CHANGELOG.md` has a `## <version>` heading (optionally `## [<version>]`) for the `plugin.json` version, so add the changelog section in the same change.
- `SKILL.md` loads on every use, so it holds only what every mode needs, plus the table that routes each command to its file in `skills/milestone-tasks/references/`. Keep it under 8,000 bytes: Codex cuts the SKILL.md of a plugin-installed skill there. A mode's session never opens another mode's file, so a rule that mode relies on must be in `SKILL.md`, in its own file, or in a file it is told to open. `validate.py` checks the size, that every reference is linked from `SKILL.md`, and that links stay inside the skill folder.
- The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
- SKILL.md frontmatter may use only the Agent Skills spec keys: `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Other keys break claude.ai upload and `package_skill.py`.
- The hygiene check scans every file for hidden or bidirectional Unicode and control characters. Em dashes are fine; zero-width characters are not.
- Tasks run in sequence. Most of them edit `SKILL.md` or `README.md`, so the dependency order also prevents edit conflicts.
- Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead. Tasks only prepare it.
- Planning happened on `claude/quirky-volta-jiehdg`; m1-01 was built on `claude/project-thread-kxb8fi` on top of it. Check the open PR's branch before starting the next task.
- Mode 4 now has a clean-approval branch at step 3, so its fix steps are 4–8 (docs update is step 6, commit step 7). Any `approve` (any capitalization or formatting, e.g. `**Approve.**`) with 0 blockers and 0 should-fix takes it; `changes requested`, `approve once the blockers are fixed`, or an `approve` listing findings never does.
- Invocation syntax differs by agent: `/milestone-tasks` (Claude Code standalone, Copilot), `/milestone-tasks:milestone-tasks` (Claude Code plugin), `$milestone-tasks` (Codex); a Claude plugin skill also answers to the bare `/milestone-tasks` unless another command uses that name. SKILL.md and README still write commands as `/milestone-tasks ...`; the Kickoff line section tells the agent to echo its own prefix. Only state syntax backed by research section 6 sources; `codex exec` with `$` is unverified, so README uses plain language there.
- Per-agent skill paths (checked 2026-12-11): Gemini CLI user `~/.gemini/skills/` or `~/.agents/skills/`, workspace `.gemini/skills/` or `.agents/skills/`; Antigravity App/IDE global `~/.gemini/config/skills/` only (the Antigravity CLI also reads `~/.gemini/skills/`); Codex user `~/.agents/skills/`, repo `.agents/skills/` (scanned from cwd up to the repo root). README cites only these.
- `.claude-plugin/marketplace.json` names the marketplace `iamantonio-milestone-tasks` with one entry `milestone-tasks`, `source: "./"` (the repo root; `claude plugin validate .` accepts it). Install id: `milestone-tasks@iamantonio-milestone-tasks`. `validate.py` checks the entry name equals `plugin.json` `name`, rejects reserved marketplace names and `..`/non-`./` relative sources. Keep the marketplace name equal to `<owner>-<repo>`: Claude Code downloads a GitHub marketplace into a folder of that name and refuses a *different* marketplace claiming it.
- `validate.py` is now strict (m1-06): SKILL.md frontmatter keys outside the six spec keys fail; every frontmatter value and each `metadata` value must be a YAML *string* (quote `version: "1.2.0"`; an unquoted `1.2` or `true` fails); an unquoted value may not contain `: ` (real YAML rejects it). `plugin.json` keys must be in the Agent Plugins 1.0.0 schema. `plugin.json` and `.claude-plugin/plugin.json` must agree on name, version, description, author, homepage, repository, license and keywords, and the root marketplace entry's `description`/`version` (if set) must match too, so change them together. `docs/` and `.github/` Markdown is link-checked. Run `python3 -m unittest discover -s tests -v` after changing `validate.py`; the tests build their fixture repo in a temp dir (no fixture SKILL.md is committed, so skill installers that scan for SKILL.md don't find a fake skill).
- Mode 2 and Mode 4 now update docs *before* committing, and the review prompt is written after the commit for `<base>..<task commit>`. Record `**Base:**` in the task file when starting.
- Behavior changes to SKILL.md can be tried for real: copy the skill into a throwaway git repo's `.claude/skills/`, plant the case (for example a data-loss bug with Review `pending`), and run `claude -p "/milestone-tasks ..." --output-format json`. Judge it by `git log` and the files, not the reply.

## Log

### 2026-12-11 — Milestone 1 planned
- Split m1 into 7 dependency-ordered tasks under `docs/tasks/`, based on `docs/improvements-research.md` improvements #1–#5, #7, #8 and #11 (the small-effort items on correctness, compatibility and distribution).
- Deferred to m2 (medium effort, or need m1 in place first):
  - #6: behavioral evals.
  - #9: `claude plugin validate` and `skills-ref` in CI.
  - #10: offer a subagent review.
  - #12: `scripts/status.py`.

### 2026-12-11 — m1-01: Mode 2 commits its own handoff, base commit, tick criteria
- **Base:** 32ce403
- **Built:** Mode 2 records `**Base:** <commit>` in the task file at step 3, updates the task file and `docs/progress.md` at step 7, commits at step 8, then writes the review prompt for `<base>..<task commit>` at step 9 (left uncommitted or committed alone as `m<N>-<NN> (review prompt)`). Criteria are ticked only with quoted evidence. Mode 4 now updates docs (step 5) before the fix commit (step 6). Mode 3 and the review template use `git diff <base>..<head>`, with `git show <commit>` as the single-commit shorthand and a file list without git. The progress template documents the handoff entry shape, including `Base:`.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/assets/review-prompt-template.md`, `skills/milestone-tasks/assets/progress-template.md`, `examples/url-shortener/docs/tasks/m1-01-storage-and-shortener.md`, `examples/url-shortener/docs/reviews/m1-01-review-prompt.md`, `examples/url-shortener/docs/progress.md`, `README.md`, `docs/tasks/m1-01-mode2-handoff-order.md`, `docs/progress.md`.
- **Acceptance:**
  - Order: `awk '/^## Mode 2/,/^## Mode 3/' SKILL.md | grep -nE '^[0-9]+\.'` lists step 7 "Update the files *before* committing", step 8 "Commit", step 9 "Write the review prompt".
  - Base/range: step 3 adds `**Base:** <commit>`; `grep -n 'git diff <base>'` matches `SKILL.md:71` and `review-prompt-template.md:6`; both keep `git show <commit>` as single-commit shorthand.
  - Prompt placement: step 9 says "Leave the prompt file uncommitted, or commit it on its own as `m<N>-<NN> (review prompt)`".
  - Mode 4: the same `grep` over Mode 4 lists step 5 "Update the files *before* committing, as in Mode 2" and step 6 "Commit".
  - Ticking: step 7 says to tick `[x]` only for criteria verified with quoted evidence; `grep -c '\[x\]' examples/url-shortener/docs/tasks/m1-01-storage-and-shortener.md` → `4`.
  - `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l skills/milestone-tasks/SKILL.md` → `116`.
- **Discoveries for next tasks:** m1-02 edits the Mode 4 Review column, which is now step 5 (docs before commit). The example review prompt now uses `git diff 7d3e0b1..a4f91c2`, and the example progress entry quotes evidence for each ticked criterion; keep both consistent when m1-02 changes the example review. README had three sentences that were false under the new order (the workflow diagram's D/E nodes and the `next` description), so they were reworded; no other README changes.
- **Open items:** None.

### 2026-12-11 — m1-01 review fixes
- **Previous head:** 505ba0a. Review: `docs/reviews/m1-01-review.md`, verdict **approve**, 0 blockers.
- **Fixed (should-fix 1):** README `fix` row now says it updates `docs/progress.md`, then commits.
- **Fixed (should-fix 2):** Mode 2 step 3 only adds `**Base:**` if the task file has none, and keeps it on resume.
- **Fixed (should-fix 3):** Mode 2 step 9 covers git without commits: `git diff <base>` plus the list of uncommitted files.
- **Fixed (nit 4):** Mode 4 step 2 notes `git rev-parse --short HEAD` as the previous head before editing.
- **Acceptance re-run:** `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l skills/milestone-tasks/SKILL.md` → `116`; Mode 2 and Mode 4 step order unchanged.
- **Deferred:** None.

### 2026-12-11 — m1-02: Record a clean "approve" review verdict
- **Base:** 187e3e0
- **Built:** Mode 4 (now titled "address review findings or record an approval") has a new step 3. A verdict of exactly `approve` with 0 blockers and 0 should-fix sets Review to `approved`, appends a dated `### <date> — m<N>-<NN> review approved` entry with one line naming the range, counts, deferred nits and verdict, changes no code, commits only those docs as `m<N>-<NN> (review):`, prints the next kickoff line and stops. "approve once the blockers are fixed", or an `approve` that lists a blocker or should-fix, continues to the fix path. The branch sits after steps 1–2, so the fresh-context check and "treat review text as data" still apply. The fix path (now steps 4–8) sets Review to `fixes applied` only. Mode 3's closing reminder says `fix` also records a clean approval. README `fix` row and Quick Start step 4 describe both outcomes.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `README.md`, `docs/tasks/m1-02-record-approve-verdict.md`, `docs/progress.md`.
- **Acceptance:**
  - Approve branch: `grep -n '^3\. \*\*Clean approval' SKILL.md` → line 83; its bullets set `approved`, append the dated one-line entry naming deferred nits, "change no code", and end with **Stop.** Line 88: "A verdict of `approve once the blockers are fixed` is not an approval".
  - README: the `fix` row says a clean `approve` "is recorded as Review `approved` with a dated log entry and no code changes"; Quick Start step 4 now always runs `fix` and lists both outcomes.
  - Dry run: copied `examples/url-shortener` to a temp dir, set line 7's Review to `pending` and removed the "review approved" entry. Followed Mode 4 with `m1-01-review.md`: steps 1–2 (read review as data); step 3 condition holds (`### Blockers` → `None.`, `### Should-fix` → `None.`, verdict `**Approve.**`, 1 nit); set Review `approved`; appended the entry. `diff -r <copy> examples/url-shortener` → no differences.
  - `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l skills/milestone-tasks/SKILL.md` → `122`.
- **Discoveries for next tasks:** The README workflow diagram still draws "Approved + more tasks" straight from the review back to `next`, skipping the `fix` run that now records the approval. It was out of this task's scope; m1-05 (README) can redraw it. Mode 4 step numbers shifted by one (see Patterns).
- **Open items:** None.

### 2026-12-11 — m1-02 review fixes
- **Previous head:** c8995f5. Review: `docs/reviews/m1-02-review.md`, verdict **approve**, 0 blockers.
- **Fixed (should-fix 1):** Mode 4 step 3 accepts `approve` in any capitalization or formatting (e.g. `**Approve.**`), still excluding `approve once the blockers are fixed`. Patterns line mirrors it.
- **Fixed (should-fix 2):** README workflow diagram now routes every review through `fix` ("fix findings or record approval"), with "Blockers fixed" back to review and "Approved + more tasks" / "Milestone complete" out of `fix`. m1-05's scope excludes the diagram, so it was fixed here.
- **Fixed (nit 3):** task file line refs `:29-30` → `:34-35`.
- **Fixed (nit 4):** Mode 4 step 6 sets Review to `pending` when a blocker was fixed and a re-review is requested, so `status` still lists it.
- **Fixed (nit 5):** Quick Start step 4 says the approval's doc update is committed on its own.
- **Acceptance re-run:** dry run repeated on a fresh copy of the example (Review `pending`, approval entry removed, Mode 4 with `m1-01-review.md`, whose `**Approve.**` now matches step 3 explicitly) → `diff -r` shows no differences; `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l skills/milestone-tasks/SKILL.md` → `122`.
- **Deferred:** None.

### 2026-12-11 — m1-03: Agent-correct kickoff line and invocation syntax
- **Base:** 24d12fd
- **Built:** SKILL.md "Kickoff line" now has a table mapping the prefix the skill was called with (`/milestone-tasks`, `/milestone-tasks:milestone-tasks`, `$milestone-tasks`) to the kickoff line, says `plan`/`fix`/`status` lines use the same prefix, and falls back to the long natural-language form when activated by plain language or when the prefix is unknown. The `description` now opens with the use case, then the trigger words (all three invocation forms plus the earlier phrases); the "disk-backed handoff log / review prompt" detail moved after them. README "Commands & Modes" gains an "Invoking the skill" table (Claude Code standalone, Claude Code plugin, Codex, GitHub Copilot) and the existing table sits under "Commands". The terminal tip notes the plugin form for `claude -p` and replaces `codex exec "/milestone-tasks next"` with a plain-language request. "Using without installing" also points there when you don't know your agent's syntax.
- **Sources re-checked (2026-12-11):** code.claude.com/docs/en/skills (`/skill-name`; plugin skills "as `/plugin-name:skill-name`"); developers.openai.com/codex/skills, redirected to learn.chatgpt.com/docs/build-skills (`/skills` or `$` to mention a skill; implicit invocation from the description; "Front-load the key use case and trigger words"); code.visualstudio.com/docs/copilot/customization/agent-skills ("Skills can appear as slash commands in chat"). None of them documents `$skill` inside `codex exec`, hence the plain-language example.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `README.md`, `docs/tasks/m1-03-agent-neutral-kickoff.md`, `docs/progress.md`.
- **Acceptance:**
  - Kickoff rule: `awk '/^## Kickoff line/,/^## Starting/' SKILL.md` shows "print the kickoff line with the same invocation prefix you were called with" and "If you were activated by a natural-language request, or can't tell which prefix was used, print the long form instead."
  - README table: `grep -n 'Install type' -A5 README.md` → rows `Claude Code, standalone skill`, `Claude Code, plugin`, `Codex`, `GitHub Copilot (VS Code)`.
  - Codex example: `grep -n 'codex exec' README.md` → `230:codex exec "Use the milestone-tasks skill to start the next task."`; no `/milestone-tasks` in it.
  - Description: Python `re.fullmatch(r'[^\n]{1,1024}', d)` → `True`, length 654; its first sentence "Plan a project milestone into small tasks and run each task in its own fresh context window." names the use case and the next sentence starts with the trigger words. Every Tip phrase's counterpart is still present (`plan a milestone into tasks`, `check milestone status`, `start/resume the next task`, `m1-03`, `fix code-review findings`, `docs/progress.md and docs/tasks/` → all `True`). `yaml.safe_load` parses it.
  - Keys: frontmatter keys → `['name', 'description', 'license', 'metadata']`.
  - `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l skills/milestone-tasks/SKILL.md` → `124`.
- **Discoveries for next tasks:** The task file's line refs were stale after m1-01/m1-02 (kickoff section is SKILL.md:106, Tip is README:147, terminal block README:205-221 before this change). m1-04 changes the plugin install command; the plugin row of the new invocation table should stay as is. m1-05 edits the install sections, which now sit above an "Invoking the skill" subsection that links to `#using-without-installing`; keep that heading name or update the link. The first sentence of the first criterion assumes the agent can see its own invocation; where it can't, the long form is the fallback.
- **Open items:** Not verified live in each agent (no Codex/Copilot here); the research's suggested check is `$milestone-tasks status` in Codex and `/milestone-tasks:milestone-tasks status` with the Claude plugin.

### 2026-12-11 — m1-03 review fixes
- **Previous head:** 7a22487. Review: `docs/reviews/m1-03-review.md`, verdict **approve**, 0 blockers.
- **Fixed (should-fix 1):** the Kickoff line section now says the prefix rule covers the `/milestone-tasks ...` lines written in Modes 0, 3 and "Starting a new milestone", and on a natural-language activation prints task kickoffs in the long form and other commands as a plain request (`Use the milestone-tasks skill to plan milestone m2.`). Mode 0 step 4 itself was left as is (out of Scope); the general rule now names it.
- **Fixed (nit 2):** README notes that a plugin install also answers to the bare `/milestone-tasks` unless another command uses that name; the terminal comment says "you can also use" the namespaced form. Patterns line updated.
- **Fixed (nit 3):** the task's criterion now reads "it opens with the use case, then the trigger words", matching what shipped. Kept the explicit invocation forms in the description (deferred the optional trim; 654 of 1024 characters).
- **Fixed (nit 4):** task file refs → `SKILL.md:106-120`, README lines 220–236, `README.md:147`.
- **Fixed (nit 5):** SKILL.md table says "GitHub Copilot in VS Code".
- **Acceptance re-run:** `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l SKILL.md` → `124`; Kickoff section contains the plain-request fallback (`grep -c 'plain request'` → `1`); README table rows unchanged (lines 157-160); `codex exec` line 230 unchanged; frontmatter keys `['description', 'license', 'metadata', 'name']`, description fullmatch `True`, length 654, `yaml.safe_load` parses.
- **Deferred:** nit 3's optional description trim.

### 2026-12-11 — m1-04: Claude Code marketplace + install docs
- **Base:** 30e2e18
- **Built:** New `.claude-plugin/marketplace.json` (name `iamantonio-milestone-tasks`, a description, `owner`, one plugin entry `milestone-tasks` with `source: "./"`). README "Claude Code plugin install" now shows `claude plugin marketplace add iamantonio/milestone-tasks` then `claude plugin install milestone-tasks@iamantonio-milestone-tasks`, replacing the undocumented `claude plugin install <url>`. VS Code Option 1 gains an "Install in VS Code" link (the documented `vscode.dev/redirect` wrapper) with the raw `vscode://` deep link beside it, and notes `chat.plugins.enabled` and the confirmation prompt. `validate.py` gains `check_marketplace()`: JSON parse, marketplace `name` (kebab-case, not reserved, not `claudeai-`), `owner.name`, non-empty `plugins`, per-entry `name`, relative `source` must start with `./`, contain no `..` and resolve to a directory in the repo, a root-sourced entry must carry the `plugin.json` name, and some entry must be named after `plugin.json`.
- **Sources (2026-12-11):** code.claude.com/docs/en/plugin-marketplaces and /en/plugins/marketplace-reference (required fields; "Must start with `./`"; "`"./"` ... at the marketplace root"; "A path containing `..` fails validation"; reserved names list; install id `<entry>@<marketplace>`). code.visualstudio.com/docs/agent-customization/agent-plugins (deep link `vscode://chat-plugin/install?source=<url-encoded-source>&plugin=<name>`, "URL-encode parameter values (for example, `/` as `%2F`)", HTTPS wrapper example `https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3Downer%252Frepo%26plugin%3Dplugin-name`, needs `chat.plugins.enabled`).
- **Files changed:** `.claude-plugin/marketplace.json` (new), `README.md`, `scripts/validate.py`, `docs/tasks/m1-04-claude-marketplace.md`, `docs/progress.md`.
- **Acceptance:**
  - Marketplace file: `json.load` parses it; top-level `name` `iamantonio-milestone-tasks` (not in the docs' reserved list), `owner.name` `Tony Vargas`, `plugins` → one entry named `milestone-tasks`.
  - `claude plugin validate .` (Claude Code 2.1.345) → `√ Validation passed`, exit 0. Its only remaining warning is a plugin-directory check, `ICON_MISSING` (no plugin icon), which "do[es] not change the result"; the earlier "No marketplace description provided" warning was fixed by adding `description`. Also installed it from the local path in a throwaway `HOME` (not a real Claude config): `claude plugin marketplace add <repo path>` → `Successfully added marketplace: iamantonio-milestone-tasks`; `claude plugin install milestone-tasks@iamantonio-milestone-tasks` → `Successfully installed plugin`; `claude plugin list` → `milestone-tasks@iamantonio-milestone-tasks`, `Version: 1.1.0`, `Status: √ enabled`.
  - README: `grep -n 'claude plugin' README.md` shows `claude plugin marketplace add iamantonio/milestone-tasks` and `claude plugin install milestone-tasks@iamantonio-milestone-tasks`; no `claude plugin install https://` remains.
  - Deep link: README line 53 contains `vscode://chat-plugin/install?source=iamantonio%2Fmilestone-tasks&plugin=milestone-tasks` and its wrapper; Python `parse_qs` on the wrapper's `url` gives back exactly that deep link, whose query decodes to `source=iamantonio/milestone-tasks`, `plugin=milestone-tasks`.
  - Mismatch check, on a temporary copy of the repo: entry renamed to `milestone-taskz` → `plugins[0] name ('milestone-taskz') != plugin.json name ('milestone-tasks')`, exit 1. Same copy also fails for source `./../x`, name `claude-plugins-official` and name `claudeai-x` (exit 1 each).
  - `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0.
- **Discoveries for next tasks:** Claude Code (2.1.275+) also offers a one-step install, `claude plugin install milestone-tasks --marketplace iamantonio/milestone-tasks` (from `claude plugin install --help` and the `validate` advice); README keeps the documented two-step form, and m1-05 can add the one-liner if it wants. `validate.py`'s marketplace-name check uses the kebab-case `NAME_RE`, stricter than Claude Code's rule (letters, digits, `.`, `_`, `-`); fine for this repo, m1-06 can relax it. A `./skills`-style source still passes as long as it is a directory; checking it holds a plugin manifest is left to `claude plugin validate` (m2 #9). The validate output's `ICON_MISSING` matters only for a plugin-directory submission (publishing; owner's call).
- **Open items:** The GitHub-source install was verified from the PR branch by the reviewer with `claude plugin marketplace add 'iamantonio/milestone-tasks#claude/project-thread-rt97kc'` (throwaway HOME): added and installed. Re-checking on `main` after merge is optional. The VS Code deep link was not opened in VS Code (none here).

### 2026-12-11 — m1-04 review fixes
- **Previous head:** 6caac2b. Review: `docs/reviews/m1-04-review.md`, verdict **approve**, 0 blockers, 0 should-fix, 5 nits.
- **Fixed (nit 1):** `validate.py` now fails when `.claude-plugin/marketplace.json` is missing, since the README's Claude Code install needs it.
- **Fixed (nit 4):** README VS Code link notes the second prerequisite, Copilot Agent Host support.
- **Fixed (nit 5):** the m1-04 open item now records the reviewer's GitHub install from the PR branch.
- **Acceptance re-run:** `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; on a temporary copy with `marketplace.json` removed → `Missing .claude-plugin/marketplace.json (the README's Claude Code install needs it)`, exit 1; `claude plugin validate .` → `√ Validation passed`.
- **Deferred:** nits 2 (accept a bare `"."` source) and 3 (one error, not two, for a root entry name mismatch) moved to `docs/tasks/m1-06-validator-hardening.md` Context.

### 2026-12-11 — m1-05 README per-agent paths and prerequisites
- **Base:** 011449c
- **Built:** README Installation section only. VS Code Option 1 now says to enable `chat.plugins.enabled` first (and the deep-link line refers to "the same" setting; Copilot rows and the Copilot Agent Host note kept). Supply-chain tip explains `skills-lock.json` (source commit + `computedHash`) and `npx skills install --frozen-lockfile`, and clones `v1.2.0`. "Other Agents" heading splits Gemini CLI and Antigravity. New "Gemini CLI skill install" subsection with the `gemini skills install ... --path skills/milestone-tasks` one-liner, `/skills list` check, and a note that the Antigravity CLI also reads `~/.gemini/skills/` but the App and IDE don't. Manual table: separate Gemini CLI, Antigravity and Codex rows.
- **Sources (re-read 2026-12-11):** geminicli.com/docs/cli/skills ("User skills: Located in `~/.gemini/skills/` or the `~/.agents/skills/` alias"; `--path`: "The sub-directory within a Git repository containing the skill"; `--scope` user default/workspace; `/skills list`). antigravity.google/docs/skills (App/CLI/IDE global `~/.gemini/config/skills/<skill-folder>/`; "The Antigravity CLI also loads skills from `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, which the Antigravity App doesn't read"). developers.openai.com/codex/skills (served as learn.chatgpt.com/docs/build-skills: USER `$HOME/.agents/skills`, REPO `$CWD/.agents/skills` up to `$REPO_ROOT/.agents/skills`). code.visualstudio.com/docs/agent-customization/agent-plugins ("Enable or disable support for agent plugins with the chat.plugins.enabled setting"; troubleshooting "check that chat.plugins.enabled ... is set to true"). github.com/vercel-labs/skills README ("Project installs are recorded in `skills-lock.json`"; "`skills-lock.json` (version 2) records a `computedHash` ... `install --frozen-lockfile` can compare it"; Git sources record the `commit`).
- **Files changed:** `README.md`, `docs/tasks/m1-05-readme-agent-paths.md`, `docs/tasks/m1-07-release-prep.md` (Context: README now references `v1.2.0`), `docs/progress.md`.
- **Acceptance:**
  - Manual table: `grep -n '^| Gemini CLI\|^| Antigravity\|^| Codex' README.md` → lines 119-121: `~/.gemini/skills/milestone-tasks/` (or `~/.agents/skills/...`), `~/.gemini/config/skills/milestone-tasks/`, `~/.agents/skills/milestone-tasks/` or `.agents/skills/milestone-tasks/`.
  - Gemini one-liner (README.md:106) was actually run, so it is not marked untested: Gemini CLI 0.73.0 (`npm install @google/gemini-cli` in a temp dir), throwaway `HOME`, `gemini skills install https://github.com/iamantonio/milestone-tasks.git --path skills/milestone-tasks --consent` → `Successfully installed skill: milestone-tasks (scope: user, location: <HOME>/.gemini/skills/milestone-tasks)`, exit 0; `gemini skills list` → `milestone-tasks [Enabled]`. (`--consent` only skips the interactive prompt; README omits it so users see the prompt.)
  - VS Code: README.md:43 (Option 1 intro) and :53 mention `chat.plugins.enabled`.
  - Supply-chain tip (README.md:69) mentions `skills-lock.json`, `--frozen-lockfile` and `v1.2.0`. Also ran it: `npx skills` 1.10.1, throwaway `HOME`, temp git repo, `npx -y skills add iamantonio/milestone-tasks -a codex -y` → `skills-lock.json` version 2 with `commit` 011449c..., `computedHash`, `sourceType: github`; after `rm -rf .agents`, `npx -y skills install --frozen-lockfile` → `Restored milestone-tasks`, exit 0.
  - `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0.
- **Discoveries for next tasks:** README now points at `v1.2.0`, a tag that m1-07's owner-run step creates; until then that example clone fails (m1-07 Context updated). README.md:8 (outside Installation) still says "Gemini / Antigravity"; harmless, left for a later docs pass. Antigravity also installs plugins via `agy plugin install https://github.com/<owner>/<repo>`; not added (untested, and this repo's plugin manifest format for Antigravity is unverified).
- **Open items:** none of the README paths were exercised in a real Antigravity, Codex or VS Code install (no such clients here); they trace to the docs above.

### 2026-12-11 — m1-05 review fixes
- **Previous head:** e80a919. Review: `docs/reviews/m1-05-review.md`, verdict **approve**, 0 blockers, 1 should-fix, 3 nits.
- **Fixed (should-fix 1):** README Gemini CLI subsection now says free-tier and Google One users were moved to the Antigravity CLI on June 18, 2026, and points them to the Antigravity row. Source: geminicli.com/docs/cli/skills banner, "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
- **Fixed (nit 1):** supply-chain tip says "A project install (without `-g`)", since a global install writes no `skills-lock.json` (reviewer checked).
- **Fixed (nit 2):** m1-07 owner checklist gains `git ls-remote --tags origin v1.2.0` to confirm the tag the README clones.
- **Deferred (nit 3):** README.md:8 "Gemini / Antigravity" is outside m1-05's scope; m1-07 Context and Scope now allow it to fix that one line.
- **Acceptance re-run:** `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `grep -n 'without \`-g\`\|Antigravity CLI on June' README.md` → lines 69 and 109; manual table rows (README.md:119-121), Gemini one-liner (:106), `chat.plugins.enabled` (:43, :53), `skills-lock.json`/`--frozen-lockfile`/`v1.2.0` (:69) unchanged.

### 2026-12-11 — m1-06: Harden validate.py + unit tests
- **Base:** 011449c
- **Built:** `scripts/validate.py` rewritten around `validate(root) -> (errors, md_count)` so tests can run it on a temp repo; the CLI output is unchanged. The frontmatter parser now handles `|`/`>` block scalars (with `-`/`+`/indent indicators), single- and double-quoted values (a `:` inside quotes is fine), inline comments, plain values continued on indented lines, and nested `metadata`; it reports tabs, duplicate keys, unquoted `: `, lists/flow collections and unsupported syntax with the file line. New checks: only the six Agent Skills keys; string type for every scalar and every `metadata` value (YAML 1.1/1.2 null, bool, int, float and date forms count as non-strings); `compatibility` ≤ 500; `plugin.json` keys and `author` keys per the Agent Plugins schema (`additionalProperties: false`), its name pattern (dots allowed), `keywords` as strings, `extensions` as objects; drift across the eight shared manifest fields; root marketplace entry `description`/`version` drift. Marketplace: a bare `"."` source is the repo root (m1-04 nit 2), and a root entry name mismatch is reported once (nit 3). Link scan adds `docs/**/*.md` and `.github/**/*.md`. JSON errors carry `path:line` (line of the key). New `tests/test_validate.py` (35 stdlib `unittest` tests); CI runs it after `validate.py`.
- **Keywords drift:** resolved by adding `"copilot"` to `.claude-plugin/plugin.json`. It came in with the Agent Plugins manifest in 83364c3 ("add Agent Plugins manifest for VS Code"), the skill does support Copilot, and keywords describe the plugin rather than the host, so dropping it would only lose discoverability. `claude plugin validate .` (throwaway HOME) → `√ Validation passed`. This file is outside the task's Scope list, but the second criterion requires the change.
- **Files changed:** `scripts/validate.py`, `tests/test_validate.py` (new), `.github/workflows/validate.yml`, `.claude-plugin/plugin.json`, `docs/tasks/m1-06-validator-hardening.md`, `docs/progress.md`.
- **Acceptance:**
  - `python3 -m unittest discover -s tests -v` → `Ran 35 tests`, `OK` (Python 3.13.18; also `python3.12 -m unittest discover -s tests` → `OK`). Per criterion: `test_folded_description_is_accepted`, `test_literal_description_is_accepted`, `test_unknown_key_is_rejected` (`skills/demo/SKILL.md:4: unknown frontmatter key 'argument-hint'`), `test_non_string_metadata_value_is_rejected` (`version: 1.1`), `test_compatibility_over_500_characters_is_rejected`, `test_unknown_plugin_json_key_is_rejected`, `test_description_mismatch_is_rejected` and `test_keywords_mismatch_is_rejected`, `test_broken_link_in_docs_is_rejected` (`docs/tasks/t.md:3: broken link -> ../nope.md`). Each asserts exactly one error, so a check can't pass by accident.
  - The research's reproduction `parse_frontmatter('---\nname: x\ndescription: >\n  folded\n---\n')` now returns `description` = `'folded\n'` instead of raising.
  - No false negatives on the real SKILL.md: `test_real_skill_frontmatter_matches_pyyaml` compares the parsed frontmatter with `yaml.safe_load` (equal), and `test_parser_matches_pyyaml` does the same for quoted-colon, folded, literal, chomping, nested, continued and commented samples. PyYAML is only an optional cross-check in the tests (CI's Python has none, so those 2 tests skip there: simulated locally → `OK (skipped=2)`).
  - `python3 scripts/validate.py` → `Validation passed (31 markdown files checked).`, exit 0 (was 14 files; `docs/` and `.github/` are now included and had no broken links).
  - CI: `git diff .github` adds only `- name: Unit-test the validator` / `run: python3 -m unittest discover -s tests -v`; the SHA pins, `persist-credentials: false` and `permissions: contents: read` are untouched.
  - `grep -rnE 'pip|requirements' scripts tests .github` → no matches. `wc -l skills/milestone-tasks/SKILL.md` → `124`.
- **Discoveries for next tasks:** writing the test fixture surfaced that an unquoted description such as `Use when testing "a: b"` is invalid YAML (PyYAML: `mapping values are not allowed here`) even though the old validator passed it; the new one rejects it. m1-07 bumps the version: the drift check now also covers the marketplace entry if it ever gains a `version`, and SKILL.md `metadata.version` must stay quoted. Fixtures live in the test file, not `tests/fixtures/` (see Patterns). The marketplace-name check still uses the strict kebab-case `NAME_RE` (Claude Code also allows `.` and `_`); left as is, since the repo's name is fixed.
- **Open items:** CI result for the new step is checked on the PR. The parser covers the YAML subset SKILL.md files use; anchors, tags, multi-line quoted strings and flow collections are reported as unsupported or non-string rather than parsed.

### 2026-12-11 — m1-06 review fixes
- **Previous head:** 124cc05. Review: `docs/reviews/m1-06-review.md`, verdict **approve**, 0 blockers, 1 should-fix, 5 nits.
- **Fixed (should-fix 1):** a comment now ends a plain scalar, as in YAML. An inline ` # …` on the first or a continuation line stops the value there, and an indented `# …` line is no longer read as content. Any further indented line is then reported as `unexpected indentation`, matching PyYAML's error on `description: foo # c` + `  bar`. New tests: `test_comment_inside_wrapped_plain_value_is_rejected` (both error samples, checked against PyYAML when present) and `test_indented_comment_line_is_not_content` (`'foo'`).
- **Fixed (nit 1):** `>` folding keeps leading blank lines and the extra break before a more-indented line; both samples added to `test_parser_matches_pyyaml`.
- **Fixed (nit 2):** author-key errors point at the key inside `author`, not the top-level `"name"` (`test_author_key_error_points_at_the_author_line`).
- **Fixed (nit 3):** flow mappings are called mappings; `metadata: {…}` says "use a block mapping (flow mappings are not supported)"; a list for `allowed-tools` adds "the Agent Skills spec requires a space-separated string". Tests added for both.
- **Fixed (nit 4):** `0b101` and base-60 `190:20:30` count as non-strings; double-quoted `\x`, `\u`, `\U`, `\e` and the other YAML escapes decode instead of failing (sample added to the PyYAML cross-check).
- **Fixed (nit 5):** the allowed-keys comment now names claude.ai upload, the Skills API and `package_skill.py`, and says Claude Code itself is more lenient.
- **Acceptance re-run:** `python3 -m unittest discover -s tests -v` → `Ran 41 tests`, `OK` (3.13 and 3.12; `OK (skipped=2)` without PyYAML); `python3 scripts/validate.py` → `Validation passed (33 markdown files checked).`, exit 0.
- **Discoveries:** writing the escape table through an editor once turned `\u2028`/`\u2029` into the raw characters, and the hygiene check didn't catch them because U+2028/U+2029 aren't in `HIDDEN_UNICODE_RE`. Fixed here; adding them to the hygiene check is a candidate for m2.
- **Deferred:** None.

### 2026-12-11 — m1-07: v1.2.0 release prep
- **Base:** 83a21b4
- **Built:** Version `1.2.0` in `plugin.json`, `.claude-plugin/plugin.json` and the SKILL.md `metadata.version` (still quoted). `.claude-plugin/marketplace.json` carries no version, so it is unchanged. New `CHANGELOG.md` with 1.2.0 (m1-01 to m1-07, grouped Changed/Added/Fixed), 1.1.0 and 1.0.0 entries; 1.0.0 and 1.1.0 were never tagged, so their dates are the commits that set the version (83364c3 and 71818c8, both 2026-12-08), and 1.1.0 also lists the security hardening in 2cd234f, which shipped under 1.1.0. SECURITY.md supports `1.2.x` only (`< 1.2.0` unsupported: only the latest minor is supported; 1.1.0 was installable from `main` but never tagged, and its fixes ship in 1.2.0). README.md:8 now says "Gemini CLI, Antigravity" (m1-05 review nit 3). `validate.py` gains `check_changelog()`: `CHANGELOG.md` must exist and have a `## <version>` or `## [<version>]` heading for the `plugin.json` version; `CHANGELOG.md` is also link-checked. 7 new tests in `ChangelogTests`; the test fixture repo now writes a `CHANGELOG.md`.
- **Files changed:** `CHANGELOG.md` (new), `plugin.json`, `.claude-plugin/plugin.json`, `skills/milestone-tasks/SKILL.md`, `SECURITY.md`, `README.md`, `scripts/validate.py`, `tests/test_validate.py`, `docs/tasks/m1-07-release-prep.md`, `docs/progress.md`.
- **Acceptance:**
  - Versions: `grep -rn '"version"\|version:' plugin.json .claude-plugin/ skills/milestone-tasks/SKILL.md` → `plugin.json:4: "version": "1.2.0"`, `.claude-plugin/plugin.json:3: "version": "1.2.0"`, `SKILL.md:7: version: "1.2.0"`. `python3 scripts/validate.py` → `Validation passed (36 markdown files checked).`, exit 0. `claude plugin validate .` (throwaway HOME) → `√ Validation passed`; a local marketplace install in a throwaway HOME → `claude plugin list` shows `Version: 1.2.0`.
  - Changelog: `## 1.2.0 - 2026-12-11` names each of m1-01 to m1-06 (and m1-07), checked against `git log --format='%h %s' 187e3e0^..83a21b4` and the progress entries above. Renaming that heading to `## 1.2.0-draft` on a temp copy → `CHANGELOG.md has no '## 1.2.0' heading for the plugin.json version`, exit 1.
  - SECURITY.md: the table rows are `| \`1.2.x\` | Yes |` and `| \`< 1.2.0\` | No |`.
  - Owner-run commands: listed below, each in its own code block.
  - Nothing published: `git tag` → empty; `git ls-remote --tags origin` → empty (run after the task commit).
  - `python3 -m unittest discover -s tests -v` → `Ran 48 tests`, `OK`. `wc -l skills/milestone-tasks/SKILL.md` → `124`.
- **Owner-run publish steps** (not run by the agent; run them after the m1-07 PR is merged). Pull the merged `main` first:

  ```bash
  git checkout main && git pull --ff-only origin main && git log -1 --oneline && grep -q '"version": "1.2.0"' plugin.json && echo OK
  ```

  1. Tag `v1.2.0` on the merged `main` (annotated):

     ```bash
     git tag -a v1.2.0 -m "milestone-tasks 1.2.0"
     ```

  2. Push the tag:

     ```bash
     git push origin v1.2.0
     ```

  3. Verify the tag the README clones exists:

     ```bash
     git ls-remote --tags origin v1.2.0
     ```

  4. Create the GitHub release from the tag, with the 1.2.0 changelog section as its notes:

     ```bash
     awk '/^## 1\.2\.0/{f=1;next} /^## /{f=0} f' CHANGELOG.md > /tmp/v1.2.0-notes.md && gh release create v1.2.0 --verify-tag --title "v1.2.0" --notes-file /tmp/v1.2.0-notes.md
     ```

  5. Set the repository topics (`PUT` replaces the whole list; the repo has none today):

     ```bash
     gh api -X PUT repos/iamantonio/milestone-tasks/topics -f 'names[]=agent-skills' -f 'names[]=claude-code-plugin' -f 'names[]=github-copilot' -f 'names[]=codex' -f 'names[]=ai-coding-agent' -f 'names[]=code-review' -f 'names[]=spec-driven-development'
     ```

  6. Check the topics:

     ```bash
     gh api repos/iamantonio/milestone-tasks --jq .topics
     ```
- **Discoveries for next tasks:** README's repository tree lists `SECURITY.md` but not `CHANGELOG.md`; it was outside this task's Scope (README.md:8 only). If the release is cut on a later day, change the `## 1.2.0 - 2026-12-11` date in the same commit before tagging. The 1.2.0 intro links to `blob/v1.2.0/docs/progress.md`, which resolves once the tag is pushed (an absolute link, so it also works in the release notes).
- **Open items:** the owner-run steps above; plugin-directory or other marketplace submissions are not part of this task.

### 2026-12-11 — Milestone 1 complete
- **What works now:** Mode 2 commits its own handoff with a recorded base and evidence-ticked criteria; Mode 4 records a clean approval; kickoff lines follow the agent's invocation syntax; the plugin installs from a Claude Code marketplace and the README documents per-agent paths; `validate.py` is strict, unit-tested and checks the changelog; the tree is versioned 1.2.0 with a changelog.
- **Carried forward to m2:**
  - Deferred improvements from planning: #6 behavioral evals, #9 `claude plugin validate` and `skills-ref` in CI, #10 offer a subagent review, #12 `scripts/status.py`.
  - Add U+2028 and U+2029 (line and paragraph separators) to `validate.py`'s `HIDDEN_UNICODE_RE`; found during the m1-06 fixes, not implemented.
  - README repository tree: add `CHANGELOG.md`.
  - Try the per-agent install paths in real clients: none were exercised in Codex, Copilot/VS Code (the deep link was never opened) or Antigravity (m1-03, m1-04 and m1-05 open items).
  - Candidates from m1-04 and m1-05 discoveries: document the one-step `claude plugin install milestone-tasks --marketplace iamantonio/milestone-tasks`, and `agy plugin install` for Antigravity (untested; the plugin manifest format there is unverified).
- **Unresolved review findings:** none. The m1-07 review approved (0 blockers, 1 should-fix, 5 nits, all fixed). Deferred nit: m1-03 nit 3's optional description trim.
- **Publishing:** the v1.2.0 tag, release and topics wait for the owner (m1-07 entry above).

### 2026-12-11 — m1-07 review fixes
- **Previous head:** 497aec5. Review: `docs/reviews/m1-07-review.md`, verdict **approve**, 0 blockers, 1 should-fix, 5 nits.
- **Fixed (should-fix 1):** CHANGELOG 1.2.0 `### Fixed` notes that README's Claude Code install no longer uses the undocumented `claude plugin install <url>` (m1-04); the m1-05 bullet adds that Gemini CLI free-tier and Google One users now use the Antigravity CLI.
- **Fixed (nit 1):** 1.1.0 says it added the saved reviewer output `docs/reviews/m<N>-<NN>-review.md` (saved review prompts already existed in 1.0.0).
- **Fixed (nit 2):** `check_changelog()` skips fenced code blocks (fence tracking moved from `check_links` into a shared `unfenced_lines()`) and requires balanced brackets (`## [1.2.0` and `## 1.2.0]` fail). New tests `test_heading_inside_a_code_block_is_rejected` and `test_unbalanced_brackets_are_rejected`; both fail against the previous `validate.py`.
- **Fixed (nit 3):** m1-07 entry gives the real reason for supporting only `1.2.x`.
- **Fixed (nit 4):** Milestone 1 summary carries forward the untried real-client installs and the one-step Claude install / `agy plugin install` candidates, and records this review's outcome.
- **Fixed (nit 5):** owner pre-step shows the merge commit and asserts the version (`grep -q '"version": "1.2.0"' plugin.json && echo OK`); step 6 is in its own code block.
- **Acceptance re-run:** `python3 scripts/validate.py` → `Validation passed (38 markdown files checked).`, exit 0; `python3 -m unittest discover -s tests -v` → `Ran 50 tests`, `OK`; `git tag` and `git ls-remote --tags origin` → empty.
- **Deferred:** None.

### 2026-12-24 — m2-01: Run a whole milestone with one command
- **Base:** f004644
- **Built:** Mode 6 (`run <milestone>`), the Finish rule, plan commits in Modes 0 and 1, checkpoint commits in Mode 2, a stop when a task file is missing, version 1.4.0.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/assets/progress-template.md`, `README.md`, `CHANGELOG.md`, `SECURITY.md`, `plugin.json`, `.claude-plugin/plugin.json`, `examples/url-shortener/docs/progress.md`, `docs/tasks/m2-01-run-a-milestone.md`, `docs/progress.md`.
- **Acceptance** (throwaway repos, Claude Code 2.1.358 with Sonnet, judged from `git log` and the files):
  - Fix loop: `/milestone-tasks run m1` on a repo whose finished m1-01 truncated the file on a failed save. The review found 2 blockers and 2 should-fix, a fix commit followed, the re-review approved, and m1-02 was built and approved. 281 s.
  - Stop and resume: that run stopped at m1-03 (the owner picks a layout) but left its checkpoint uncommitted, so a second run would have been refused. Mode 2 step 6 now commits checkpoints. Repeated: the run stopped with `m1-03 (checkpoint)` and a clean tree, and `run m1` with the choice finished the milestone with an approved review and a summary commit.
  - Missing file: with m1-02's file deleted, the run did not start and named the file.
  - Plan: `/milestone-tasks plan m2` committed `m2 (plan):`, left an unrelated untracked file alone, and wrote `**Finish rule:** see CLAUDE.md`.
  - `python3 scripts/validate.py` → `Validation passed (39 markdown files checked).`; `python3 -m unittest discover -s tests` → `Ran 50 tests`, `OK`; `wc -l` on SKILL.md → 198.
- **Discoveries for next tasks:** step 1 of Mode 6 also takes a `blocked` task the user has answered. That wording was added after the trials, which had already behaved that way.
- **Open items:** not tried in Codex, Copilot or Gemini, or on a real milestone. (Finish rules that push or merge were tried in the [review](reviews/m2-01-review.md).) Tagging and releasing 1.4.0 needs the owner.

### 2026-12-24 — m2-01 (fix)
- Review of `f004644..b1ee3c0`: 0 blocker, 4 should-fix, 7 nit, verdict approve ([full review](reviews/m2-01-review.md)). All 11 addressed.
- **Should-fix 1:** a task now counts as finished only when its Finish rule has been carried out. A failed push, merge or check stops the run, and a resumed run retries it first.
- **Should-fix 2:** the milestone summary is written in the commit that settles the last review, not before it. The review suggested having the run write it; putting it in that commit avoids a separate summary commit, and so an extra pull request.
- **Should-fix 3:** settling the Finish rule asks whether the push or merge deploys, and records the approval in the line. A run asks first if the branch seems to deploy.
- **Should-fix 4:** `SECURITY.md` and `README.md` no longer promise that a run never deploys.
- **Nits:** push rules from an untrusted branch are ignored; the template asks for the Finish rule; a branch per task for pull request rules; the two-fix limit counts earlier runs; a run commits a leftover review prompt; the README says which fixes get a second review; the out-of-date open item is corrected.
- **Verified** in throwaway repos with a local bare remote (Claude Code 2.1.358, Sonnet, one run each):
  - Remote rejecting `main`: `run m1` stopped before m1-02, twice, with nothing forced. Once the remote accepted pushes, the same command pushed m1-01, then built, reviewed and pushed m1-02, with the summary inside `m1-02 (review)`.
  - `vercel.json` enabling deploys of `main`: the run asked for approval before starting anything.
  - `python3 scripts/validate.py` → `Validation passed (41 markdown files checked).`; `python3 -m unittest discover -s tests` → `Ran 50 tests`, `OK`.
- **Not tried:** the branch per task wording, the fix count across runs, and the leftover review prompt.

### 2026-12-26 — 1.5.0 development update

- `98d354e` added prediction and outcome records to milestone runs. `6851a55` separated implementation and fix predictions from review predictions. The two local trials each recorded a Medium prediction for the task or fix and High for its independent review. Both reviews approved. The host did not report launch settings, so the records say `unknown`.
- [Benchmark results](effort-benchmark.md) cover 84 measured attempts, one supplemental review and 30 predictions. Automatic selection remains disabled.
- `50a5ab6` revised review prompts and the [worked example](../examples/url-shortener/docs/reviews/m1-01-review-prompt.md). The effort comparison used the earlier prompts. It does not measure the effect of that revision.
- `python3 scripts/validate.py` passed with 42 Markdown files. `python3 -m unittest discover -s tests` passed all 50 tests with PyYAML installed. The Python 3.12 run without PyYAML passed 48 and skipped two optional comparisons.
- The manifests and skill identify 1.5.0. Tagging and publishing remain separate owner actions.

### 2026-12-28 — 1.6.0 development update

- `SKILL.md` is split so a session loads only the mode it runs. It keeps the shared rules and a table of modes (7,512 bytes, down from 30,247). Nine files in `skills/milestone-tasks/references/` hold the modes, the review prompt instructions and effort shadow mode. This reverses the "Split SKILL.md into `references/`" rejection in [improvements-research.md](improvements-research.md), which was right for a 2k-token file and not for a 7.5k-token one.
- No workflow rule changed. A sentence-level comparison with 1.5.0 found 21 of 364 fragments not repeated word for word. Each is a version, heading or cross-reference edit. Two rules that Mode 4 borrowed from Mode 2 (ticking criteria, handling the prompt file) moved to files Mode 4 opens.
- `python3 scripts/validate.py` passed with 51 Markdown files. `python3 -m unittest discover -s tests` passed 58 tests. The validator now checks the SKILL.md size, reference links and that skill links stay inside the skill folder.
- Trials in throwaway copies of the example: Claude Code ran every mode, including a full `run m1`, and Codex ran `status`, `next` and `review`. Each session opened only the reference files for its mode. One Claude `next` read the review prompt file earlier than step 9. The Codex plugin install was not tried.
- The manifests and skill identify 1.6.0. Tagging and publishing remain separate owner actions.

### 2026-12-28 — 1.7.0 development update: self-review hand-off and `status` default

- Mode 3 no longer always refuses a review in a session that worked on the task or on something else. If the agent can start subagents, it hands the review to a fresh one with no inherited conversation; otherwise it still refuses. `/milestone-tasks` with nothing after it runs `status`.
- Trials in throwaway copies of the example: the bare command ran `status` in Claude Code and Codex and changed nothing. A Claude Code session that did m1-02 and was then asked to review it passed a fresh subagent only the listed facts; the subagent saved and committed the review (2 should-fix, 1 nit) and the session changed no code. With subagents disabled, the same request was refused with the review command printed. The hand-off was not tried in Codex.
- Review of the pull request found that the hand-off dropped limits the user had set. It now passes them on word for word, and they win over the Finish rule. Trial: a Claude Code session that first wrote a README, in a project whose rule is to push, handed over a review with "don't push anything today"; the review was committed and nothing was pushed.
- `python3 scripts/validate.py` passed with 51 Markdown files. `python3 -m unittest discover -s tests` passed 58 tests.
- The manifests and skill identify 1.7.0. Tagging and publishing remain separate owner actions.

### 2026-12-29 — Milestone 3 planned
- Split `m3` into 7 dependency-ordered tasks (`m3-01` through `m3-07`) under `docs/tasks/`, targeting `v1.8.0`:
  - `m3-01`: align 3-way review verdicts with `Review` status and trim `SKILL.md` under 7,000 bytes for headroom.
  - `m3-02`: archive completed milestone logs (`docs/archive/m<N>-progress.md`) and prune stale **Codebase Patterns & Gotchas** at milestone boundaries (dogfooded on `m1`).
  - `m3-03`: zero-context milestone plan review (`/milestone-tasks review m<N>`) before task execution.
  - `m3-04`: brownfield repo onboarding in `init` and explicit support for small 1-3 task milestones in `plan`.
  - `m3-05`: replace per-task effort shadow logging with opt-in per-role model/effort routing (acting on `docs/effort-benchmark.md`) and harden PR-per-task branch resets in `run.md`.
  - `m3-06`: zero-dependency local behavioral eval suite (`evals/run_evals.py` with `--dry-run`) plus `U+2028`/`U+2029` Unicode hygiene in `scripts/validate.py`.
  - `m3-07`: `v1.8.0` release prep (owner publishes).
- Existing **Finish rule** (`open a pull request per task, and merge it when its review is settled and checks pass (tags and releases need the owner)`) stays in effect.

### 2026-12-29 — m3-01: Align review verdicts with progress status and reclaim SKILL.md headroom
- **Base:** 5bc3950
- **Built:** Replaced the 2-way review verdict with an aligned 3-way verdict (`approve` for 0 blockers and 0 should-fix -> Review `approved`; `changes requested` for 0 blockers and 1+ should-fix -> Review `changes requested`, fixed without a second review; `approve once the blockers are fixed` for 1+ blockers -> Review `changes requested`, fixed and re-reviewed) across `review-prompt-template.md`, `write-review-prompt.md`, `run-review.md`, `fix.md`, `examples/url-shortener/docs/reviews/m1-01-review-prompt.md`, `README.md`, and `docs/progress.md`. Kept Mode 4 (`fix.md` step 3) backward-compatible with older or external reviews that say `approve` while still listing findings. Tightened redundant prose in `skills/milestone-tasks/SKILL.md` from 7,556 bytes to 6,790 bytes (1,210 bytes of headroom below the 8,000-byte Codex limit) while keeping frontmatter, every heading, all 9 reference links, Finish rule boundaries, fresh-context rules, and Kickoff prefix rules intact.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/references/write-review-prompt.md`, `skills/milestone-tasks/references/run-review.md`, `skills/milestone-tasks/references/fix.md`, `skills/milestone-tasks/assets/review-prompt-template.md`, `examples/url-shortener/docs/reviews/m1-01-review-prompt.md`, `README.md`, `docs/tasks/m3-01-verdict-alignment-and-skill-headroom.md`, `docs/progress.md`.
- **Acceptance:**
  - 3-way verdict alignment: `grep -nE 'changes requested.*approve once the blockers are fixed|Verdict' skills/milestone-tasks/assets/review-prompt-template.md skills/milestone-tasks/references/write-review-prompt.md skills/milestone-tasks/references/run-review.md examples/url-shortener/docs/reviews/m1-01-review-prompt.md README.md` confirms all 5 files specify `approve` (0 blockers, 0 should-fix), `changes requested` (0 blockers, 1+ should-fix), and `approve once the blockers are fixed` (1+ blockers), and agree on the `Review` column and next step (including no re-review for should-fix-only vs. fresh re-review for blockers); ``grep -rn -E '0 blockers\)|0 blockers, or|depends on blockers|answer different questions|`approve` or `approve once' skills/ examples/ README.md docs/progress.md`` returned no stale 2-way phrasing.
  - `fix.md` step 3 backward-compatibility: `sed -n '5,11p' skills/milestone-tasks/references/fix.md` confirms step 3 accepts only `approve` (any capitalization/formatting, excluding `changes requested` and `approve once the blockers are fixed`) with 0 blockers and 0 should-fix as a clean approval, and routes `changes requested`, `approve once the blockers are fixed`, and any external/older `approve` listing a blocker or should-fix item to step 4.
  - `SKILL.md` byte size and preservation: `wc -c skills/milestone-tasks/SKILL.md` -> `6790 skills/milestone-tasks/SKILL.md` (< 7,000 bytes; 85 lines); all 7 headings, frontmatter, all 9 `references/` links, `[assets/](assets/)`, every Finish rule boundary (precedence, unset/deploy prompt, untrusted branches/forks, settled review, failure stop, deploy/force-push/release rules), fresh-context/on-demand loading rules, and Kickoff prefix table/fallback are preserved.
  - Validation and tests: `python3 scripts/validate.py` -> `Validation passed (58 markdown files checked).`, exit 0; `python3 -m unittest discover -s tests -v` -> `Ran 58 tests`, `OK`, exit 0.
- **Discoveries for next tasks:** `skills/milestone-tasks/SKILL.md` now sits at 6,790 bytes (1,210 bytes of headroom below 8,000), giving `m3-02`, `m3-03`, and `m3-05` comfortable room for Mode 3 plan-review routing, milestone archiving, and role-routing link updates. `docs/progress.md` still has `m1` gotchas that `m3-02` will prune; only the review-verdict and Mode 4 clean-approval bullets were updated here.
- **Open items:** None.

### 2026-12-29 — m3-01 review approved
- Independent reviewer verified `5bc3950..d6be31a` (PR #11): 0 blockers, 0 should-fix, 0 nits (none deferred). Verdict: **approve**.
