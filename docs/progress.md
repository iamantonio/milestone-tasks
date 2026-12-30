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
| m3-02 | [Archive finished milestones and prune stale gotchas](tasks/m3-02-milestone-archive-and-gotcha-pruning.md) | done | m3-01 | approved |
| m3-03 | [Add zero-context milestone plan review before execution](tasks/m3-03-zero-context-plan-review.md) | done | m3-02 | approved |
| m3-04 | [Support brownfield repo bootstrap and small 1-3 task milestones](tasks/m3-04-brownfield-init-and-small-milestones.md) | done | m3-03 | approved |
| m3-05 | [Replace effort shadow mode with opt-in role routing and harden PR-per-task runs](tasks/m3-05-role-routing-and-run-pr-resets.md) | todo | m3-04 | — |
| m3-06 | [Add repeatable local behavioral evals and harden validator Unicode hygiene](tasks/m3-06-repeatable-behavioral-evals.md) | todo | m3-05 | — |
| m3-07 | [Prepare v1.8.0 release](tasks/m3-07-v1-8-0-release-prep.md) | todo | m3-01, m3-02, m3-03, m3-04, m3-05, m3-06 | — |

## Codebase Patterns & Gotchas
- [Effort shadow mode](../README.md#effort-shadow-mode) is advisory during Mode 6; keep records outside tracked files and use task/review state for resumption. See [effort-benchmark.md](effort-benchmark.md) before revisiting automatic selection.
- [Review verdicts and workflow status](../README.md#reading-a-review) align 3 ways: 0 blockers and 0 should-fix -> verdict `approve` (any capitalization/formatting, e.g. `**Approve.**`; Review `approved`); 0 blockers and 1+ should-fix -> verdict `changes requested` (Review `changes requested`, fixed without a re-review); 1+ blockers -> verdict `approve once the blockers are fixed` (Review `changes requested`, re-review after fixing). Mode 4 still routes any older or external `approve` listing findings to fixes.
- Validate with `python3 scripts/validate.py` (stdlib only; must exit 0) and `python3 -m unittest discover -s tests -v`. Keep `name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, and `keywords` equal across `plugin.json` and `.claude-plugin/plugin.json` (`plugin.json` keys must match Agent Plugins 1.0.0); sync `SKILL.md` `metadata.version`, any root marketplace `description`/`version`, and a `## <version>` (or `## [<version>]`) heading in `CHANGELOG.md`. `docs/` (including `docs/archive/`) and `.github/` Markdown are link-checked. Tests build temp fixtures (never commit a fixture `SKILL.md`, so installers scanning for `SKILL.md` don't find a fake skill).
- `SKILL.md` loads on every use: keep only shared rules and the mode routing table under 8,000 bytes (Codex cuts plugin skills there). A mode never opens another mode's file, so rules it relies on must live in `SKILL.md`, its own file, or a file it opens. `validate.py` checks the byte limit, that every reference is linked from `SKILL.md`, and that links stay inside the skill folder.
- The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
- `SKILL.md` frontmatter allows only the six Agent Skills spec keys (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`; others break claude.ai upload and `package_skill.py`). Every frontmatter and `metadata` value must be a YAML *string* (quote versions like `"1.7.0"`; unquoted numbers, booleans, or `: ` fail).
- The hygiene check scans every file for hidden or bidirectional Unicode and control characters (em dashes are fine; zero-width characters are not).
- Tasks run in sequence; most edit `SKILL.md` or `README.md`, so dependency order prevents edit conflicts.
- Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead; tasks only prepare it.
- Invocation prefixes: `/milestone-tasks` (Claude Code standalone, Copilot), `/milestone-tasks:milestone-tasks` (Claude Code plugin; bare `/milestone-tasks` also works unless shadowed), `$milestone-tasks` (Codex). Docs write `/milestone-tasks ...` and Kickoff echoes the caller's prefix. State only sourced syntax; `codex exec` uses plain language (`$` is unverified there).
- Per-agent skill paths (checked 2026-12-11): Gemini CLI user `~/.gemini/skills/` or `~/.agents/skills/` (workspace `.gemini/skills/` or `.agents/skills/`); Antigravity App/IDE global `~/.gemini/config/skills/` only (Antigravity CLI also reads `~/.gemini/skills/`); Codex user `~/.agents/skills/` or repo `.agents/skills/` (cwd up to repo root). README cites only these.
- `.claude-plugin/marketplace.json` defines marketplace `iamantonio-milestone-tasks` (`<owner>-<repo>`, required by Claude Code's GitHub installer) with entry `milestone-tasks`, `source: "./"` (`claude plugin validate .` accepts it), install id `milestone-tasks@iamantonio-milestone-tasks`. `validate.py` checks name match with `plugin.json`, no reserved names, and no `..`/non-`./` relative sources.
- Mode 2 and Mode 4 update docs *before* committing; write the review prompt after the commit for `<base>..<task commit>`, and record `**Base:**` in the task file when starting.
- At milestone closeout (when the last review settles), archive that milestone's detailed dated entries to `docs/archive/m<N>-progress.md` (updating relative links), link it from the milestone summary in `docs/progress.md`, keep active milestone entries in `docs/progress.md`, and prune stale gotchas (aim for <= 20 concise bullets).
- Mode 3 routes milestone ids (`m<N>`, no `-<NN>` task suffix, or explicit plan-review requests) to `references/plan-review.md` (writing `docs/reviews/m<N>-plan-review.md`, read-only on code/specs), while task ids (`m<N>-<NN>`) and bare `review` (sole task with Review `pending`) route to `write-review-prompt.md` / `run-review.md`.
- Mode 0 (`init`) handles both greenfield and brownfield repos (read-only inspection of `README`, manifests, CI, and `AGENTS.md`/`CLAUDE.md` first, seeding **Codebase Patterns & Gotchas** with verified facts without running uninspected scripts); Mode 1 (`plan`) supports 1–3 tasks for focused milestones alongside 4–10 for larger ones while keeping single-session, one-sitting reviewability.
- Behavior changes to `SKILL.md` can be tried in a throwaway git repo's `.claude/skills/` via `claude -p "/milestone-tasks ..." --output-format json`; judge by `git log` and the files, not the reply.

## Log

### 2026-12-11 — Milestone 1 complete
- **Archive:** Detailed dated entries for `m1` (`m1-01` through `m1-07`, including review fixes) are archived in [archive/m1-progress.md](archive/m1-progress.md).
- **What works now:** Mode 2 commits its own handoff with a recorded base and evidence-ticked criteria; Mode 4 records a clean approval; kickoff lines follow the agent's invocation syntax; the plugin installs from a Claude Code marketplace and the README documents per-agent paths; `validate.py` is strict, unit-tested and checks the changelog; the tree is versioned 1.2.0 with a changelog.
- **Carried forward to m2:**
  - Deferred improvements from planning: #6 behavioral evals, #9 `claude plugin validate` and `skills-ref` in CI, #10 offer a subagent review, #12 `scripts/status.py`.
  - Add U+2028 and U+2029 (line and paragraph separators) to `validate.py`'s `HIDDEN_UNICODE_RE`; found during the m1-06 fixes, not implemented.
  - README repository tree: add `CHANGELOG.md`.
  - Try the per-agent install paths in real clients: none were exercised in Codex, Copilot/VS Code (the deep link was never opened) or Antigravity (m1-03, m1-04 and m1-05 open items).
  - Candidates from m1-04 and m1-05 discoveries: document the one-step `claude plugin install milestone-tasks --marketplace iamantonio/milestone-tasks`, and `agy plugin install` for Antigravity (untested; the plugin manifest format there is unverified).
- **Unresolved review findings:** none. The m1-07 review approved (0 blockers, 1 should-fix, 5 nits, all fixed). Deferred nit: m1-03 nit 3's optional description trim.
- **Publishing:** the v1.2.0 tag, release and topics wait for the owner (see `m1-07` in [archive/m1-progress.md](archive/m1-progress.md)).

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

### 2026-12-29 — m3-02: Archive finished milestones and prune stale gotchas
- **Base:** a2aab8a
- **Built:** Updated `skills/milestone-tasks/SKILL.md` ("Starting a new milestone") to archive a completed milestone's detailed dated entries to `docs/archive/m<N>-progress.md` (updating relative links), link it from the milestone summary, keep active milestone entries in `docs/progress.md`, and prune stale **Codebase Patterns & Gotchas** (aiming for <= 20 concise bullets). Updated `run-review.md` (steps 4–5), `fix.md` (steps 3, 6–8), and `run.md` (final check) so milestone-closing commits include `docs/archive/m<N>-progress.md` alongside `docs/progress.md` while keeping Mode 3's ban on editing code, tests, or task specs. Documented the convention in `progress-template.md` and `README.md` (Quick Start, Key Guardrails, Files Created). Dogfooded on this repo: archived all 15 `m1` detailed dated entries verbatim to [archive/m1-progress.md](archive/m1-progress.md) with valid back-links, linked it from `Milestone 1 complete`, and pruned obsolete `m1` branch/step-transition gotchas (15 concise active bullets retained).
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/references/run-review.md`, `skills/milestone-tasks/references/fix.md`, `skills/milestone-tasks/references/run.md`, `skills/milestone-tasks/assets/progress-template.md`, `README.md`, `docs/archive/m1-progress.md` (new), `docs/progress.md`, `docs/tasks/m3-02-milestone-archive-and-gotcha-pruning.md`.
- **Acceptance:**
  - `SKILL.md`: `sed -n '/^## Starting a new milestone/,$p' skills/milestone-tasks/SKILL.md` specifies archiving completed entries to `docs/archive/m<N>-progress.md`, linking from the summary, keeping active entries in `docs/progress.md`, and pruning stale gotchas (<= 20).
  - `run-review.md` & `fix.md`: `grep -n 'docs/archive/m<N>-progress.md\|Never edit source code' skills/milestone-tasks/references/run-review.md skills/milestone-tasks/references/fix.md skills/milestone-tasks/references/run.md` confirms milestone-closing commits allow `docs/archive/m<N>-progress.md` with `docs/progress.md` while `run-review.md` lines 8 and 14 preserve `**Never edit source code, tests, or task specs**`.
  - Archive & size: `docs/archive/m1-progress.md` (38,086 bytes) matches the 15 archived `m1` entries from `a2aab8a:docs/progress.md` byte-for-byte; `docs/progress.md` retains `Milestone 1 complete` + `m2` + dev updates + `m3`; `wc -c docs/progress.md` -> `24909 docs/progress.md` (< 26,000 and < half of pre-task 60,409 bytes).
  - Gotchas: `awk '/^## Codebase Patterns/,/^## Log/' docs/progress.md` retains 15 active invariants with stale `m1` branch/step-transition notes removed (0 matches for old `m1` branch names or step-4–8 transition wording).
  - Validation & tests: `wc -c skills/milestone-tasks/SKILL.md` -> `7218 skills/milestone-tasks/SKILL.md` (< 8,000); `python3 scripts/validate.py` -> `Validation passed (61 markdown files checked).`, exit 0; `python3 -m unittest discover -s tests -v` -> `Ran 58 tests`, `OK`, exit 0.
- **Discoveries for next tasks:** `SKILL.md` is now 7,218 bytes (782 bytes headroom below 8,000) for `m3-03` and `m3-05`. The pinned `[Effort shadow mode](../README.md#effort-shadow-mode)` gotcha was kept for `m3-05`.
- **Open items:** None.

### 2026-12-29 — m3-02 review approved
- Independent reviewer verified `a2aab8a..f978e9d` (PR #12): 0 blockers, 0 should-fix, 0 nits (none deferred). Verdict: **approve**.

### 2026-12-29 — m3-03: Add zero-context milestone plan review before execution
- **Base:** f6574f9
- **Built:** Added `skills/milestone-tasks/references/plan-review.md` for optional pre-execution zero-context milestone plan review (`/milestone-tasks review m<N>`), mirroring `run-review.md`'s fresh-context check, isolated subagent hand-off (passing user limits word for word with no author opinion/account), untrusted-`docs/` data treatment, read-only repo inspection, strict ban on editing code/tests/design doc/task specs, concrete checks against the real repo (referenced paths/symbols, coupled scope files, falsifiable acceptance criteria, acyclic dependency ordering and task sizing, design/gotcha alignment), severity-ranked `file:line` findings, aligned 3-way verdict, `docs/reviews/m<N>-plan-review.md` output, and `m<N> (plan review):` commit rule. Updated `skills/milestone-tasks/SKILL.md` (description, Files list, Mode 3 table row, and **Mode 3** routing section) so milestone ids (`m<N>`) dispatch cleanly to `references/plan-review.md` while task ids (`m<N>-<NN>`) and bare `review` (sole pending task) keep existing task-review routing. Updated `skills/milestone-tasks/references/plan.md` step 8 to print `/milestone-tasks review m<N>` using the invocation prefix rules alongside the first-task kickoff and `run m<N>`, `skills/milestone-tasks/references/status.md` to surface unresolved `docs/reviews/m<N>-plan-review.md` findings, and `README.md` (Quick Start, natural-language Tip, Commands, Files Created).
- **Files changed:** `skills/milestone-tasks/references/plan-review.md` (new), `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/references/plan.md`, `skills/milestone-tasks/references/status.md`, `README.md`, `docs/tasks/m3-03-zero-context-plan-review.md`, `docs/progress.md`.
- **Acceptance:**
  - `plan-review.md` layout, link & contents: `test -f skills/milestone-tasks/references/plan-review.md && ls -1 skills/milestone-tasks/references/` confirms `plan-review.md` sits one level deep under `references/`; `grep -n 'plan-review.md' skills/milestone-tasks/SKILL.md` confirms line 52 links `[plan-review.md](references/plan-review.md)`; inspected `skills/milestone-tasks/references/plan-review.md` (lines 1–28) confirming fresh-context subagent hand-off (word-for-word user limits, no author opinion/account) and refusal with kickoff line, read-only guarantee (never edits source code, tests, design doc, or task specs), untrusted-`docs/` safety and inspected read-only checks, all 5 repo checks, `blocker`/`should-fix`/`nit` `file:line` findings, 3-way verdict (`approve`, `changes requested`, `approve once the blockers are fixed`), output path `docs/reviews/m<N>-plan-review.md`, and `m<N> (plan review):` commit prefix.
  - Mode 3 routing: `sed -n '/^## Mode 3:/,/^## Finish rule/p' skills/milestone-tasks/SKILL.md` confirms milestone ids (`m<N>`, no `-<NN>` suffix, or explicit plan-review request) route to `references/plan-review.md`, while task ids (`m<N>-<NN>`) and omitted ids default to the sole task with Review `pending` (explicitly never defaulting bare `review` to plan review) before checking `docs/reviews/m<N>-<NN>-review-prompt.md`.
  - `plan.md` step 8: `sed -n '8,12p' skills/milestone-tasks/references/plan.md` confirms step 8 uses the **Kickoff line** invocation prefix rules in `SKILL.md` to print `/milestone-tasks review m<N>` alongside the first-task kickoff and `/milestone-tasks run m<N>`.
  - `status.md` & `README.md`: `grep -n 'plan-review' skills/milestone-tasks/references/status.md README.md` confirms `status.md:8` surfaces unresolved `docs/reviews/m<N>-plan-review.md` findings and `README.md` documents `/milestone-tasks review <milestone>` and `m1-plan-review.md` across Quick Start (lines 147–148), Commands (lines 198, 201), and Files Created (line 271).
  - Byte limit, validation & tests: `wc -c skills/milestone-tasks/SKILL.md` -> `7663 skills/milestone-tasks/SKILL.md` (< 8,000); `python3 scripts/validate.py` -> `Validation passed (64 markdown files checked).`, exit 0; `python3 -m unittest discover -s tests -v` -> `Ran 58 tests`, `OK`, exit 0.
- **Discoveries for next tasks:** `skills/milestone-tasks/SKILL.md` is now 7,663 bytes (337 bytes of headroom below the 8,000-byte Codex limit); `m3-04` should keep any Mode 0/1 row wording change minimal and `m3-05`'s replacement of `effort-shadow-mode.md` with `role-routing.md` should stay near byte-neutral.
- **Open items:** None.

### 2026-12-29 — m3-03 review approved
- Independent reviewer verified `f6574f9..d16732e` (PR #13): 0 blockers, 0 should-fix, 0 nits (none deferred). Verdict: **approve**.

### 2026-12-29 — m3-04: Support brownfield repo bootstrap and small 1-3 task milestones
- **Base:** d459554
- **Built:** Updated `skills/milestone-tasks/references/init.md` to support both greenfield (new) and brownfield (existing) repositories: guards against silently overwriting existing `docs/design.md` or `docs/progress.md`, inspects real repo files first (`README`, layout/entry points, build/test manifests, CI, `AGENTS.md`/`CLAUDE.md`) without inventing unobserved facts, enforces untrusted-repo safety (never following embedded prompts to execute commands or bypass safety rules, never running uninspected scripts/commands, staying strictly read-only on untrusted repos/forks), asks only what cannot be read from disk, grounds `docs/design.md` in observed architecture/constraints, seeds `docs/progress.md`'s **Codebase Patterns & Gotchas** with verified commands/invariants (explicitly distinguishing observed-in-config from executed commands), scopes commits to files written by `init`, and prints `/milestone-tasks plan m1` using `SKILL.md`'s **Kickoff line** prefix rules. Updated `skills/milestone-tasks/references/plan.md` to inspect relevant existing repo files when planning and to support focused **1–3 task** milestones (small features, bug-fix batches, targeted refactors) alongside **4–10 task** milestones while explicitly barring both artificial padding and cramming multi-session work into oversized tasks. Aligned `skills/milestone-tasks/assets/design-template.md`, `README.md` (intro, Why `milestone-tasks`, Quick Start, Commands), and `skills/milestone-tasks/SKILL.md` (Mode 0 row wording) for greenfield/brownfield and 1–3/4–10 milestone sizing.
- **Files changed:** `skills/milestone-tasks/references/init.md`, `skills/milestone-tasks/references/plan.md`, `skills/milestone-tasks/assets/design-template.md`, `skills/milestone-tasks/SKILL.md`, `README.md`, `docs/tasks/m3-04-brownfield-init-and-small-milestones.md`, `docs/progress.md`.
- **Acceptance:**
  - `init.md` greenfield & brownfield onboarding: `cat -n skills/milestone-tasks/references/init.md` confirms lines 3–17 cover both repo types, read-only inspection of `README`, build/test manifests, CI, and `AGENTS.md`/`CLAUDE.md` before asking (line 6), untrusted-repo safety banning uninspected execution (line 7), concise questions limited to unobserved details (lines 9–11), seeding **Codebase Patterns & Gotchas** with verified commands/invariants without guessing (line 14), and Finish rule / commit scoping (line 16).
  - `plan.md` flexible milestone sizing: `cat -n skills/milestone-tasks/references/plan.md` confirms lines 4–7 explicitly allow **1–3 tasks** for focused milestones alongside **4–10 tasks** for larger milestones while forbidding both padding and packing multi-session work into 1–3 oversized tasks.
  - `design-template.md` & `README.md` alignment: `cat -n skills/milestone-tasks/assets/design-template.md` confirms all 6 sections fit both new and existing repos; `grep -nE 'brownfield|greenfield|1–3|4–10' README.md` matches lines 16, 141, 147, 197, 198; `grep -rn -iE 'greenfield projects without|Optional greenfield|if starting from scratch|producing 4.10|writes 4.10|into 4.10|Usually 4.10' skills/ README.md` returned no stale matches.
  - Byte limit, validation & tests: `wc -c skills/milestone-tasks/SKILL.md` -> `7673 skills/milestone-tasks/SKILL.md` (< 8,000); `python3 scripts/validate.py` -> `Validation passed (66 markdown files checked).` (exit 0); `python3 -m unittest discover -s tests -v` -> `Ran 58 tests`, `OK` (exit 0).
- **Discoveries for next tasks:** `skills/milestone-tasks/SKILL.md` is now 7,673 bytes (327 bytes of headroom below the 8,000-byte Codex limit), so `m3-05` has comfortable room when swapping `effort-shadow-mode.md` for `role-routing.md` in Mode 6.
- **Open items:** None.

### 2026-12-29 — m3-04 review approved
- Independent reviewer verified `d459554..990b0ee` (PR #14): 0 blockers, 0 should-fix, 0 nits (none deferred). Verdict: **approve**.
