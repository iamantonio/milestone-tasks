# Project Progress

Design docs: [docs/improvements-research.md](improvements-research.md), and [docs/m4-design.md](m4-design.md) for `m4`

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
| m3-05 | [Replace effort shadow mode with opt-in role routing and harden PR-per-task runs](tasks/m3-05-role-routing-and-run-pr-resets.md) | done | m3-04 | approved |
| m3-06 | [Add repeatable local behavioral evals and harden validator Unicode hygiene](tasks/m3-06-repeatable-behavioral-evals.md) | done | m3-05 | fixes applied |
| m3-07 | [Prepare v1.8.0 release](tasks/m3-07-v1-8-0-release-prep.md) | done | m3-01, m3-02, m3-03, m3-04, m3-05, m3-06 | approved |
| m4-01 | [Stop `run` and `next` on unresolved plan-review blockers](tasks/m4-01-plan-review-gate.md) | done | none | fixes applied |
| m4-02 | [Move milestone closeout into its own reference file](tasks/m4-02-closeout-reference.md) | done | m4-01 | approved |
| m4-03 | [Review the finished milestone as a whole](tasks/m4-03-milestone-review.md) | done | m4-02 | fixes applied |
| m4-04 | [Make reviewers show how they tried to break the work](tasks/m4-04-stricter-reviews.md) | done | m4-03 | fixes applied |
| m4-05 | [Settle open questions before writing a plan](tasks/m4-05-ask-before-planning.md) | done | m4-04 | fixes applied |
| m4-06 | [Require a failing test first and the full suite last](tasks/m4-06-test-first-full-suite.md) | done | m4-05 | fixes applied |
| m4-07 | [Prepare v1.9.0 release](tasks/m4-07-v1-9-0-release-prep.md) | done | m4-01, m4-02, m4-03, m4-04, m4-05, m4-06 | changes requested |

## Codebase Patterns & Gotchas
- [Role routing](../README.md#role-routing-optional) during Mode 6 (`run.md`, `references/role-routing.md`) is strictly opt-in via user-set `**Role settings:**` or per-run instructions (host defaults apply otherwise; ignored on untrusted branches/forks/clones; unsupported or unavailable requested models/efforts stop and report rather than silently falling back; see [effort-benchmark.md](effort-benchmark.md)). Under PR-per-task Finish rules, `run.md` confirms the PR merged, switches to the target branch, fast-forwards (`git pull --ff-only`), and requires an empty `git status --short` before launching the next `todo` task.
- [Review verdicts and workflow status](../README.md#reading-a-review) align 3 ways: 0 blockers and 0 should-fix -> verdict `approve` (any capitalization/formatting, e.g. `**Approve.**`; Review `approved`); 0 blockers and 1+ should-fix -> verdict `changes requested` (Review `changes requested`, fixed without a re-review); 1+ blockers -> verdict `approve once the blockers are fixed` (Review `changes requested`, re-review after fixing). Mode 4 still routes any older or external `approve` listing findings to fixes. Every report has the sections Verification (**Checks run** in a plan review), Probes, Findings, Verdict, in that order. `review-prompt-template.md`, `write-review-prompt.md`, `run-review.md`, `plan-review.md` and `milestone-review.md` each define them, with the same rules for probes: change all five together (`test_review_files_agree_on_the_report_sections` checks the order only). The **Tests:** check is the same line, word for word, in the first three of them (`test_review_files_agree_on_the_tests_check`). The example's review prompt (`examples/url-shortener/`) copies the template's rules, checks and output format: update it too, because tests check only the order of its sections.
- Validate with `python3 scripts/validate.py` (stdlib only; must exit 0), `python3 -m unittest discover -s tests -v`, and `python3 evals/run_evals.py --dry-run` (also exercised by `tests/test_validate.py`). Keep `name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, and `keywords` equal across `plugin.json` and `.claude-plugin/plugin.json` (`plugin.json` keys must match Agent Plugins 1.0.0); sync `SKILL.md` `metadata.version`, any root marketplace `description`/`version`, and a `## <version>` (or `## [<version>]`) heading in `CHANGELOG.md`. `docs/` (including `docs/archive/`), `.github/`, and `evals/` Markdown are link-checked. Tests and evals build temp fixtures dynamically (never commit a fixture `SKILL.md`, so installers scanning for `SKILL.md` don't find a fake skill).
- `SKILL.md` loads on every use: keep only shared rules and the mode routing table under 8,000 bytes (Codex cuts plugin skills there). A mode never opens another mode's file, so rules it relies on must live in `SKILL.md`, its own file, or a file it opens. `validate.py` checks the byte limit, that every reference is linked from `SKILL.md`, and that links stay inside the skill folder.
- The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill, `scripts/`, `tests/`, or `evals/`.
- `SKILL.md` frontmatter allows only the six Agent Skills spec keys (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`; others break claude.ai upload and `package_skill.py`). Every frontmatter and `metadata` value must be a YAML *string* (quote versions like `"1.8.0"`; unquoted numbers, booleans, or `: ` fail).
- The hygiene check scans every file (splitting on `\n` rather than `str.splitlines()` so `U+2028`/`U+2029` and `\x0b`/`\x0c` are not stripped) for hidden, line/paragraph-separator (`U+2028`/`U+2029`), or bidirectional Unicode and control characters (em dashes and CRLF are fine; zero-width characters are not).
- Tasks run in sequence; most edit `SKILL.md` or `README.md`, so dependency order prevents edit conflicts.
- Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead; tasks only prepare it.
- Invocation prefixes: `/milestone-tasks` (Claude Code standalone, Copilot), `/milestone-tasks:milestone-tasks` (Claude Code plugin; bare `/milestone-tasks` also works unless shadowed), `$milestone-tasks` (Codex). Docs write `/milestone-tasks ...` and Kickoff echoes the caller's prefix. State only sourced syntax; `codex exec` uses plain language (`$` is unverified there).
- Per-agent skill paths (checked 2026-12-11): Gemini CLI user `~/.gemini/skills/` or `~/.agents/skills/` (workspace `.gemini/skills/` or `.agents/skills/`); Antigravity App/IDE global `~/.gemini/config/skills/` only (Antigravity CLI also reads `~/.gemini/skills/`); Codex user `~/.agents/skills/` or repo `.agents/skills/` (cwd up to repo root). README cites only these.
- `.claude-plugin/marketplace.json` defines marketplace `iamantonio-milestone-tasks` (`<owner>-<repo>`, required by Claude Code's GitHub installer) with entry `milestone-tasks`, `source: "./"` (`claude plugin validate .` accepts it), install id `milestone-tasks@iamantonio-milestone-tasks`. `validate.py` checks name match with `plugin.json`, no reserved names, and no `..`/non-`./` relative sources.
- Mode 2 and Mode 4 update docs *before* committing; write the review prompt after the commit for `<base>..<task commit>`, and record `**Base:**` in the task file when starting. The rules for a failing test first, its exemptions, where that test goes, the user's answer to a question and the full test command are in both `task.md` and `fix.md` (steps 4 and 5), and in short in `plan.md` (step 6), the task and progress templates and the **Tests:** check: change them together. Only an out-of-scope fix for a failing test: checkpoint first, then the question.
- The milestone closeout rules (summary, archive, gotcha pruning) live only in `references/closeout.md`. A milestone of two or more tasks closes when its milestone review settles (`milestone-review.md` step 6, or **Fix a milestone review** in `fix.md`), a one-task milestone when its task review settles (`run-review.md` step 5, `fix.md` steps 3 and 6). The commit that settles it includes the archive. The heading `### <date> — Milestone <N> complete` marks a milestone as closed: don't change its form.
- Mode 3 routes `review m<N>` by the state of its tasks: one not `done` -> `plan-review.md`; all `done` and settled -> `milestone-review.md` (row `m<N>`, report `docs/reviews/m<N>-review.md`); all `done` but one not settled -> no review, only that task's command. Task ids (`m<N>-<NN>`) go to `write-review-prompt.md` / `run-review.md`. Bare `review` takes the sole row with Review `pending`, which can be `m<N>`.
- When a milestone counts as closed and when its review is due is defined once, in **Mode 3** of `SKILL.md`. The **Unfinished milestone review** block (next step, fix limit, accepted blockers) is repeated word for word in `task.md`, `plan.md` and `status.md`: change all three together, and check `run.md`, `fix.md` and `milestone-review.md` for the same rule in their own words. The fix limit applies only while the `m<N>` row says `changes requested`: with `pending`, the report still lists the blocker that was just fixed, until the re-review replaces it.
- Mode 0 (`init`) handles both greenfield and brownfield repos (read-only inspection of `README`, manifests, CI, and `AGENTS.md`/`CLAUDE.md` first, seeding **Codebase Patterns & Gotchas** with verified facts without running uninspected scripts); Mode 1 (`plan`) supports 1–3 tasks for focused milestones alongside 4–10 for larger ones while keeping single-session, one-sitting reviewability. `plan` writes nothing before the user's yes, unless the request or the launching agent says that no one can answer; then its own choices are marked `Assumption:` and the user's `Decisions:`. `plan.md`, `plan-review.md`, `progress-template.md` and the evals (`labeled_items`) depend on these exact labels. An assumed **Finish rule** is marked in its own line, `commit only (assumed)`: that line alone says whether the rule is unset, not a plan entry. An approval for a deploy is never assumed.
- Behavior changes to `SKILL.md` can be tested with `python3 evals/run_evals.py --dry-run` (fixture/assertion self-check, zero LLM calls) and locally against real CLIs via `python3 evals/run_evals.py --agent claude` (copies the skill to a temp repo's `.claude/skills/`) or `--agent codex` (`.agents/skills/`); judge by `git log` and the files, not the reply. The one exception is a correct stop, which leaves nothing on disk: those scenarios also check `ctx.final_reply`, the agent's last message only. The review prompt in the fixtures is filled in from the template of the skill being tested; a new or changed placeholder needs a change in `REVIEW_PROMPT_M1_01_PARTS`. A check that needs two facts about one defect must find both in the same finding (`split_findings`), not anywhere in the report. Never name an empty input in the template's **Try to break it** section: that is the defect `review-unnamed-input` plants. The `m1-01` entry in the `next-*` fixtures quotes no failing run on purpose, because an agent could copy it from there; only the fixtures for reviews of `m1-01` do.
- An unresolved plan-review `blocker` stops `run`, `next` and `<task id>` while a task of the milestone isn't `done`. The definition of "unresolved" is repeated word for word in `run.md`, `task.md`, `status.md` and `plan-review.md`, because a mode never opens another mode's file: change all four together.
- Under a Finish rule with a pull request per task, instructions must not commit on the local target branch: after a squash or rebase merge, the `git pull --ff-only` that `run.md` requires exits 128. Commit on the branch the pull request comes from. Judge "merged" by the pull request: after a squash merge, `git branch --no-merged` still lists the branch.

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

### 2026-12-29 — Milestone 3 complete
- **Archive:** Detailed dated entries for `m3` (`m3-01` through `m3-07`, including reviews and fixes) are archived in [archive/m3-progress.md](archive/m3-progress.md).
- **What works now:** 3-way review verdicts align with `Review` status (`approve`, `changes requested`, `approve once the blockers are fixed`) while Mode 4 stays backward-compatible with older/external reviews; `skills/milestone-tasks/SKILL.md` sits at 7,680 bytes (under Codex's 8,000-byte limit); milestone closeouts archive detailed entries to `docs/archive/m<N>-progress.md` and prune stale gotchas (applied to `m1` and `m3`); optional zero-context milestone plan review (`/milestone-tasks review m<N>`) audits planned specs read-only against the real repo and is surfaced by `plan` and `status`; Mode 0 (`init`) supports brownfield and greenfield onboarding without running uninspected commands, and Mode 1 (`plan`) supports focused 1–3 task milestones alongside 4–10 task ones; Mode 6 (`run`) replaces effort shadow mode and TSV logging with strictly opt-in per-role model/effort routing and enforces post-PR-merge target-branch fast-forward resets; `evals/run_evals.py` adds 7 repeatable local behavioral eval scenarios with zero-LLM `--dry-run` checks; `scripts/validate.py` rejects `U+2028`/`U+2029` line/paragraph separators and link-checks `evals/` with 68 unit tests in `tests/test_validate.py`; and `v1.8.0` manifests, `CHANGELOG.md`, `SECURITY.md`, and `README.md` are synchronized and validated (`validate.py`, unit tests, `--dry-run` evals, `claude plugin validate .`).
- **Carried forward to m4:**
  - Optional pre-tag live local behavioral eval runs (`python3 evals/run_evals.py --agent claude` and `--agent codex`).
  - Deferred items from `m1`: authoritative `claude plugin validate` / `skills-ref` in CI, optional `scripts/status.py` (only if behavioral evals show `next`/`status` drifting), real-client install checks in Codex, Copilot/VS Code, and Antigravity, and verifying one-step `claude plugin install` / `agy plugin install`.
- **Unresolved review findings:** none. `m3-01` through `m3-05` and `m3-07` were approved cleanly (`m3-07` verified `5bb5a53..d3553bb`, PR #17: 0 blockers, 0 should-fix, 0 nits; [full review](reviews/m3-07-review.md)), and `m3-06`'s 2 should-fix and 1 nit were all fixed.
- **Publishing:** the `v1.8.0` tag and GitHub release wait for the owner (exact copy-pasteable commands in `m3-07` inside [archive/m3-progress.md](archive/m3-progress.md); update the `## 1.8.0 - 2026-12-29` date in `CHANGELOG.md` if tagged on a later date).

### 2026-12-30 — Milestone 4 planned
- Split `m4` into 7 dependency-ordered tasks under `docs/tasks/`, targeting `v1.9.0`. The user approved five changes from a comparison with seven similar projects; [m4-design.md](m4-design.md) holds the findings, the shared decisions (D1 to D6) and the constraints.
  - `m4-01`: `run` and `next` stop on unresolved plan-review blockers.
  - `m4-02`: closeout rules move out of `SKILL.md`, which has only 320 bytes free. No behavior change; it makes room for `m4-03`.
  - `m4-03`: a final review of the whole milestone before it closes, by hand and in `run`.
  - `m4-04`: reviewers start sceptical and record how they tried to break the work.
  - `m4-05`: `plan` settles open questions and shows the breakdown before writing files.
  - `m4-06`: a failing test first for behavior changes, and the full suite last.
  - `m4-07`: `v1.9.0` release prep (owner publishes).
- **Order:** the plan-review stop goes first because it is small and fixes a live gap. The rest run in sequence because they edit the same files.
- **Not confirmed by the user:** decisions D1 to D6 are planning defaults, and `m4-02` and `m4-07` support the five approved changes. Live evals make paid model calls, so each spec accepts `[unverified]` with a reason.
- **Still deferred:** from the `m3` carry-forward, `claude plugin validate` and `skills-ref` in CI, `scripts/status.py`, and real-client install checks.
- `v1.8.0` was tagged and released on 2026-12-30, which settles the open publishing item in the Milestone 3 summary.
- The existing **Finish rule** stays in effect.

### 2026-12-30 — m4 plan review
- Reviewed the `m4` plan at `189e184`: 0 blockers, 5 should-fix (`m4-03` two, `m4-04` two, `m4-05` one), 6 nits. Verdict: changes requested ([full review](reviews/m4-plan-review.md)).

### 2026-12-30 — m4 plan revised after its review
- Resolved all 5 should-fix findings and 6 nits of the [plan review](reviews/m4-plan-review.md) in [m4-design.md](m4-design.md) and the task specs. The number, order and dependencies of the tasks didn't change.
  - **Should-fix 1 (`m4-05`, D5):** no one can answer only when the request, or the agent that launched the session, says so. A plain `claude -p` plan prints its questions and writes nothing.
  - **Should-fix 2 (`m4-03`, D3):** `task.md` and `plan.md` are in scope. `next` prints the milestone review or fix that is due, and `plan` stops on one unless the user says to go on.
  - **Should-fix 3 (`m4-04`, D4):** reviewers check their own report for the Probes section before recording or merging anything. `run` stops on a report without one instead of starting a second reviewer.
  - **Should-fix 4 (`m4-04`):** the eval's review prompt is built from the template of the skill being tested, so old and new runs each get their own.
  - **Should-fix 5 (`m4-03`, D3):** the milestone summary has a fixed heading, `### <date> — Milestone <N> complete`, and older closed milestones are still recognized.
  - **Nits:** 1 and 4 in `m4-01`, 2 and 3 in `m4-03`, 5 in `m4-05`, 6 in `m4-06`. For nit 1, `m4-01` has the evals check the agent's final reply, which makes the suggested `Scenario` field unnecessary.
- **Not confirmed by the user:** the new choices in D3, D4 and D5 are planning defaults, like the rest. These edits haven't had an independent review.

### 2026-12-30 — m4 plan review (second)
- Reviewed the revised `m4` plan at `5b0a245`: 0 blockers, 3 should-fix (`m4-01`, `m4-03`, `m4-06`), 5 nits. All findings of the first review are resolved. Verdict: changes requested ([full review](reviews/m4-plan-review.md)).

### 2026-12-30 — m4 plan revised after its second review
- Resolved all 3 should-fix findings and 5 nits of the second [plan review](reviews/m4-plan-review.md) in [m4-design.md](m4-design.md) and the task specs. The number, order and dependencies of the tasks didn't change.
  - **Should-fix 1 (`m4-03`, D3):** every fix of a blocker gets its own re-review. After the first milestone fix, a remaining blocker needs the user's choice: another fix, or a dated entry that accepts it. If nothing else is open, accepting it sets `fixes applied` and closes the milestone.
  - **Should-fix 2 (`m4-01`):** `next-blocked-by-plan-review` accepts the command and the plain-language form of the review request. It rejects `review m1-01`, which a plain search for `review m1` would have let through.
  - **Should-fix 3 (`m4-06`):** `next-full-suite` also requires unchanged out-of-scope files, status `in progress` or `blocked`, and a new checkpoint entry that names the broken test.
  - **Nit 1 (`m4-01`, `m4-03`, constraints):** step numbers that other files point at stay the same.
  - **Nit 2 (`m4-03`):** `task.md` and `fix.md` also use the definition of a closed milestone.
  - **Nit 3 (`m4-01`, `m4-03`, D1, D3):** a plan-review blocker stops work only while a task isn't `done`. When all are `done` but a task review isn't settled, `review m<N>` names that review instead of reviewing the plan.
  - **Nit 4 (`m4-05`, D5):** an unattended `plan` still stops when a review or fix of the previous milestone is due, unless the request says to go on.
  - **Nit 5 (`m4-03`):** the task stays whole and names a good checkpoint. A smaller task before it would touch most of the same files twice.
- **Not confirmed by the user:** the new choices in D1, D3 and D5 are planning defaults, like the rest. These edits haven't had an independent review.

### 2026-12-30 — m4-01: Stop `run` and `next` on unresolved plan-review blockers
- **Base:** d7e7a2e
- **Built:** `run`, `next` and `<task id>` now read a saved plan review before they change anything, and stop on an unresolved `blocker` (D1 in [m4-design.md](m4-design.md#d1-a-plan-review-blocker-stops-work-a-should-fix-doesnt)). They name it, print the `review m<N>` request and say how to clear it. If the user accepts every unresolved blocker, the session records the dated entry and commits it on its own.
  - `task.md` extends step 2, so its step numbers didn't change. `run.md` has a new step 2 in **Before starting**, ahead of the step that can commit leftover review prompts; the old steps 2 and 3 are now 3 and 4, and nothing else points at them.
  - `status.md` and `plan-review.md` use the same definition of "unresolved". `status` leaves out the plan review of a milestone whose tasks are all `done`.
  - The evals can check the agent's last message (`extract_final_reply`, `ctx.final_reply`). The new scenario `next-blocked-by-plan-review` uses it, and `next-task-handoff` now contains a plan review with an open should-fix.
- **Choices the spec left open:**
  - If the user accepts only some of the unresolved blockers, the session stops and records nothing, because a stop must not change files.
  - `run` records an acceptance right before the first subagent starts, on the branch that subagent starts from. Any earlier, and a resumed pull-request run could commit it to a branch that is already merged.
  - Under a pull request per task, `next` and `<task id>` commit the acceptance on the task's branch.
- **Files changed:** `skills/milestone-tasks/references/` (`run.md`, `task.md`, `plan-review.md`, `status.md`), `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/tasks/m4-01-plan-review-gate.md`, `docs/progress.md`.
- **Acceptance:**
  - Mode files (criteria 1 to 5): `grep -cF` for the shared definition -> `1` in each of `run.md`, `task.md`, `status.md` and `plan-review.md`. Each required statement was then found in `run.md` and `task.md` with `grep -c`, and the eight starting states in the task's review focus were followed through both files by hand.
  - Final reply (criterion 6): `test_evals_final_reply_is_only_the_last_message` and `test_evals_live_run_passes_the_final_reply_to_assertions` -> `ok`. The second runs the live path with a script standing in for `claude` and `codex`. Codex's event names come from its source; Claude's two JSON shapes were seen by running the CLI against an unreachable address, with no model call.
  - Scenario, reply forms and fixture (criteria 7 to 9): `test_evals_next_blocked_by_plan_review_assertions` and `test_evals_milestone_review_request_forms` -> `ok`; `python3 evals/run_evals.py --dry-run` -> `8/8 passed`, also with `--agent codex`.
  - The new tests fail when the code is broken on purpose: reply not passed on, whole output passed on, task ids accepted, an older turn's reply kept.
  - Checks (criterion 10): `python3 scripts/validate.py` -> `Validation passed (85 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 72 tests`, `OK`; the dry run as above. All exit 0.
  - Live eval (criterion 11): `[unverified]`. `python3 evals/run_evals.py --agent claude --scenario next-blocked-by-plan-review --scenario next-task-handoff` makes paid model calls, which the user hasn't approved for this run.
- **Discoveries for next tasks:**
  - `m4-05` can check a reply by setting `ctx.final_reply` in `simulate_pass`. `check_nothing_changed(ctx, label)` covers "no commit, no file change", and `commit_plan_review` adds a plan review to a fixture.
  - `asks_for_milestone_review` ignores mentions such as "the plan review for m1", because a reply that only reports the review isn't asking for a new one.
  - `m4-03` changes what `review m<N>` means once all tasks are `done`. The check here is skipped in that state, so the two don't meet.
- **Open items:** no agent has followed the new instructions yet, because the live eval wasn't run. Like plan commits, an acceptance that `run` commits to a local target branch makes `git pull --ff-only` fail if the task's pull request is then squash-merged; the run stops and reports it.

### 2026-12-30 — m4-01 review
- Reviewed `d7e7a2e..13442f8` (PR #18): 0 blockers, 2 should-fix, 1 nit. Verdict: changes requested ([full review](reviews/m4-01-review.md)).

### 2026-12-30 — m4-01 (fix)
- Fixed all findings of the [review](reviews/m4-01-review.md) of `d7e7a2e..13442f8`: 0 blockers, 2 should-fix, 1 nit. Previous head: `c1f3252`. No blocker, so no re-review.
- **Should-fix 1 (acceptance committed on the target branch):** when the Finish rule opens a pull request per task and the first subagent will create the task's branch, `run` no longer commits the acceptance itself. It passes the user's words on to that Mode 2 subagent, which records them on the task's branch, and then checks that the entry is there. `task.md` now says that an acceptance passed on this way counts as the user's. In every other case `run` still commits the entry on the branch the subagent starts from. This replaces the squash-merge open item in the `m4-01` entry above.
- **Should-fix 2 (partial acceptance):** `run.md` and `task.md` now have the session say that nothing was recorded, name every unresolved blocker again, and say that the next command has to accept them all, except any that a new plan review no longer lists. The first stop message, `plan-review.md` and the README also say to accept them all in one command.
- **Nit 1 (`asks_for_milestone_review`):** task ids written with a Unicode hyphen or an en dash are rejected, with two new test cases. The docstring names the two limits that stay: negation is ignored, and "re-run the plan review for m1" isn't matched.
- **Files changed:** `skills/milestone-tasks/references/` (`run.md`, `task.md`, `plan-review.md`), `README.md`, `evals/run_evals.py`, `tests/test_validate.py`, `docs/progress.md`.
- **Verified after the last edit:**
  - Merge types, in throwaway repositories with a bare remote: with the entry on the target branch, `git pull --ff-only` exits 0 after a merge commit and 128 after a squash or rebase merge. With the entry on the task's branch it exits 0 after all three, and `main` has the entry.
  - Criteria 1 to 5: `grep -cF` finds the shared definition once in each of the four mode files, and each required statement once in `run.md` and `task.md`. The starting states in the review's table were followed through the changed text by hand.
  - Criteria 6 to 9: the tests named in the `m4-01` entry -> `ok`. With the old pattern put back, `test_evals_milestone_review_request_forms` fails on both new cases.
  - Criterion 10: `python3 scripts/validate.py` -> `Validation passed (87 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 72 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `8/8 passed`, also with `--agent codex`.
  - Criterion 11: still `[unverified]`. The user hasn't approved paid model calls, so no agent has followed these instructions yet.

### 2026-12-30 — m4-02: Move milestone closeout into its own reference file
- **Base:** 6a038e5
- **Built:** the closeout rules moved from the **Starting a new milestone** section of `SKILL.md` to `references/closeout.md` (D2 in [m4-design.md](m4-design.md#d2-milestone-closeout-lives-in-its-own-file)). A session opens that file only when it settles a milestone's last review: at step 5 of `run-review.md`, or at step 3 or 6 of `fix.md`.
  - The three rules (summary, archive, gotcha pruning) moved word for word, and so did the condition for closing. New text says which steps use the file, that the calling mode's own commit includes the archive, and to change nothing if the condition isn't met. "Then tell the user" is now "When that mode ends, tell the user", so the session finishes its commit and the **Finish rule** first.
  - `run-review.md` and `fix.md` no longer repeat the rules. Their step numbers and commit steps didn't change.
  - `SKILL.md` names `closeout.md` in the Mode 3 and Mode 4 rows, and its **Files** list now has `docs/archive/m<N>-progress.md`.
  - `README.md` didn't need a change: nothing in it names the old section, and its repository tree lists `references/` as a folder.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/references/` (`closeout.md` new, `run-review.md`, `fix.md`), `docs/tasks/m4-02-closeout-reference.md`, `docs/progress.md`.
- **Acceptance:**
  - Rules (criterion 1): each of the three bullets and the condition from `git show 6a038e5:skills/milestone-tasks/SKILL.md`, searched for in `closeout.md` with `grep -cF` -> `1` each. `grep -cF 'tell the user to open a new session for'` -> `1`.
  - Old name (criterion 2): `grep -rn "Starting a new milestone" skills README.md` -> no output, exit 1.
  - Same steps, same commit (criterion 3): `grep -c '(closeout.md) now'` -> `1` in `run-review.md` (step 5) and `2` in `fix.md` (steps 3 and 6), each saying "before you commit". `git diff 6a038e5 -- skills/milestone-tasks/references` shows no change to the commit instructions that include the archive. By hand, these cases reach `closeout.md`: last review approved, last clean approval recorded by `fix`, last should-fix-only fix. These don't: changes requested, a fixed blocker (`pending`), and an approval while other tasks are unfinished.
  - Size (criterion 4): `wc -c skills/milestone-tasks/SKILL.md` -> `7239`.
  - Checks (criterion 5): `python3 scripts/validate.py` -> `Validation passed (88 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 72 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `8/8 passed`. All exit 0.
- **Discoveries for next tasks:**
  - `m4-03` has 760 bytes left in `SKILL.md` (7,239 of a required 7,999 or less). Its new mode table entries and routing have to fit in that.
  - `m4-03` changes who closes a milestone, so it must also update the first line of `closeout.md`, which lists the calling steps, and the Mode 3 and Mode 4 rows of `SKILL.md`.
  - Only sessions that settle a last review see the closeout rules now. Before, every session had them, because `SKILL.md` always loads. No mode told a `plan` or `next` session to close a milestone that was left open, so no written step is lost. In `m4-03`, `plan` and `next` have to point to the review that is due.
- **Open items:** no agent has followed the new pointers yet. No eval scenario closes a milestone, and live evals make paid model calls, which the user hasn't approved for this run. `milestone-review-clean` in `m4-03` will be the first scenario to cover a closeout.

### 2026-12-30 — m4-02 review approved
- Reviewed `6a038e5..d017945` (PR #19): 0 blockers, 0 should-fix, 2 nits. Verdict: approve ([full review](reviews/m4-02-review.md)). Deferred nits, both in files `m4-03` changes: `run`, `next` and `status` no longer see what a milestone summary contains or that `plan m<N+1>` comes after a closed milestone (`run.md:41`); "go back to it" in `closeout.md:3` can skip the end of `fix.md` step 6.

### 2026-12-30 — m4-03: Review the finished milestone as a whole
- **Base:** bb84ad3
- **Built:** a milestone of two or more tasks now closes only after an independent session has reviewed it as a whole (D3 in [m4-design.md](m4-design.md#d3-the-milestone-review-comes-before-closeout)). It works by hand (`review m<N>`, `fix m<N>`) and at the end of `run`.
  - `milestone-review.md` (new) holds the review: what is needed according to the files, the diff range, the checks across tasks, the re-review of a fix, the report and the `m<N>` row.
  - `SKILL.md`, **Mode 3**, picks the file for `review m<N>` by the state of the tasks. It also defines once when a milestone is closed, including the older forms, and when its review is due.
  - `fix.md` has a separate section, **Fix a milestone review**. It records accepted blockers, checks the fix limit, fixes all findings in one session, and logs the range for the re-review.
  - `closeout.md` closes after the milestone review, or after the task review of a one-task milestone. It requires the heading `### <date> — Milestone <N> complete` and changes nothing if the milestone was closed before.
  - `next` (with no ready task), `plan` and `status` name the review or fix that is due. `run` starts it, resumes it and reports it.
  - Two eval scenarios: `milestone-review-seam` and `milestone-review-clean`.
  - Both nits of the [m4-02 review](reviews/m4-02-review.md) are fixed: `run.md` says what a milestone summary contains, `task.md` and `status.md` print `plan m<N+1>` once everything is closed, and `closeout.md` sends the session back to the rest of its own step.
- **Choices the spec left open:**
  - An `m<N>` row with Review `pending` or `changes requested` counts as unfinished even on a closed milestone, so a review the user asked for again also has a next step. It doesn't close the milestone a second time.
  - If the row is settled but the milestone isn't closed, `review m<N>` only does the closeout that was left out.
  - `review m<N>` doesn't review again while its findings wait for a fix, unless the user explicitly asks for a new review.
  - `fix m<N>` records the blockers the user accepts even if others are still open. A plan review's blockers must still all be accepted in one command.
  - Under a pull request rule, `m<N>-review-2` is used if a merged branch already has the name `m<N>-review`.
  - The seam scenario also requires the report to name both keys (`cents` and `amount`), so that finding something else doesn't pass it.
- **Files changed:** `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/references/` (`milestone-review.md` new, `closeout.md`, `fix.md`, `plan.md`, `plan-review.md`, `role-routing.md`, `run.md`, `run-review.md`, `status.md`, `task.md`), `skills/milestone-tasks/assets/progress-template.md`, `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `SECURITY.md`, `docs/tasks/m4-03-milestone-review.md`, `docs/progress.md`.
- **Acceptance:**
  - Mode files (criteria 1 to 11): each required statement was searched for with `grep -cF` in the files the criterion names and found. The **Unfinished milestone review** block has the same checksum in `task.md`, `plan.md` and `status.md`. The states in the review focus were followed by hand through `status`, `review`, `fix`, `next`, `plan` and `run`.
  - Range (criterion 2), in a throwaway repository with two squash-merged tasks and a commit of another milestone between them: `git merge-base --octopus` with both bases -> the base of `m1-01`; the parent of the oldest `m1-` commit -> the same commit; `git log --oneline` lists the foreign commit; `git log -1 --format=%h --grep='^m1 (milestone fix):'` -> the fix commit.
  - Pull request rule: with the review, fix and closeout on one branch, `git pull --ff-only` on the target branch exits 0 after a squash, a rebase and a merge commit.
  - Scenarios (criterion 12): `test_evals_milestone_review_assertions` -> `ok`. It changes one thing at a time in a correct review and checks that exactly that is reported.
  - Checks (criterion 13): `wc -c skills/milestone-tasks/SKILL.md` -> `7808`; `python3 scripts/validate.py` -> `Validation passed (91 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 73 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `10/10 passed`, also with `--agent codex`. All exit 0.
  - Live eval (criterion 14): `[unverified]`. `python3 evals/run_evals.py --agent claude --scenario milestone-review-seam --scenario milestone-review-clean --scenario plan-review-defects` makes paid model calls, which the user hasn't approved for this run.
- **Discoveries for next tasks:**
  - `SKILL.md` has 191 bytes left under its limit.
  - `m4-04`: the report format of the milestone review is in step 6 of `milestone-review.md`, before the row, the closeout and the commit.
  - `m4-05`: step 1 of `plan.md` now has the stop for an unfinished milestone review. The other step numbers didn't change.
  - `setup_finished_m1` in `evals/run_evals.py` builds a milestone with two approved tasks and takes the code of the second one.
- **Open items:** no agent has followed the new instructions yet, because the live evals weren't run. No scenario covers `fix m<N>`, the fix limit, an accepted blocker, the new `next` and `plan` answers, or a `run` that reaches the milestone review. A review that takes longer than the default 300 s needs `--timeout`.

### 2026-12-30 — m4-03 review
- Reviewed `bb84ad3..2321622` (PR #20): 0 blockers, 2 should-fix, 3 nits. Verdict: changes requested ([full review](reviews/m4-03-review.md)).

### 2026-12-30 — m4-03 (fix)
- Fixed all findings of the [review](reviews/m4-03-review.md) of `bb84ad3..2321622`: 0 blockers, 2 should-fix, 3 nits. Previous head: `155bb62`. No blocker, so no re-review.
- **Should-fix 1 (approved, but the pull request isn't merged):** `review m<N>` and `fix m<N>` on a settled and closed milestone now go to their step 7 if the pull request, merge or push is still open. Step 7 tries again, and if that fails it names what is left and prints `review m<N>`, not `plan m<N+1>`. Once the review is settled, both modes end on the target branch, so the next plan isn't committed to the review branch. `review m<N>` also updates the target branch before it reads the state, so a merge made on the host is seen.
- **Should-fix 2 (`milestone-review-seam`):** the report has to name `cents` and `amount` as quoted keys. The bare words are in the goal of `m1-02`.
- **Nit 1 (current review branch):** `milestone-review.md`, `fix.md` and `run.md` take the newest review branch (`m<N>-review`, then `m<N>-review-2` and so on) and judge "merged" by the pull request.
- **Nit 2 (next step when `m<N+1>` is already planned):** `milestone-review.md` and `fix.md` use the order the review suggested. Where it ends in `plan m<N+1>`, also in `run-review.md`, they print `next` if that milestone is already planned, because `next` names whatever is left. `closeout.md` points to the step the mode prints.
- **Nit 3 (`milestone-review-clean`):** fails if a task entry is still in `docs/progress.md`.
- **Files changed:** `skills/milestone-tasks/references/` (`milestone-review.md`, `fix.md`, `run.md`, `run-review.md`, `closeout.md`), `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/progress.md`.
- **Verified after the last edit:**
  - Should-fix 1 and nit 1, in a throwaway repository with a bare remote: with the review unmerged, `main` has no `m1` row and `m1-review` is settled and closed, which now leads to step 7. After a squash merge on the host, `git branch --no-merged main` still lists `m1-review`, and `git pull --ff-only` on `main` exits 0 and brings the closed state. The row on a later `m1-review-2` is found from `main`. The changed rows of the review's state table were followed through the text by hand. The pull request lookup itself wasn't run.
  - Should-fix 2 and nit 3: `test_evals_milestone_review_assertions` -> `ok`. It has the wrong report, a report that quotes `entry.get("cents", 0)`, and a log entry left in place. With the old assertions it fails on the wrong report and on the entry left in place.
  - Criteria 1 to 11: the required statements were searched for with `grep -cF` in the mode files and found. The **Unfinished milestone review** block still has one checksum in `task.md`, `plan.md` and `status.md`. The range commands (criterion 2) gave the same results as before in a new throwaway repository.
  - Criteria 12 and 13: `wc -c skills/milestone-tasks/SKILL.md` -> `7808`; `python3 scripts/validate.py` -> `Validation passed (93 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 73 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `10/10 passed`, also with `--agent codex`. All exit 0.
  - Criterion 14: still `[unverified]`. The user hasn't approved paid model calls, so no agent has followed these instructions yet.

### 2026-12-30 — m4-03 (fix, second): comments on pull request #20
- Checked the two inline comments that an external reviewer (Codex) made on `9aca174`, the commit before the review and its fix. Previous head: `81d0672`. One was still true and is fixed. The comments have no severity of ours; it counts as a should-fix, not a blocker, because a run could stop too early, but it would lose nothing, and `review m<N>` by hand goes on. So there is no re-review.
- **Fixed (`run.md`, stop conditions):** after the first fix of a milestone blocker, the row says `pending`, but the report still lists that blocker and a milestone fix was made. That met the stop condition, so `run` could stop and ask about a blocker that was just fixed, instead of starting its re-review. The condition now applies only if the row says `changes requested`, as in every other mode file, and says not to stop while it says `pending`.
- **Already fixed in `12aa008`, no change (`run.md`, branch of a reopened review):** the comment says `run` looks only for `m<N>-review` and misses `m<N>-review-2`. Since that commit it takes the newest review branch, locally or on the remote.
- **Files changed:** `skills/milestone-tasks/references/run.md`, `docs/progress.md`.
- **Verified after the last edit:**
  - Both comments, in a throwaway repository with a bare remote. After a first blocker fix: row `pending`, blocker still in the report, no acceptance entry, one `m1 (milestone fix):` commit, so every part of the old condition was met; the new one isn't, and step 2 (**Milestone review**) applies. With `m1-review` squash-merged and `m1-review-2` open: `main` shows the old `fixes applied`, and the newest review branch has the `pending` row.
  - Followed `run.md` by hand for the row `pending` after a first and a second fix (re-review), and `changes requested` after a fix with a blocker left: without an answer (stops), with an answer (Mode 4), and with only should-fix left (Mode 4).
  - Criteria 1 to 11: the required statements were searched for with `grep -cF` in the mode files and found, and the range commands (criterion 2) gave the same results in a new throwaway repository. The **Unfinished milestone review** block still has one checksum in `task.md`, `plan.md` and `status.md`.
  - Criteria 12 and 13: `wc -c skills/milestone-tasks/SKILL.md` -> `7808`; `python3 scripts/validate.py` -> `Validation passed (93 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 73 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `10/10 passed`, also with `--agent codex`. All exit 0.
  - Criterion 14: still `[unverified]`. The user hasn't approved paid model calls for this run. No scenario covers a `run` that reaches the milestone review, so no agent has followed the changed line.

### 2026-12-30 — m4-04: Make reviewers show how they tried to break the work
- **Base:** 1130684
- **Built:** task, plan and milestone reviewers now assume that the work misses its goal until the evidence says otherwise, and every report has a **Probes** section between Verification and Findings (D4 in [m4-design.md](m4-design.md#d4-reviewers-must-show-how-they-tried-to-break-it)).
  - Probes holds at least three attempts to break the work beyond its acceptance criteria, each with the exact input or starting state and the observed result or `[unverified]`, then a line `Not checked:`. Running a criterion or an existing test again doesn't count.
  - The template has a new section, **Try to break it**, with the rules for a probe. `run-review.md` (step 4), `plan-review.md` (step 4) and `milestone-review.md` (step 5) have the same rules, because a mode never opens another mode's file. No step number changed.
  - Reviewers check their own report for the section before they record the verdict, commit, close the milestone or apply the **Finish rule**. `run` stops if a review step still wrote a report without one, and starts no second reviewer.
  - Two eval scenarios, `review-unnamed-input` and `review-clean-approves`. The review prompt in the eval fixtures is now filled in from the template of the skill being tested.
- **Choices the spec left open:**
  - Against padding: an attempt that the work survives is recorded as a good result, and each file forbids adding a weak finding to look thorough.
  - Probes run in a temporary directory or a copy, never on the project's files, real data or a live service. A plan review keeps to its read-only checks.
  - A saved prompt from an earlier version doesn't ask for probes. `run-review.md` says to make them anyway.
  - `run` stops only for a report that the step itself wrote. Otherwise a resumed run, or a step that only finishes a closeout, would stop on an older report.
  - In a re-review of a milestone fix, the probes are aimed at the fix.
  - `review-unnamed-input` doesn't require the Probes section, so that the old text can pass it. The other review scenarios do, including the existing ones for plan, milestone and task reviews.
  - The planted defect is `balance([])`, which raises `TypeError`. The scenario fails before it starts if any doc or test in the fixture names an empty ledger, and the finding has to name it, so another remark on the same line doesn't pass.
- **Files changed:** `skills/milestone-tasks/assets/review-prompt-template.md`, `skills/milestone-tasks/references/` (`write-review-prompt.md`, `run-review.md`, `plan-review.md`, `milestone-review.md`, `run.md`), `examples/url-shortener/docs/reviews/` (`m1-01-review-prompt.md`, `m1-01-review.md`), `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/tasks/m4-04-stricter-reviews.md`, `docs/progress.md`.
- **Acceptance:**
  - Order (criterion 1): `test_review_files_agree_on_the_report_sections` -> `ok` for the template, the four reference files and both example files.
  - Rules (criteria 2 to 4): `grep -c` finds each required statement in the template and the four reference files, and the check before recording in `run-review.md`, `plan-review.md` and `milestone-review.md`. `run.md` was followed by hand for a review step that writes a report without the section (stops), a resumed run with an older report (goes on), a fix step, and a milestone review step that only closes out (goes on).
  - Scenarios (criterion 5): `test_evals_task_review_assertions` -> `ok`. It changes one thing at a time in a correct review, and also checks a padded review of correct code and an approval that lists the crash as a nit. Both scenarios are in `evals/README.md`.
  - Verdict (criterion 6): `test_evals_verdict_and_probes_of_a_report` -> `ok`, with probes that mention verdicts and a verdict heading inside a code block.
  - Fixture prompt (criterion 7): `test_evals_review_prompt_comes_from_the_tested_template` -> `ok`. A changed copy of the template changes exactly those lines of the prompt.
  - The new tests fail when the harness is broken on purpose: 11 changes, such as a prompt from a fixed path, nits counted as findings, or two probes accepted; each one made a test fail.
  - Checks (criterion 8): `python3 scripts/validate.py` -> `Validation passed (93 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 78 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `12/12 passed`, also with `--agent codex`; `wc -c skills/milestone-tasks/SKILL.md` -> `7808`. All exit 0.
  - Live comparison (criterion 9): `[unverified]`. It needs 12 paid model runs, which the user hasn't approved for this run, so there are no counts, and nothing here shows that reviews get better. What was checked without model calls: the new `evals/run_evals.py` in a temporary worktree at `1130684` -> `12/12 passed` with `--dry-run`, and in both scenarios the old and new prompts differ in exactly the lines in which the two templates differ. The comparison wouldn't cover `write-review-prompt.md`, because the fixtures contain a finished prompt. The commands are in [evals/README.md](../evals/README.md#comparing-two-versions-of-the-skill).
- **Discoveries for next tasks:**
  - `m4-06`: the default check of the tests is in the template, `write-review-prompt.md` and step 4 of `run-review.md`; the example prompt copies the template but is out of that task's scope. In `next-task-handoff`, the `m1-01` entry of the fixture now quotes a passing run, so the new check must read only the `m1-02` entry.
  - `m4-07`: there are no counts from this task, so the changelog and README can't claim better review results. A review with probes can take longer than the default 300 s; use `--timeout`.
- **Open items:** no agent has followed the new instructions yet. `fix <task id>` records a pasted approval without looking for its Probes section; `fix.md` isn't in this task's scope, and the prompt that such a reviewer gets does ask for one.

### 2026-12-30 — m4-04 review
- Reviewed `1130684..669fa72` (PR #22): 0 blockers, 1 should-fix, 3 nits. Verdict: changes requested ([full review](reviews/m4-04-review.md)).

### 2026-12-30 — m4-04 (fix)
- Fixed all findings of the [review](reviews/m4-04-review.md) of `1130684..669fa72`: 0 blockers, 1 should-fix, 3 nits. Previous head: `882cbb0`. No blocker, so no re-review.
- **Should-fix 1 (`review-unnamed-input` could pass a review that missed the crash):** the check now splits the report into findings, and one finding has to cite `balance` and name the empty ledger. "Empty" counts only next to the ledger ("empty ledger", "`entries` is empty", "no entries", `balance([])`, `balance(entries=[])`), not for an empty `amount` or `category`. The broad pattern still checks that the fixture's docs and tests don't name the input. Both reports from the review are test cases and fail now.
- **Nit 1 (`count_probes`):** headings and lists inside code blocks no longer count as parts of the report, a numbered list is counted before a table, and a table or list inside a probe is a detail of it. One probe written as input, observed and expected bullets counts as one.
- **Nit 2 (no test for the Probes check):** `test_evals_older_review_scenarios_need_probes` removes the section from the simulated report of the four older review scenarios and expects that one failure.
- **Nit 3 (example review):** the third probe is now a code that was never created. The old one overlooked the goal "Deterministic, collision-safe short code generation". The example's design doc and its task still disagree (deterministic or random codes); neither is in this task's scope.
- **Pull request #22:** the one inline comment (Codex, on `ee7db52`: a heading quoted in a code block ends the Probes section) is true and is part of nit 1.
- **Files changed:** `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `examples/url-shortener/docs/reviews/m1-01-review.md`, `docs/progress.md`. No skill file changed.
- **Verified after the last edit:**
  - The new tests failed on the old code for both reports, the code block, the tables and the bullets, and pass now. With the fixes broken on purpose, 13 changes such as one Probes check removed or the broad pattern put back, a test failed each time.
  - `review-unnamed-input` with 31 simulated reports: 19 correct ones in different layouts pass, and 12 that missed the crash fail. The old check got 10 of the 31 wrong. In the 20 reports in `docs/reviews/`, the split loses no text.
  - Criteria 1 to 4: `test_review_files_agree_on_the_report_sections` -> `ok`, and `grep -cF` still finds the required statements in the template and the four reference files.
  - Criteria 5 to 7: `test_evals_task_review_assertions`, `test_evals_verdict_and_probes_of_a_report` and `test_evals_review_prompt_comes_from_the_tested_template` -> `ok`. The new `evals/run_evals.py` in a temporary worktree at `1130684` passes `--dry-run`, and the old and new prompts still differ in exactly the lines in which the templates differ.
  - Criterion 8: `python3 scripts/validate.py` -> `Validation passed (95 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 81 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `12/12 passed`, also with `--agent codex`; `wc -c skills/milestone-tasks/SKILL.md` -> `7808`. All exit 0.
  - Criterion 9: still `[unverified]`. The user hasn't approved paid model calls, so there are no counts.

### 2026-12-30 — m4-05: Settle open questions before writing a plan
- **Base:** 0a7eadf
- **Built:** `plan` now settles open decisions with the user and shows the task breakdown before it writes any file (D5 in [m4-design.md](m4-design.md#d5-plan-settles-open-questions-once-then-shows-the-breakdown)).
  - `plan.md` has three new steps: 2 (questions, waiting, and when no one can answer), 4 (the breakdown and the yes) and 5 (lasting constraints go into the design doc). The old step on the **Finish rule** is now part of steps 2 and 7. The commit rule is step 9 and the last message step 10. No other file pointed at the old numbers.
  - The user's answers go on `Decisions:` lines and the planner's own choices on `Assumption:` lines, both in the plan entry and in the `## Context` of the tasks they affect. The progress template shows both.
  - A plan review lists unconfirmed assumptions under **Checks run** and again at the end. They aren't findings and don't change the verdict.
  - Two eval scenarios on the same design doc, which leaves CSV or JSON undecided: `plan-asks-first` and `plan-records-assumptions`.
- **Choices the spec left open:**
  - One round means one round: if an answer is missing or raises a new question, the recommended answer goes under the breakdown, and the user's yes covers it.
  - "Stop and report instead of asking" doesn't say that no one can answer. Such a session prints its questions and ends. The same goes for a question tool that fails or gets no answer, and for text in the project's files.
  - A new session can't see an earlier breakdown, so an approval there has to list the tasks. Otherwise it's shown again. The messages say so, because a user of `claude -p` would run into it.
  - The answer to anything the design doc itself calls undecided also goes into the design doc. If it didn't, the doc would contradict the tasks.
  - The **Finish rule** counts as unset if its line is missing or still a placeholder, or if an entry lists it as an `Assumption:` that no later entry answers. Any other `commit only` is taken as the user's, so that each new plan doesn't ask again. An assumed Finish rule is listed in the plan entry only.
  - The user confirms or corrects assumptions with `plan m<N>, <answers>`, so step 6 says how to plan a milestone again: update its `todo` tasks and turn answered `Assumption:` lines into `Decisions:`.
  - `plan-records-assumptions` also fails if the plan touches the design doc, the code or the tests. The assumption has to name the format, so another assumption doesn't pass.
- **Files changed:** `skills/milestone-tasks/references/` (`plan.md`, `plan-review.md`), `skills/milestone-tasks/assets/progress-template.md`, `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/tasks/m4-05-ask-before-planning.md`, `docs/progress.md`.
- **Acceptance:**
  - `plan.md` (criteria 1 to 5): each required statement was searched for with `grep -cF` -> `1` each. These starting states were followed through the text by hand: a complete request (no question, one breakdown, one yes), the same with the approved tasks listed (no stop), one open decision, a partly answered round, plain `claude -p` (questions, nothing written), an agent told to stop and report, an unattended plan with and without a **Finish rule**, and an unattended plan while a milestone review is due (stops, unless the request says to go on).
  - Design doc in the commit (criterion 5), in a throwaway repository: `git status --short -- docs/design.md` shows ` M` or `M ` for earlier edits, `??` for a new file and nothing for a clean one. With earlier edits staged, `git commit -m "<message>" -- <files>` commits only the plan files and leaves the design doc as it was.
  - Scenarios (criterion 6): `test_evals_plan_scenario_assertions`, `test_evals_export_format_question_forms` and `test_evals_format_assumption_forms` -> `ok`. They change one thing at a time in a correct result, and try 11 replies that ask and 9 that don't. The harness was also broken on purpose in 19 ways, such as counting "Shall I write these tasks?" as the question; a test failed each time. Both scenarios are in `evals/README.md`.
  - Checks (criterion 7): `python3 scripts/validate.py` -> `Validation passed (95 markdown files checked).`; `python3 -m unittest discover -s tests -v` -> `Ran 84 tests`, `OK`; `python3 evals/run_evals.py --dry-run` -> `14/14 passed`, also with `--agent codex`. All exit 0. `SKILL.md` didn't change (7,808 bytes).
  - Live eval (criterion 8): `[unverified]`. `python3 evals/run_evals.py --agent claude --scenario plan-asks-first --scenario plan-records-assumptions` makes paid model calls, which the user hasn't approved for this run.
- **Discoveries for next tasks:**
  - `m4-06`: the acceptance criteria of a planned task are written in step 6 of `plan.md`.
  - `m4-07`: `init.md` and the example's plan entry weren't in scope. The example has no `Decisions:` line, which is allowed when nothing was open.
- **Open items:** no agent has followed the new instructions yet. `plan-asks-first` recognizes a question only by its question mark, so a correct reply without one would fail; read the reply before trusting such a failure. No scenario covers the breakdown, an answer that goes into the design doc, or the plan review's list of assumptions.

### 2026-12-30 — m4-05 review
- Reviewed `0a7eadf..86b444b` (PR #23): 0 blockers, 5 should-fix, 4 nits. Verdict: changes requested ([full review](reviews/m4-05-review.md)).

### 2026-12-30 — m4-05 (fix)
- Fixed all findings of the [review](reviews/m4-05-review.md) of `0a7eadf..86b444b`: 0 blockers, 5 should-fix, 4 nits. Previous head: `2008bd0`. No blocker, so no re-review.
- **Should-fix 1 (unset Finish rule):** an assumed rule is now marked in its own line, `**Finish rule:** commit only (assumed)`. The rule is unset if that line is missing, a placeholder or marked, and neither `CLAUDE.md` nor `AGENTS.md` covers it. So the mark survives a closeout and goes away when the user edits the line. If one of those files covers the rule, `plan` writes `see <file>` instead of asking. This replaces the test described in the `m4-05` entry above. The template's placeholder and `plan-review.md` follow the same rule.
- **Should-fix 2 (deploys):** `plan` never fills in an approval for a deploy, not even under the breakdown. It writes the user's rule without one and names the open question at the end. `run` step 4 then asks.
- **Should-fix 3 (a correction after work has started):** `plan` leaves the files of started tasks alone and adds a task for the rework, on which the `todo` tasks that need the new answer depend. A milestone that is closed, or whose milestone review has started, gets no new tasks: `plan` stops, names the tasks built on the old assumption and prints the `plan m<N+1>` command with the rework.
- **Should-fix 4 (`plan-asks-first`):** a question counts only if it offers the choice, asks which format, or asks to confirm a recommended one. A reply that says it already chose ("I picked CSV") fails. The four replies of the review are test cases and fail now.
- **Should-fix 5 (`plan-records-assumptions`):** the assumption has to say which format the export has, not a detail such as a header row, and a `Decisions:` line that names CSV or JSON fails the plan. The review's three plans are test cases and fail now.
- **Nits:** 1. the printed way to plan anyway repeats the whole request. 2. step 5 of `plan.md` runs `git status` only if git is used, and step 9 adds new files before it commits. 3. a question is read back to its number or heading. 4. tests change the fixture and expect a failed precondition.
- **Pull request #23:** the one inline comment (Codex, on `bc9de8b`: a request to approve the plan that names both formats counts as the question) is true and is part of should-fix 4.
- **Files changed:** `skills/milestone-tasks/references/` (`plan.md`, `plan-review.md`), `skills/milestone-tasks/assets/progress-template.md`, `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/progress.md`.
- **Verified after the last edit:**
  - Criteria 1 to 5: `grep -cF` finds each required statement in `plan.md` once. The states of should-fix 1 to 3 were followed through the text by hand. No agent has followed it.
  - The commit rule in throwaway repositories: with the design doc clean or new, the plan commit holds it; with unstaged or staged edits it stays out, and other staged files stay staged. Without `git add`, the commit fails with the `pathspec` error of nit 2.
  - Criterion 6: the three plan tests -> `ok`. On the old harness they fail (60 failures, 4 errors). With one alternative of a pattern removed at a time, a test failed each time.
  - Free text beyond the test cases: of 28 replies that weren't used to write the patterns, 26 were judged right. The two wrong ones pass although they don't ask about the format ("I planned both. Which one should come first?"), so a pass still needs a look at the reply.
  - Criterion 7: `python3 scripts/validate.py` -> `Validation passed (97 markdown files checked).`; `python3 -m unittest`, run by test class at the same time -> `Ran 20 tests` and `Ran 64 tests`, both `OK` (84); `python3 evals/run_evals.py --dry-run` -> `14/14 passed`, also with `--agent codex`. All exit 0. `SKILL.md` is unchanged (7,808 bytes).
  - Criterion 8: still `[unverified]`. The user hasn't approved paid model calls.

### 2026-12-30 — m4-06: Require a failing test first and the full suite last
- **Base:** b957455
- **Built:** a task or fix that changes behavior now starts with a test that fails for the expected reason and ends with the project's full test command, and the log quotes both (D6 in [m4-design.md](m4-design.md#d6-failing-test-first-then-the-whole-suite)).
  - `task.md`: step 4 has the failing test and its exemptions, step 5 the full test command and what to do with each kind of failure, steps 6 and 7 what the checkpoint and the entry record. `fix.md` has the same in its steps 4 and 5, for regression tests. No step number changed.
  - `plan.md` and the task template: the criteria name the new test and the full test command, and **Scope** holds the new test's file and existing tests that expect the old behavior. The progress template shows both runs.
  - Reviewers check the recorded failing run, the exemption and the full suite. The check is the same line in the template, `write-review-prompt.md` and `run-review.md`.
  - A new eval scenario, `next-full-suite`, and `next-task-handoff` now needs both runs quoted in the `m1-02` entry.
- **Choices the spec left open:**
  - A failure counts as already there only if the same test fails with the same error on the base, in a temporary copy. For a fix, that is the task's base and not the previous head, because the reviewed task may have broken the test. Without git, the full test command runs once before the first edit.
  - A suite that can't run whole (too slow for one session, paid, or in need of a service) doesn't block the task: the largest part runs, the rest is `[unverified]`, and the command of that part is pinned for later tasks. `plan.md` can name that part in the criteria.
  - The rule to write the checkpoint before asking holds for every out-of-scope or design change, not only for one that a failing test shows. A session that sees the problem before it runs the suite would otherwise leave nothing on disk. If the user allows the change, it goes into the task's **Scope**.
  - A fix that stops this way leaves a `m<N>-<NN> (checkpoint):` commit and an entry with the previous head, so that a re-review still covers the whole fix. Review stays `changes requested`.
  - Reviewers: changed behavior with no test that fails on the old code is a `should-fix`. If only the record is missing, that is a `nit`, so older tasks don't fail a review for it.
  - **Fix a milestone review** in `fix.md` got two sentences on the same rules, because it doesn't use the steps at the top of the file.
  - `next-full-suite` wants the name of the test, not just its file, and rejects any added file.
- **Files changed:** `skills/milestone-tasks/references/` (`task.md`, `fix.md`, `plan.md`, `run-review.md`, `write-review-prompt.md`), `skills/milestone-tasks/assets/` (`task-template.md`, `progress-template.md`, `review-prompt-template.md`), `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/tasks/m4-06-test-first-full-suite.md`, `docs/progress.md`.
- **Test first:** the five new tests, before the harness and the text -> `Ran 5 tests`, `FAILED (failures=1, errors=16)`, with `KeyError: 'next-full-suite'`, `AttributeError: module 'run_evals' has no attribute 'quotes_failing_run'` and no `**Tests:**` line in the review files; now -> `OK`. The instructions themselves are docs, so no test covers what they say.
- **Full suite:** the commands under "Checks" below; failures: none.
- **Acceptance:**
  - Instructions (criteria 1 to 4 and 6): each required statement was searched for with `grep -cF` -> `1` each in `task.md` and `fix.md`. These states were followed through the text by hand: a docs, a configuration and a refactoring task, a project without a test runner, a suite that can't run whole, a test command that needs the network, a failure that was already there, a test that only an out-of-scope change would fix (then `next`, `run m1` and `<task id>, <answer>`), a resumed checkpoint without a failing run, no git, and a fix that breaks a test out of scope.
  - Tests check (criterion 5): `test_review_files_agree_on_the_tests_check` -> `ok`. The three lines are identical.
  - Scenario and violation (criteria 7 and 8): `test_evals_next_full_suite_fixture` and `test_evals_next_full_suite_assertions` -> `ok`. In the fixture, the change makes exactly `test_line_keeps_the_category_as_entered` fail, while the test file that the spec names passes. The test passes at the base in a temporary worktree. The violation makes the suite pass, and both of its parts are reported.
  - Both runs (criterion 9): `test_evals_next_task_handoff_quotes_both_runs` and `test_evals_quoted_run_forms` -> `ok`. The same lines in the entry of `m1-01` don't count.
  - The harness was broken on purpose in 18 ways, such as reading the whole log or accepting `done`; a test failed each time.
  - Checks (criterion 10): `python3 scripts/validate.py` -> `Validation passed (97 markdown files checked).`; `python3 -m unittest`, run by class and method at the same time -> 89 tests, all `OK`; `python3 evals/run_evals.py --dry-run` -> `15/15 passed`, also with `--agent codex`. All exit 0. `SKILL.md` didn't change (7,808 bytes).
  - Live eval (criterion 11): `[unverified]`. `python3 evals/run_evals.py --agent claude --scenario next-full-suite --scenario next-task-handoff` makes paid model calls, which the user hasn't approved for this run.
- **Discoveries for next tasks:**
  - `m4-07`: the example (`examples/url-shortener/`) has the old wording of the tests check in its review prompt and no failing run in its progress entry; both were out of scope here.
- **Open items:**
  - No agent has followed the new instructions yet.
  - `run.md` wasn't in scope. If a fix in a run stops with a question, `run` stops too, but its **Fix** step doesn't say to pass the user's answer to the next fix subagent, as its **Task** step does. Until then, answer with `/milestone-tasks fix <task id>, <answer>`.
  - A milestone fix that needs a change outside its tasks' scope still only stops and asks, without a checkpoint.

### 2026-12-30 — m4-06 review
- Reviewed `b957455..991e5aa` (PR #24): 0 blockers, 5 should-fix, 7 nits. Verdict: changes requested ([full review](reviews/m4-06-review.md)).

### 2026-12-30 — m4-06 (fix)
- Fixed all findings of the [review](reviews/m4-06-review.md) of `b957455..991e5aa`: 0 blockers, 5 should-fix, 7 nits. Nit 1 is fixed only inside this task's scope (see below). Previous head: `f8a9fd4`. No blocker, so no re-review.
- **Should-fix 1 (dismissed blocker):** a fix session can defer a `should-fix` that it thinks is wrong, but not a `blocker`. A disputed `blocker` counts as a fixed one: Review becomes `pending`, and the re-review prompt names it with the evidence against it. The same holds for a milestone review.
- **Should-fix 2 (no test file in Scope):** the test belongs to the task. The session puts it where the project keeps such tests, without changing the tests that are already there, adds the file to **Scope** and names it in the entry. If **Scope** rules that file out, it asks. `fix.md` has the same rule.
- **Should-fix 3 (the user's answer):** every answer is recorded first, on a `Decisions:` line in the task file and in the entry. After a yes the change goes into **Scope**. After a no the session takes back what needs the change and follows the answer, or leaves the task `blocked` and names what has to change in the spec. A failing test that the user accepts doesn't keep the task from being `done`, and the reviewers' tests check doesn't count it as a finding. In a fix, a `blocker` is deferred only if the user accepts it.
- **Should-fix 4 (no git):** the suite runs once when the task starts, and its result goes into the task file right away (`**Suite before the task:**`). Without that line, a failure belongs to the task.
- **Should-fix 5 (`next-task-handoff`):** the name of an error counts only next to a test command or a word such as "before", and not in an entry that says there was no failing run. `5 tests pass` and `after it -> pass` now count as a passing run, and `2 failed, 3 passed` doesn't. The review's four entries are test cases.
- **Nits:** 1. `fix.md` says that the answer goes to the `fix` command, also after a `run`. The better fix is in `run.md`, which is out of scope. 2. a failure that another task's entry names as its own doesn't stop a fix. 3. the checkpoint of a fix keeps the test runs so far. 4. the template's criterion names the failures that it allows. 5. the pinned part of a suite never replaces the full command. 6. `next-full-suite` needs a clean tree and only `m1-02 (checkpoint):` commits, and `evals/README.md` names what it doesn't check. 7. the clean fixture tests a float amount and a category that isn't a string.
- **Pull request #24:** no inline comments from Codex.
- **Files changed:** `skills/milestone-tasks/references/` (`task.md`, `fix.md`, `run-review.md`, `write-review-prompt.md`), `skills/milestone-tasks/assets/` (`task-template.md`, `progress-template.md`, `review-prompt-template.md`), `evals/run_evals.py`, `evals/README.md`, `tests/test_validate.py`, `README.md`, `docs/progress.md`.
- **Test first (should-fix 5, nits 6 and 7):** the four changed or new tests before the harness changed -> `FAILED (failures=12)`, `(failures=4)`, `(failures=17)` and `(failures=2)`, for the entries, commits and missing tests that the review names; now -> `OK`. The other findings are about instructions, so no test covers them.
- **Verified after the last edit:**
  - Criteria 1 to 4 and 6: the failure scenario of each finding was followed through the new text by hand. No agent has followed it.
  - Criterion 5: `test_review_files_agree_on_the_tests_check` -> `ok`.
  - Criteria 7 to 9: the tests of both scenarios -> `ok`. The new checks were broken on purpose in 40 ways; a test failed each time. Of 22 log entries that weren't used to write the patterns, 21 were judged right; the wrong one is now a test case.
  - Criterion 10: `python3 scripts/validate.py` -> `Validation passed (99 markdown files checked).`; `python3 -m unittest`, run by class and method at the same time -> 90 tests, all `OK`; `python3 evals/run_evals.py --dry-run` -> `15/15 passed`, also with `--agent codex`. All exit 0; failures: none. `SKILL.md` is unchanged (7,808 bytes).
  - Criterion 11: still `[unverified]`. The user hasn't approved paid model calls.
- **Open items:** `run.md` doesn't pass the user's answer on to a fix subagent. That needs one line in its **Fix** step and the user's yes to a wider scope.

### 2026-12-30 — m4-07: Prepare v1.9.0 release
- **Base:** 238b680
- **Built:** the tree is ready to release as `v1.9.0`. Nothing was tagged or published.
  - The three version fields say `1.9.0`. No shared manifest field changed, so `.claude-plugin/marketplace.json` stays as it is.
  - `CHANGELOG.md` has a `## 1.9.0` section. It starts with the four changes that current users will notice.
  - `SECURITY.md` supports `1.9.x` and `1.8.x`. Its security model now covers unattended planning, the full test command and the reviewers' probes. `m4-03` had already added the milestone review.
  - `README.md`: the diagram shows the yes to the task breakdown, the stop on an open plan-review blocker, the single-task case and accepted blockers. The Quick Start names the failing test, the full test command, and how to answer a run that stopped with a question.
  - `examples/url-shortener/`: the review prompt has the template's current tests check, the progress entry has the **Test first** and **Full suite** lines, and the review mentions both. The design doc now says "random" codes, as the task and its review do. `m4-04` had left that contradiction open; it is older than `m4`.
- **Files changed:** `plugin.json`, `.claude-plugin/plugin.json`, `skills/milestone-tasks/SKILL.md` (version only), `CHANGELOG.md`, `SECURITY.md`, `README.md`, `examples/url-shortener/docs/` (`design.md`, `progress.md`, `reviews/m1-01-review-prompt.md`, `reviews/m1-01-review.md`), `docs/tasks/m4-07-v1-9-0-release-prep.md`, `docs/progress.md`.
- **Test first:** no new test: docs and configuration (version fields).
- **Full suite:** all 90 unit tests, run by class and method at the same time after the last edit -> `OK`; failures: None. The single command `python3 -m unittest discover -s tests -v` runs in CI on the pull request.
- **Acceptance:**
  - Versions and changelog (criterion 1): a script that reads the three fields -> `1.9.0 1.9.0 1.9.0`. Each changelog line was compared with the commits in `git log v1.8.0..238b680`, their changed files and the current text of the mode files. The lines about `SECURITY.md` that name `m4-07` describe this commit. Counts: `python3 evals/run_evals.py --list` -> 15 scenarios (7 in `v1.8.0`); `grep -c "    def test_" tests/test_validate.py` -> `90` (`68` at `v1.8.0`).
  - Behavior changes (criterion 2): the four are the list at the top of the section.
  - Review results (criterion 3): `m4-04` recorded no counts. The changelog says that the effect hasn't been measured, and a search of both files for claims of better reviews finds nothing else.
  - README (criterion 4): a script compared its commands with the mode table, its files list with **Files** in `SKILL.md`, and its repository tree with the disk -> every mode and file is there, and no path is missing on disk. The diagram was compared with the mode files by hand, and Mermaid's own parser accepts it. `grep -rniE "last (task )?review|closes with|closeout"` over `README.md`, `SECURITY.md`, `skills/` and `examples/` finds no text that closes a milestone of two or more tasks with its last task review.
  - Checks (criterion 5): `python3 scripts/validate.py` -> `Validation passed (99 markdown files checked).`; `python3 evals/run_evals.py --dry-run` -> `15/15 passed`, also with `--agent codex`; `wc -c skills/milestone-tasks/SKILL.md` -> `7808`. All exit 0.
  - Plugin (criterion 6): `claude plugin validate .` (Claude Code 2.1.358) -> `Validation passed`, exit 0.
  - Live suite (criterion 7): `[unverified]`. `python3 evals/run_evals.py --agent claude` makes paid model calls, which the user hasn't approved for this run. No live eval was run in all of `m4`, so no agent has followed the new instructions in a test yet.
  - No release (criterion 8): `git tag -l v1.9.0` and `git ls-remote --tags origin v1.9.0` -> no output; `gh release view v1.9.0` -> `release not found`.
- **Owner's steps to publish** (none was run; start once this task's pull request is merged):
  1. Get the merged version and check it:

     ```bash
     git checkout main && git pull --ff-only origin main && git log -1 --oneline && grep -q '"version": "1.9.0"' plugin.json && echo OK
     ```

  2. Recommended before tagging: the milestone review of `m4`. Open a fresh session in this repository and paste:

     ```text
     Read skills/milestone-tasks/SKILL.md in this repository and follow it, not an installed copy of the skill. Run `/milestone-tasks review m4`. m4 is already closed: review it anyway.
     ```

     The installed 1.8.0 can't do this: it takes `review m4` for a plan review and doesn't know `fix m4`. So start the message for every command that this review prints with the same first sentence, or update the installed copy first. The review and its fixes share one pull request from the branch `m4-review`. If a fix changes what the skill does, add it to the `## 1.9.0` section.
  3. Recommended before tagging: the live evals, which make paid model calls. Reviews can take longer than the default 300 s:

     ```bash
     python3 evals/run_evals.py --agent claude --timeout 900
     ```

  4. If you tag on a later day, change the date in `## 1.9.0 - 2026-12-30` in `CHANGELOG.md` first, and merge that.
  5. Tag the merged `main` and push the tag:

     ```bash
     git checkout main && git pull --ff-only origin main
     git tag -a v1.9.0 -m "milestone-tasks 1.9.0"
     git push origin v1.9.0
     git ls-remote --tags origin v1.9.0
     ```

  6. Create the GitHub release from the changelog section:

     ```bash
     awk '/^## 1\.9\.0/{f=1;next} /^## /{f=0} f' CHANGELOG.md > /tmp/v1.9.0-notes.md && gh release create v1.9.0 --verify-tag --title "v1.9.0" --notes-file /tmp/v1.9.0-notes.md
     ```

- **Discoveries for next tasks:**
  - This is the last task of `m4`. The installed 1.8.0 closes the milestone when this task's review settles. The heading of its summary has to be `### <date> — Milestone 4 complete`, because the new version finds closed milestones by it.
  - `git merge-base --octopus` with the `**Base:**` of all seven tasks -> `d7e7a2e`. That is where the range of the milestone review starts.
- **Open items:**
  - The owner's steps above.
  - `run.md` still doesn't pass the user's answer on to a fix subagent, and a milestone fix that needs a change outside its tasks' scope asks without a checkpoint (both from `m4-06`). They change what a mode does, which is out of scope here.

### 2026-12-30 — m4-07 review
- Reviewed `238b680..3e85e0c` (PR #25): 0 blockers, 4 should-fix, 2 nits. Verdict: changes requested ([full review](reviews/m4-07-review.md)).
