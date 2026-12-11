# m1-05 review

Reviewed `git show 10763b5` (equivalent to `git diff 011449c..10763b5`; PR #5, head e80a919, whose only other commit adds the review prompt) against `docs/tasks/m1-05-readme-agent-paths.md`, `docs/improvements-research.md` (#7, section 6 sources) and `docs/progress.md`. Official docs re-read live on 2026-12-11: geminicli.com/docs/cli/skills, antigravity.google/docs/skills, developers.openai.com/codex/skills (served as learn.chatgpt.com/docs/build-skills), code.visualstudio.com/docs/agent-customization/agent-plugins, github.com/vercel-labs/skills (README). Every install below ran with `HOME` and `npm_config_cache` set inside a fresh `mktemp -d`, in a temp project, never against a real agent config.

## Acceptance criteria (re-verified)
- [x] Manual table (README.md:119-121) has separate Gemini CLI, Antigravity and Codex rows. Each path matches the docs:
  - Gemini CLI `~/.gemini/skills/` or `~/.agents/skills/`: "User skills: Located in `~/.gemini/skills/` or the `~/.agents/skills/` alias."
  - Antigravity `~/.gemini/config/skills/`: App table "`~/.gemini/config/skills/<skill-folder>/` Global (all workspaces)"; CLI table "Global (all workspaces, shared with the Antigravity App)"; IDE table lists the same path. So "(App, CLI, IDE)" is correct.
  - Codex `~/.agents/skills/` (USER `$HOME/.agents/skills`) and `.agents/skills/` (REPO, scanned "from your current working directory up to the repository root").
- [x] Gemini one-liner (README.md:106) is present and not marked untested. I re-ran it: Gemini CLI 0.73.0 (`npm install @google/gemini-cli` in a temp dir), `gemini skills install https://github.com/iamantonio/milestone-tasks.git --path skills/milestone-tasks --consent` → `Successfully installed skill: milestone-tasks (scope: user, location: <HOME>/.gemini/skills/milestone-tasks)`. `--path` and `--scope workspace` match the docs' "Command options"; `/skills list` is the documented in-session command.
- [x] VS Code Option 1 (README.md:43) mentions `chat.plugins.enabled`; README.md:53 refers to "the same" setting and keeps the Copilot Agent Host prerequisite. Both match the docs ("Enable or disable support for agent plugins with the chat.plugins.enabled setting"; troubleshooting "check that chat.plugins.enabled … is set to `true`"; deep links "require chat.plugins.enabled … and Copilot Agent Host support").
- [x] Supply-chain tip (README.md:69) mentions `skills-lock.json`, `--frozen-lockfile` and `v1.2.0`. Re-ran with `skills` 1.10.1: `npx -y skills add iamantonio/milestone-tasks -a github-copilot -y` in a temp git repo wrote `skills-lock.json` version 2 with `commit` 011449c…, `computedHash`, `sourceType: github`; after `rm -rf .agents .github`, `npx -y skills install --frozen-lockfile` → `Restored milestone-tasks`, exit 0. (I used `-a github-copilot` rather than the log's `-a codex`, since the tip sits under the Copilot commands; it works there too, installing into `.agents/skills/`.)
- [x] `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0.

## Review-focus checks
- **Every path/command traces to a source.** Yes, all five pages above. Nothing in the diff lacks a source.
- **Copilot rows kept.** Option 2 `-a github-copilot` (README.md:60, :66), the Option 3 table (:77-78) and the Copilot Agent Host note (:53) are all still there.
- **Antigravity claims.** Both hold, quoted from the CLI tab: "The Antigravity CLI also loads skills from `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, which the Antigravity App doesn't read." The IDE tab lists only `.agents/skills/` and `~/.gemini/config/skills/` (plus legacy `~/.gemini/antigravity/skills/`), so "the App and IDE don't" is right.
- **Lockfile wording.** Not an overclaim. The README says "Project installs are recorded in `skills-lock.json`", the v2 lock "records a `computedHash`" that `install --frozen-lockfile` compares, and for a Git source "the entry also records the `commit` … `skills install` (with or without `--frozen-lockfile`) … fetch that commit, not the latest commit on `ref`". "Restore exactly that version" is a fair summary. See nit 1 for the `-g` gap.
- **`v1.2.0` before the tag exists.** Acceptable. `git ls-remote --tags origin` is empty today, so the old `v1.1.0` example was already a dead tag; this is no regression, the task spec asks for `v1.2.0`, and m1-07's Context now records it. The only gap is that m1-07 has no step that confirms the example works once tagged (nit 2).
- **README.md:8 "Gemini / Antigravity".** Outside the Installation-only scope, so leaving it is right for this task. It's harmless (it's a "works with" list), but now reads inconsistently with the new heading. See nit 3.
- **Scope.** README edits stay inside Installation. The `docs/tasks/m1-07-release-prep.md` Context line is task-file bookkeeping, which the constraints allow. No dependencies added, no secrets.

## Findings

No blockers.

### should-fix
1. **README.md:101-108**: the Gemini CLI subsection doesn't mention that Gemini CLI is no longer available to many users. geminicli.com currently shows a banner on the skills page: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
   - *Failure scenario:* a free-tier or Google One user reads "Gemini CLI skill install", tries `gemini skills install …`, and either has no working Gemini CLI or can't sign in. The README never tells them the Antigravity path is the one that applies to them.
   - *Fix:* add one sentence to the subsection, e.g. "Gemini CLI is now for paid and enterprise accounts; free-tier and Google One users were moved to the Antigravity CLI (see the Antigravity row below)." Cite the geminicli.com banner in the progress log.

### nit
1. **README.md:69**: "A project install records … in `skills-lock.json`" follows directly after the `-g` command (README.md:66). A global install doesn't write `skills-lock.json`; I checked: `npx skills add … -a github-copilot -g` left the project with only `.git`, and wrote `~/.agents/.skill-lock.json`, which isn't something you commit.
   - *Failure scenario:* a user who picked the global install looks for `skills-lock.json` to commit and finds none.
   - *Fix:* "A project install (without `-g`) records …".
2. **docs/tasks/m1-07-release-prep.md (Acceptance / owner checklist)**: Context notes the README clones `v1.2.0`, but nothing in m1-07 checks the example works after the owner tags.
   - *Failure scenario:* the tag is created under another name (e.g. `1.2.0`) and the README example stays broken.
   - *Fix:* add an owner-run verification command to m1-07's checklist, e.g. `git ls-remote --tags origin v1.2.0` (or `git clone --depth 1 --branch v1.2.0 https://github.com/iamantonio/milestone-tasks.git`) after pushing the tag.
3. **README.md:8**: "Gemini / Antigravity" now disagrees with the Installation heading "Gemini CLI, Antigravity". Out of scope for m1-05; since no later task owns README.md:8, either note it in m1-07's Context (if the owner is fine with m1-07 touching that one line) or leave it. Low priority.

## Not verified
- No real Antigravity, Codex or VS Code install was exercised (none available here). Those paths are checked against the docs only.
- The Gemini one-liner was run from `main`'s current content (the default branch); the skill folder it installs is unchanged by this PR.

## Verdict
**approve**
