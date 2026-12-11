You are reviewing task m1-03 of milestone-tasks (the source repo of the `milestone-tasks` agent skill). Review only this task's changes.

## Inspect the changes
Run:
```bash
git show 1fade05
```
(Equivalent to `git diff 24d12fd..1fade05`.)

## Read first
- Design doc: `docs/improvements-research.md` (improvement **#2**, the section 2 findings on namespacing and the Codex `codex exec` line, and the section 6 sources)
- Task spec: `docs/tasks/m1-03-agent-neutral-kickoff.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas` and the `m1-03` entry)

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] SKILL.md "Kickoff line" tells the agent to echo the invocation form it was called with, and to fall back to the long natural-language form.
- [ ] The README has an invocation table with rows for Claude Code standalone, Claude Code plugin, Codex and Copilot.
- [ ] The README Codex terminal example no longer uses `/milestone-tasks`.
- [ ] The frontmatter `description` still matches `^[^\n]{1,1024}$`, and its first sentence names the use case and the trigger words.
- [ ] Frontmatter keys are still only from {name, description, license, compatibility, metadata, allowed-tools}.
- [ ] `python3 scripts/validate.py` passes, and `wc -l skills/milestone-tasks/SKILL.md` is under 500.

## Design constraints that must hold
> The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
> SKILL.md frontmatter may use only the Agent Skills spec keys: `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Other keys break claude.ai upload and `package_skill.py`.
> Out of scope: install instructions (m1-04, m1-05); adding non-spec frontmatter keys such as `argument-hint`.

## Review focus
Task-specific risks:
- No invocation syntax may be stated that isn't backed by the sources in the research report's section 6 (Claude Code skills docs, Codex skills docs, VS Code agent-skills docs). In particular, the README Codex terminal example now uses a plain-language prompt instead of `$milestone-tasks` because no source covers `$skill` inside `codex exec`. Judge whether that is the right call.
- The description rewrite must not drop any trigger phrase the README "Tip" (README.md:147) promises. Compare the old and new `description` word for word. The criterion asks the *first sentence* to name the use case and trigger words; the new text puts the use case in sentence 1 and the trigger words in sentence 2. Judge whether that satisfies it.
- The new `description` is a plain YAML scalar containing `"$milestone-tasks"` and `/milestone-tasks:milestone-tasks`. Check it still parses (no `: ` sequence) under both `scripts/validate.py` and a real YAML parser.
- SKILL.md says `plan`, `fix` and `status` lines use the same prefix, but Modes 0, 3 and "Starting a new milestone" still print `/milestone-tasks ...` literally (they were outside this task's scope). Check whether that is contradictory enough to matter.
- README "Commands & Modes" was split into "Invoking the skill" and "Commands" subsections, and links to `#using-without-installing`. Check the anchor resolves.
- The task's own line references (SKILL.md:100-112, README.md:204-219, :145) were stale; check the edits landed in the right places.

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
