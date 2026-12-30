# Review — m3-07: Prepare v1.8.0 release

Independent review of `git diff 5bb5a53..d3553bb` (PR #17; follow-up commit `5aceddb` only adds `docs/reviews/m3-07-review-prompt.md`) against `docs/improvements-research.md`, `docs/tasks/m3-07-v1-8-0-release-prep.md`, `docs/tasks/m1-07-release-prep.md`, `docs/progress.md`, and `git log --oneline v1.7.0..d3553bb`.

## Verification

1. **`plugin.json`, `.claude-plugin/plugin.json`, and `skills/milestone-tasks/SKILL.md` (`metadata.version`, quoted string) all report version `1.8.0`, and `CHANGELOG.md` has an accurate `## 1.8.0` section covering `m3-01` through `m3-06`:** **PASS**
   - Commands: `grep -rn '"version"\|version:' plugin.json .claude-plugin/ skills/milestone-tasks/SKILL.md`, `git log --oneline v1.7.0..d3553bb`, `git diff --stat v1.7.0..d3553bb`, `awk '/^## 1\.8\.0/{f=1;next} /^## /{f=0} f' CHANGELOG.md`, `git show v1.7.0:tests/test_validate.py | grep -c 'def test_'` vs `grep -c 'def test_' tests/test_validate.py`, and direct inspection of `plugin.json:1-21`, `.claude-plugin/plugin.json:1-20`, `.claude-plugin/marketplace.json:1-15`, `skills/milestone-tasks/SKILL.md:1-10`, and `CHANGELOG.md:7-30`.
   - Observed:
     - `plugin.json:4:  "version": "1.8.0",`, `.claude-plugin/plugin.json:3:  "version": "1.8.0",`, and `skills/milestone-tasks/SKILL.md:7:  version: "1.8.0"` (quoted YAML string). All 8 shared manifest fields (`name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, `keywords`) are equal across `plugin.json` and `.claude-plugin/plugin.json`; `.claude-plugin/marketplace.json` carries no `version` and its `name`/`description` match `plugin.json`.
     - `CHANGELOG.md:7-30` (`## 1.8.0 - 2026-12-29`) accurately covers every commit in `v1.7.0..d3553bb` (`m3-01` through `m3-07`): zero-context plan review (`m3-03`), opt-in role routing (`m3-05`), 7-scenario local behavioral eval harness (`m3-06`), 3-way verdict alignment and `SKILL.md` headroom (`m3-01`), milestone-boundary archiving and gotcha pruning plus `docs/archive/m1-progress.md` (`m3-02`), brownfield `init` and 1–3/4–10 task `plan` sizing (`m3-04`), PR-per-task target-branch resets in `run` (`m3-05`), `U+2028`/`U+2029` Unicode hygiene, `evals/` link checks, and unit test expansion from 58 (`v1.7.0`) to 68 (`HEAD`) (`m3-06`), `SECURITY.md` updates (`m3-07`), and explicit removal of effort shadow mode and `milestone-tasks-shadow.tsv` logging (`m3-05`). All links and `#role-routing-optional` anchor in `## 1.8.0` resolve cleanly.

2. **`SECURITY.md` lists `1.8.x` and `1.7.x` as supported (`< 1.7.0` unsupported) and accurately describes the current skill (including role routing and plan review, with no stale shadow-mode claims):** **PASS**
   - Commands: `grep -rn 'effort-shadow-mode\|milestone-tasks-shadow\|shadow mode' README.md SECURITY.md plugin.json .claude-plugin/ skills/ examples/ evals/` and direct inspection of `SECURITY.md:1-31`.
   - Observed:
     - Supported table (`SECURITY.md:5-9`) lists `1.8.x` (`Yes`), `1.7.x` (`Yes`), and `< 1.7.0` (`No`).
     - Security Model (`SECURITY.md:15-20`) accurately reflects `docs/archive/*.md`, brownfield `/milestone-tasks init` read-only onboarding without running uninspected scripts/commands, task and plan reviews (`m<N>-<NN>-review.md` and `m<N>-plan-review.md`, isolated subagent with word-for-word user limits, read-only guarantee), opt-in role routing with untrusted-branch ignores and no silent fallback, `U+2028`/`U+2029` and control-character hygiene in `scripts/validate.py`, and `tests/test_validate.py` exercising `evals/run_evals.py --dry-run`.
     - Shadow-mode grep returned no matches.

3. **`README.md`'s repository tree, command table, workflow diagram, and `examples/url-shortener/` are mutually consistent with all `m3` changes:** **PASS**
   - Commands: `git diff 5bb5a53..d3553bb -- README.md`, `ls -la`, `find examples/url-shortener -type f | sort`, and direct inspection of `README.md:1-365` and all 7 files under `examples/url-shortener/docs/`.
   - Observed:
     - `README.md:24-39` Mermaid workflow diagram adds the optional `/milestone-tasks review m1` plan-review path (`B -.->|"Optional plan check"| P ...` -> `P -.-> C`) with valid Mermaid syntax.
     - `README.md:195-206` Commands table, `README.md:253` Fresh-context guard (including milestone planning), and `README.md:319-350` Repository Structure accurately match the actual top-level files/directories and `m3-01`..`m3-06` behavior.
     - All 7 files in `examples/url-shortener/` are mutually consistent with `m3` (3-task milestone, `**Finish rule:** commit only`, `**Base:**` recorded, aligned 3-way verdict prompt in `m1-01-review-prompt.md:57`, clean `approve` review in `m1-01-review.md`, matching `approved` status and log entry in `progress.md`).

4. **`python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, and `python3 evals/run_evals.py --dry-run` all pass with exit 0; `wc -c skills/milestone-tasks/SKILL.md` is strictly under 8,000 bytes:** **PASS**
   - Commands: `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, `python3 evals/run_evals.py --dry-run`, `wc -c skills/milestone-tasks/SKILL.md`, and `find evals -name SKILL.md`.
   - Observed:
     - `Validation passed (74 markdown files checked).` (exit 0).
     - `Ran 68 tests in 4.766s` / `OK` (exit 0).
     - `Behavioral evals [dry-run]: 7/7 passed` (exit 0).
     - `7680 skills/milestone-tasks/SKILL.md` (320 bytes below the 8,000-byte Codex limit; only line 7 `version: "1.8.0"` changed).
     - `find evals -name SKILL.md` returned empty output.

5. **If `claude` CLI is installed locally, `claude plugin validate .` exits 0 (otherwise record `[unverified]` with reason):** **PASS**
   - Command: `command -v claude && claude plugin validate .`
   - Observed: `/home/tony/.local/bin/claude` present; `claude plugin validate .` reported `These checks found nothing to report` and `Validation passed` (exit 0).

6. **No `v1.8.0` tag or GitHub release is created (`git tag -l v1.8.0` is empty); `docs/progress.md` lists exact owner-run publish commands:** **PASS**
   - Commands: `git tag -l v1.8.0`, `git ls-remote --tags origin v1.8.0`, `gh release list --limit 10`, `gh release create --help | grep -E -- '--verify-tag|--title|--notes-file'`, `awk '/^## 1\.8\.0/{f=1;next} /^## /{f=0} f' CHANGELOG.md`, and direct inspection of `docs/progress.md:234-264`.
   - Observed:
     - `git tag -l v1.8.0` and `git ls-remote --tags origin v1.8.0` are both empty; `gh release list --limit 10` shows `v1.7.0` as latest (no `v1.8.0` release).
     - `docs/progress.md:234-262` provides 5 copy-pasteable owner-run publish steps (pull & assert `1.8.0` on `main`, annotated `v1.8.0` tag, push single tag `v1.8.0`, `git ls-remote` verification, and `gh release create v1.8.0 --verify-tag --title "v1.8.0" --notes-file /tmp/v1.8.0-notes.md` fed by the verified `awk` extraction), plus a note to update the `CHANGELOG.md` date if tagged on a later day.
   - Scope check: `git diff --stat 5bb5a53..d3553bb` touches only the 6 in-scope release files (`plugin.json`, `.claude-plugin/plugin.json`, `skills/milestone-tasks/SKILL.md` line 7 only, `CHANGELOG.md`, `SECURITY.md`, `README.md`) plus the task spec and `docs/progress.md`; no functional changes to skill modes or `scripts/validate.py`, no secrets, and no out-of-scope edits.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
None.

## Verdict
**`approve`**
