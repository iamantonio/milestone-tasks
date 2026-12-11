# m1-04 review

Reviewed `git show 1bf235c` (equivalent to `git diff 30e2e18..1bf235c`; PR #4, head 6caac2b, whose only other commit adds `docs/reviews/m1-04-review-prompt.md`) against `docs/tasks/m1-04-claude-marketplace.md`, `docs/improvements-research.md` (#1, section 6 sources) and `docs/progress.md`. Official docs were re-checked live on 2026-12-11: code.claude.com/docs/en/plugins/marketplace-reference, code.claude.com/docs/en/plugin-marketplaces (served as /en/plugins/create-marketplace), code.visualstudio.com/docs/agent-customization/agent-plugins and code.visualstudio.com/docs/agents/reference/agent-plugin-reference. Every `claude plugin` command below ran with `HOME` set to a fresh `mktemp -d`, never against a real Claude config.

## Acceptance criteria (re-verified)
- [x] Marketplace file: `json.load` parses it. Top-level `name` is `iamantonio-milestone-tasks`, which is not in the docs' reserved list and has no `claudeai-` prefix. `owner.name` is `Tony Vargas`. `plugins` has exactly one entry, `milestone-tasks`, with `source: "./"`.
- [x] `claude plugin validate .` (Claude Code 2.1.345) on 6caac2b prints `Validating marketplace manifest: …/.claude-plugin/marketplace.json`, `Provides: skills: milestone-tasks:milestone-tasks`, one plugin-directory warning `ICON_MISSING` ("These plugin directory checks do not change the result below") and `√ Validation passed`, exit 0. The log quotes the result line and the warning.
- [x] README.md:97-98: `claude plugin marketplace add iamantonio/milestone-tasks` and `claude plugin install milestone-tasks@iamantonio-milestone-tasks`. No `claude plugin install https://` remains anywhere outside docs/.
- [x] README.md:53 has both the raw link `vscode://chat-plugin/install?source=iamantonio%2Fmilestone-tasks&plugin=milestone-tasks` and the `vscode.dev/redirect` wrapper. Decoding: the wrapper's `url` parameter equals the raw link exactly, and the raw link's query decodes to `source=iamantonio/milestone-tasks`, `plugin=milestone-tasks`. The wrapper is character-for-character the VS Code docs example (`…source%3Downer%252Frepo%26plugin%3Dplugin-name`) with owner/repo and plugin name substituted, so the `%252F` double-encoding matches.
- [x] Mismatch check on a temporary `git archive` copy: entry renamed to `milestone-taskz` → `validate.py` exit 1. Note that `claude plugin validate` **passes** that same mismatched copy (`√ Validation passed`), so this check catches something the official validator does not.
- [x] `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0. CI uses Python 3.12, so `Path.is_relative_to` (3.9+) is fine. No dependencies were added.

### Beyond the criteria: install from GitHub works now
The log lists the GitHub-source install as untestable until merge. Claude Code accepts `owner/repo#ref` for a `github` source (marketplace-reference, "Marketplace sources" table), so I ran it against the PR branch:
`claude plugin marketplace add 'iamantonio/milestone-tasks#claude/project-thread-rt97kc'` → `Cloning repository … Clone complete, validating marketplace… √ Successfully added marketplace: iamantonio-milestone-tasks`. Then `claude plugin install milestone-tasks@iamantonio-milestone-tasks` → `√ Successfully installed plugin`, and `claude plugin list` shows `Version: 1.1.0`, `Status: √ enabled`. The download folder under `~/.claude/plugins/marketplaces/` is `iamantonio-milestone-tasks`, the same as the marketplace name. The repo is public (`gh api repos/iamantonio/milestone-tasks` → `visibility: public`). After merge the only difference is the default branch, so the README commands should work as written. I also repeated the local-path install: same result.

## Review-focus checks
- **`source` path rules.** On temp copies, through both `validate.py` and `claude plugin validate`:
  - `./../x`: both fail (Claude: `Path contains ".."`).
  - `./a..b` (an existing directory): both pass. `Path(...).parts` is `('a..b',)`, so it isn't treated as `..`. That's correct, and it agrees with Claude Code.
  - `./skills\milestone-tasks`: `validate.py` fails with "is not a directory in the repo", because on Linux the backslash is part of the filename. Claude's validator passes it. The docs say Claude Code refuses a backslash after `./` on macOS/Linux at load time, so failing is the safer result. The message is indirect, but this is m1-06 territory.
  - `.`: `validate.py` fails, while Claude passes it, and the docs say `"."` on its own means the root itself. See nit 2.
- **Deep-link encoding.** Verified above. Whether VS Code reads `.claude-plugin/marketplace.json` is not stated on the agent-plugins pages. However, the authoring reference gives `anthropics/claude-code` (a repo whose marketplace lives at `.claude-plugin/marketplace.json`) as its example marketplace source, so this is likely, but I have not seen it work. Not opened in VS Code (none here).
- **Marketplace name = `<owner>-<repo>`.** The implementer's reading holds. The docs say Claude Code "downloads a marketplace added from a `github` source such as `acme/x-tools` through a folder named `acme-x-tools`, whatever that marketplace's own `name` is. While that marketplace is registered under a name other than `acme-x-tools`, `claude plugin marketplace add` refuses a *different* marketplace named `acme-x-tools`". So the rule only bites when a marketplace's name differs from its folder. Choosing name == folder is the one choice that can never trip it, and the live GitHub add above confirms it. Keep it.
- **Reserved-name list (validate.py:23-31).** I compared it item by item with the live "Reserved names" section: 14 official names, 3 community names, 2 plugin-directory names, and 5 non-marketplace names (`inline`, `builtin`, `skills-dir`, `synced`, `claude-plugin-test`). All 24 match, and so does the `claudeai-` prefix. Rules not encoded:
  - Impersonation heuristics (`official-claude-plugins`).
  - "Another spelling", which `NAME_RE` already blocks for dots.
  - JS member names (`constructor`, …), which `NAME_RE` blocks except all-lowercase `constructor`.
  - Desktop's `org`, `org-provisioned` and `unknown` (a warning only).

  None of these matter for this repo's fixed name. A small, dated, sourced list is fine here, and m1-06 already "builds on the marketplace check". Leave it.
- **Two errors for one mismatch.** Confirmed (see nit 3). It's minor.
- **`NAME_RE` stricter than Claude Code's rule.** The docs allow letters, digits, `.`, `_` and `-`. `validate.py` rejects e.g. `Iamantonio.Milestone_Tasks`, which Claude passes. That doesn't matter for this repo, and the implementer already flagged it for m1-06. Not a finding.
- **No real-config installs.** The log says a throwaway `HOME` was used, and nothing in the diff runs network or install commands. Fine.
- **Scope and data.** Changes are limited to the five listed files and stay inside the task's Scope. The owner name and GitHub URL in `marketplace.json` already appear in both `plugin.json` files. No secrets.

## Findings

No blockers. No should-fix.

### nit
1. **scripts/validate.py:266**: the marketplace check runs only `if marketplace_path.exists()`. The README now tells every Claude Code user to install through that file. If `.claude-plugin/marketplace.json` is deleted or renamed, both install commands break, but `validate.py` still passes (confirmed on a temp copy with the file removed: exit 0).
   - *Failure scenario:* a later refactor moves the manifest, CI stays green, and `claude plugin marketplace add iamantonio/milestone-tasks` fails for users.
   - *Fix:* add `else: errors.append("Missing .claude-plugin/marketplace.json (the README's Claude Code install needs it)")`, mirroring how a missing root `plugin.json` is treated.
2. **scripts/validate.py:195**: a bare `"."` source is rejected with "must start with './' and not use '..'", but the marketplace reference says "`"."` on its own means the root itself", and `claude plugin validate` accepts it.
   - *Failure scenario:* someone writes `"source": "."`, which is valid per the docs. CI fails with a message that blames the wrong thing.
   - *Fix:* accept `source == "."` as the root (e.g. `if source != "." and (not source.startswith("./") or …)`), or defer it to m1-06 and note it there. Low priority, since the repo uses `"./"`.
3. **scripts/validate.py:204-213**: a root-sourced entry with the wrong name produces two errors for one cause: `plugins[0] name ('milestone-taskz') != plugin.json name ('milestone-tasks')` and `no plugin entry named 'milestone-tasks'`. That's slightly noisy, though not wrong.
   - *Fix:* skip the final "no plugin entry named" error if the root-mismatch error already fired, e.g. track a `root_mismatch` flag. Optional.
4. **README.md:53**: the link text gives one prerequisite (`chat.plugins.enabled`). The VS Code docs list two: "Plugin deep links require `chat.plugins.enabled` to be enabled **and Copilot Agent Host support to be available**. If no suitable session exists, VS Code prompts the user to create one."
   - *Failure scenario:* a user with the setting on but no Agent Host support clicks the link and gets nothing obvious.
   - *Fix:* "which needs `chat.plugins.enabled` turned on and Copilot Agent Host support".
5. **docs/progress.md:123**: the open item "The GitHub-source install … can only be checked after this merges to `main`" is now out of date. It was checked against the PR branch via `owner/repo#ref` (see above).
   - *Fix:* reword it to "Verified from the PR branch with `claude plugin marketplace add 'iamantonio/milestone-tasks#claude/project-thread-rt97kc'` (throwaway HOME): added and installed. Re-check on `main` after merge is optional. The VS Code deep link was not opened in VS Code (none here)."

## Not verified
- The VS Code deep link and VS Code's reading of `.claude-plugin/marketplace.json` were not exercised, because VS Code isn't available here. The encoding is checked against the docs. Marketplace support is inferred from the docs using `anthropics/claude-code` as a marketplace example.
- The GitHub install was run from the PR branch, not from `main`.

## Verdict
**approve**, with 0 blockers and 0 should-fix. The marketplace is correct per the live docs, installs from GitHub today, and `validate.py` catches the entry/plugin name mismatch that `claude plugin validate` misses. Nits 1, 4 and 5 are one-liners worth folding into the `m1-04 (fix)` commit. Nits 2 and 3 can go to m1-06.
