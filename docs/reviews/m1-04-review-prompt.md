You are reviewing task m1-04 of milestone-tasks (the source repo of the `milestone-tasks` agent skill). Review only this task's changes.

## Inspect the changes
Run:
```bash
git show 1bf235c
```
(Equivalent to `git diff 30e2e18..1bf235c`.)

## Read first
- Design doc: `docs/improvements-research.md` (improvement **#1** and the section 6 sources)
- Task spec: `docs/tasks/m1-04-claude-marketplace.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas` and the `m1-04` entry)

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] `.claude-plugin/marketplace.json` parses, has a unique top-level `name` (not a reserved one such as `claude-plugins-official`), an `owner`, and one plugin entry named `milestone-tasks`.
- [ ] If the Claude Code CLI is available, `claude plugin validate .` exits 0, and the output is quoted in the log. If it isn't available, record that as an open item; don't claim it passed.
- [ ] The README Claude Code block shows `claude plugin marketplace add iamantonio/milestone-tasks` and `claude plugin install milestone-tasks@<marketplace-name>`.
- [ ] The README VS Code section includes `vscode://chat-plugin/install?source=iamantonio%2Fmilestone-tasks&plugin=milestone-tasks`, or its documented HTTPS wrapper.
- [ ] `validate.py` fails if the marketplace entry name differs from `plugin.json` `name`. Demonstrate this on a temporary copy, not by editing the real file.
- [ ] `python3 scripts/validate.py` passes.

Do not run `claude plugin marketplace add` or `claude plugin install` against your real Claude config. If you want to try them, set `HOME` to a throwaway directory first and use the local repo path as the source.

## Design constraints that must hold
> The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
> Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead. Tasks only prepare it.
> Out of scope: other agents' install docs (m1-05), broader validator hardening (m1-06), submitting to any external directory.

## Review focus
Task-specific risks:
- Path rules for `source`: `"./"` (plugin at the marketplace root) is used. Check `validate.py` rejects `..` and sources that don't start with `./` or resolve outside the repo, and that `Path(...).parts` handles odd inputs (`"."`, `"./a..b"`, backslashes).
- The deep link's URL-encoding: the raw link must encode `/` in `source` as `%2F`; the `vscode.dev/redirect` wrapper double-encodes it (`%252F`), matching the VS Code docs example. Decode both and confirm they round-trip.
- Marketplace name `iamantonio-milestone-tasks` equals the `<owner>-<repo>` download-folder name Claude Code uses for GitHub marketplaces. The log reads the docs' reserved-name rule as refusing only a *different* marketplace that claims that name. Judge whether that reading holds or a different name is safer.
- The reserved-name list in `validate.py` is copied from the docs; check it is accurate and decide whether hard-coding it belongs here or in m1-06.
- `validate.py` reports two errors for one mismatch (root entry name mismatch and "no entry named ..."). Judge whether that is noise.
- The marketplace-name check uses the repo's kebab-case `NAME_RE`, stricter than Claude Code's rule.
- No network or install commands were run against a real Claude config; the local install test used a throwaway `HOME`.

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
