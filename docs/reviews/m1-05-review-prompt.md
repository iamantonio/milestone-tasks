You are reviewing task m1-05 of milestone-tasks (the source repo of the `milestone-tasks` agent skill). Review only this task's changes.

## Inspect the changes
Run:
```bash
git show 10763b5
```
(Equivalent to `git diff 011449c..10763b5`.)

## Read first
- Design doc: `docs/improvements-research.md` (improvement **#7** and the section 6 sources)
- Task spec: `docs/tasks/m1-05-readme-agent-paths.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas`, including the new per-agent paths line, and the `m1-05` entry)

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] The manual-install table has separate rows for Gemini CLI, Antigravity and Codex, with the documented paths.
- [ ] A Gemini CLI one-liner is present: `gemini skills install https://github.com/iamantonio/milestone-tasks.git --path skills/milestone-tasks`. It is marked untested unless it was actually run.
- [ ] VS Code Option 1 mentions the `chat.plugins.enabled` setting.
- [ ] The supply-chain tip mentions `skills-lock.json` and `--frozen-lockfile`, and references `v1.2.0`.
- [ ] `python3 scripts/validate.py` passes.

The log says the Gemini one-liner and the `npx skills` lockfile restore were actually run. If you re-run them, set `HOME` to a throwaway directory first (and `npm_config_cache` inside it), work in a temp directory, and never touch a real agent config. `npm install @google/gemini-cli` and `npx -y skills` download packages from npm; that is expected network use.

## Design constraints that must hold
> The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
> Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead. Tasks only prepare it.
> Scope: `README.md`, the Installation section only. Out of scope: the release tag itself (created in m1-07) and any file other than README (bookkeeping in `docs/progress.md` and task files is part of every task).

## Review focus
Task-specific risks:
- Every path or command must trace to a source in the report (section 6) or the m1-05 log entry's quoted sources. Flag any that doesn't. Re-read the pages if you can: geminicli.com/docs/cli/skills, antigravity.google/docs/skills, developers.openai.com/codex/skills, code.visualstudio.com/docs/agent-customization/agent-plugins, github.com/vercel-labs/skills.
- The edits must not remove the Copilot rows the VS Code option relies on (Option 2 `-a github-copilot`, Option 3 table, the Copilot Agent Host note).
- The Antigravity row claims "App, CLI, IDE" share `~/.gemini/config/skills/`, and the Gemini subsection says the Antigravity CLI also reads `~/.gemini/skills/` but the App and IDE don't. Check both against the Antigravity docs.
- The supply-chain tip now references `v1.2.0`, which doesn't exist until m1-07's owner-run tag. Judge whether that is acceptable on `main` in the meantime (the task spec asks for it) and whether m1-07's updated Context covers it.
- The tip says the lockfile records "the source commit" and a `computedHash`, and that `--frozen-lockfile` restores "exactly that version". Check this matches the vercel-labs/skills README wording and isn't an overclaim.
- README.md:8 (outside Installation) still says "Gemini / Antigravity"; left alone for scope. Say if you think it should change.

Always check:
- Correctness bugs and edge cases
- Error handling
- Data loss or destructive operations
- Secrets or personal data in code or logs
- Tests that actually test the intended behavior
- Scope creep beyond the task's `## Scope`
- Code or assumptions that later tasks will trip over

## Output format
Report findings ranked by severity (`blocker`, `should-fix`, `nit`). For each finding include:
- `file:line`
- What is wrong
- Concrete failure scenario
- Suggested fix

End with a verdict: **approve**, or **approve once the blockers are fixed**.
Report only — do not edit any files unless asked.
