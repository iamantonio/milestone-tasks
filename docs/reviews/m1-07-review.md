# m1-07 review

Reviewed `git show 6ada092` (equivalent to `git diff 83a21b4..6ada092`; PR #7, head 497aec5, whose only other commit adds the review prompt) against `docs/tasks/m1-07-release-prep.md`, `docs/improvements-research.md` (#5), `docs/progress.md` (Patterns, the m1-01 to m1-06 entries, the m1-07 entry and the Milestone 1 summary), `docs/reviews/m1-05-review.md` nit 3, and `git log 187e3e0^..83a21b4` plus the pre-m1 commits fdb53ee, 83364c3, 71818c8, c9ed067 and 2cd234f. None of the owner-run commands were run; their syntax was checked with `--help` (gh 2.89.0) and the `awk` extraction was run read-only on the working tree.

## Acceptance criteria (re-verified)
- [x] Versions: `plugin.json:4`, `.claude-plugin/plugin.json:3` read `"1.2.0"`, and SKILL.md:7 reads `version: "1.2.0"` (still a quoted string). `.claude-plugin/marketplace.json` has no `version`. A repo-wide grep finds no other `1.1.0` left outside `docs/` and `CHANGELOG.md`. `python3 scripts/validate.py` → `Validation passed (37 markdown files checked).`, exit 0 (37, not the log's 36, because the review-prompt commit adds one file). `claude plugin validate .` with a throwaway `HOME` → `√ Validation passed`.
- [x] `CHANGELOG.md` has `## 1.2.0 - 2026-12-11` naming m1-01 to m1-07. Two small omissions are should-fix 1.
- [x] SECURITY.md rows are `` `1.2.x` | Yes `` and `` `< 1.2.0` | No ``.
- [x] The progress entry has each owner command in its own code block: tag, push, `git ls-remote --tags origin v1.2.0`, release, topics. They are correct and safe as written (see below).
- [x] Nothing was published: `git tag` → empty; `git ls-remote --tags origin` → empty; `gh api repos/iamantonio/milestone-tasks/topics` → `{"names":[]}`; releases → `0`.
- [x] `python3 -m unittest discover -s tests` → `Ran 48 tests`, `OK`; all 7 `ChangelogTests` pass. PR check run `validate` on 497aec5 → `completed success`.

## Review-focus checks
- **Version consistency.** All three fields agree and validate.py's drift check enforces it. SKILL.md is 124 lines.
- **Changelog vs history.**
  - 1.0.0 (2026-12-08, 83364c3) is accurate: fdb53ee had Modes 1 to 3 and the kickoff line, and 83364c3 added the root `plugin.json` at `1.0.0`.
  - 1.1.0 (2026-12-08, 71818c8) is accurate for Modes 0/4/5, Patterns & Gotchas, templates, the example, `.claude-plugin/plugin.json`, SKILL.md `license`/`metadata`, validate.py and CI. Putting 2cd234f's hardening under 1.1.0 is right: it landed the same day with the version still `1.1.0`, and the Security bullets match the diff (SHA pins, `contents: read`, `persist-credentials: false`, link containment, symlink rejection, hidden/bidi Unicode, the SKILL.md guardrails). One overstatement is nit 1.
  - 1.2.0: each claim I checked holds. That covers the `**Base:**` line, docs updated before the commit, the `<base>..<task commit>` range and evidence ticking (m1-01). It covers the approve verdict "in any capitalization or formatting" and the README diagram through `fix` (m1-02). It covers the prefix table, the description order and the "Invoking the skill" README section (m1-03). It covers the marketplace commands, `validate.py` requiring the marketplace file and the Install in VS Code link (m1-04). It covers `gemini skills install`, `chat.plugins.enabled`, `skills-lock.json` and `--frozen-lockfile` (m1-05). And it covers six allowed keys, eight `SHARED_MANIFEST_FIELDS` (counted), `docs`/`.github` in `LINK_SCAN_DIRS`, and `copilot` new in `.claude-plugin/plugin.json` (absent at 8d58440) (m1-06). Nothing is overstated.
  - A minor bump is right: everything is additive or tightening, with no removed command.
- **SECURITY.md.** Supporting only `1.2.x` is a sound policy for a one-maintainer skill with no backports. The stated reason is slightly off (nit 3), but the outcome is right.
- **`check_changelog()`.** It accepts `## 1.2.0`, `## 1.2.0 - <date>`, `## [1.2.0]` and `## [1.2.0] - <date>`. It rejects `### 1.2.0`, `## 1.2.01`, `## 1.2.0-rc1`, `## v1.2.0` and body text. Making `CHANGELOG.md` mandatory is right here: validate.py is a repo-only script (not shipped in the skill), and the rule is exactly "bump the version, add the section", which the Patterns line now says. The tests have teeth: replacing the `check_changelog` call with `pass` makes 4 `ChangelogTests` fail. The fixture's `## 1.0.0 - 2026-01-01` makes every other `assertValid` cover the dated form. Edge cases are nit 2.
- **Owner commands.**
  - Pre-step `git checkout main && git pull --ff-only origin main` is safe: it fails rather than merging or discarding anything.
  - `git tag -a v1.2.0 -m ...` makes an annotated tag on the pulled merged `main`.
  - `git push origin v1.2.0` pushes only that tag. The only workflow triggers on `push: branches: [main]` and `pull_request`, so a tag push starts nothing.
  - `git ls-remote --tags origin v1.2.0` is read-only.
  - The `awk` extraction gives the 1.2.0 section only. `### Changed` does not match `/^## /`, and it stops at `## 1.1.0`. Its only link is absolute, so it renders correctly in the release.
  - `gh release create v1.2.0 --verify-tag --title "v1.2.0" --notes-file ...`: the flags exist in gh 2.89.0, and `--verify-tag` aborts if the tag isn't on the remote. The release defaults to non-draft and Latest, which is intended.
  - `gh api -X PUT .../topics -f 'names[]=...'` ×7 is the documented array syntax (`key[]=value1`, `key[]=value2`). PUT replaces the list, and the list is empty today. All seven names are valid topic names.
  - Nothing destructive or credential-exposing. Small polish is nit 5.
- **No publish slips into agent flow.** The steps say "not run by the agent", sit in a log entry rather than in acceptance criteria, and the summary repeats that publishing waits for the owner.
- **`blob/v1.2.0/docs/progress.md`** 404s until the tag is pushed. The log says so, and it is the right link for the release notes. README:69's `git clone --branch v1.2.0` has the same dependency, which owner step 3 now checks.
- **Scope.** All touched files are in Scope, plus the task file and progress log (handoff). README changes only line 8. The README tree omission is correctly left for m2 and carried forward.

## Findings

No blockers.

### should-fix
1. **CHANGELOG.md:13-25 (1.2.0)**: the criterion is "lists every m1 change", and two user-visible README changes are missing.
   - m1-04 replaced the old, undocumented `claude plugin install <url>` command. Anyone who used it learns from the changelog only that a marketplace was *added*, not that the old command was wrong.
   - m1-05 added the note that Gemini CLI free-tier and Google One users moved to the Antigravity CLI on 2026-06-18, which changes which install row those users should follow.
   - *Failure scenario:* a 1.1.0 user reads the release notes to see whether their install instructions changed. Nothing tells them the Claude Code command they used is gone, or that the Gemini CLI path no longer applies to free-tier users.
   - *Fix:* under `### Fixed` add "README's Claude Code install no longer uses `claude plugin install <url>`, which is undocumented; use the marketplace commands above (m1-04)." Extend the m1-05 bullet with "and notes that Gemini CLI free-tier and Google One users now use the Antigravity CLI".

### nit
1. **CHANGELOG.md:39**: "and saved review prompts and reviews under `docs/reviews/`" overstates 1.1.0. Saving `docs/reviews/m<N>-<NN>-review-prompt.md` was already in fdb53ee (SKILL.md:71). 1.1.0 added the saved review output `docs/reviews/m<N>-<NN>-review.md` that Mode 4 reads.
   - *Fix:* "and the saved reviewer output, `docs/reviews/m<N>-<NN>-review.md`, which `fix` reads".
2. **scripts/validate.py:682-685 (`check_changelog`)**: the heading match is line-based. It also matches inside a fenced code block, and it accepts unbalanced brackets (`## [1.2.0` and `## 1.2.0]` both pass).
   - *Failure scenario:* a changelog that shows a heading example in a ```` ``` ```` block (`## 1.2.0`) under `## Unreleased` passes with no real 1.2.0 section. I confirmed this on a temp copy: `Validation passed`, exit 0. Then the owner's `awk` would also pick up the wrong text.
   - *Fix:* use `rf"^## (?:\[{v}\]|{v})(?:\s|$)"` and skip lines inside fences, reusing `FENCE_RE` from `check_links`. Add one test for each case. This is low impact today.
3. **docs/progress.md:186 (m1-07 Built)**: "since no 1.1.x was ever released" is not quite true. `npx skills add` and the VS Code install pull the default branch (README:69 says so), so 1.1.0 was what users installed from 2026-12-08 until this merge.
   - *Failure scenario:* none for users, since the policy is the same. A future reader may apply the "never released" reasoning to drop a version that people do run.
   - *Fix:* "only the latest minor is supported; 1.1.0 was installable from `main` but never tagged, and its fixes ship in 1.2.0".
4. **docs/progress.md:235-242 (Milestone 1 complete)**: some open items are not carried forward.
   - (a) None of the per-agent paths were tried in a real Codex, Copilot/VS Code or Antigravity client (m1-03 and m1-05 open items; the VS Code deep link was never opened, per m1-04).
   - (b) The m1-04 and m1-05 discoveries left as candidates: the one-step `claude plugin install milestone-tasks --marketplace iamantonio/milestone-tasks`, and `agy plugin install` for Antigravity.
   - (c) The summary still says "the m1-07 review is pending". The fix commit should replace that with this review's outcome.
   - *Fix:* add (a) and (b) under "Carried forward to m2", and update the review line in the fix commit.
5. **docs/progress.md:202 and 227**: two small usability gaps in the owner steps.
   - The pre-step prints the version but nothing asserts it. A stale or unmerged `main` would get tagged after a glance.
   - Step 6 (check topics) is inline rather than in a code block like the others.
   - *Fix:* end the pre-step with `&& grep -q '"version": "1.2.0"' plugin.json && echo OK` (or `git log -1 --oneline` to show the PR 7 merge), and put step 6 in its own code block.

## Verdict
**approve**. There are no blockers. Should-fix 1 and the nits are small doc and test edits for the `m1-07 (fix)` commit, and none of them changes the owner commands' behavior.
