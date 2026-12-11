# m1-07: Prepare the v1.2.0 release (changelog, version bump, owner-run publish steps)

**Status:** done
**Base:** 83a21b4
**Depends on:** m1-01, m1-02, m1-03, m1-04, m1-05, m1-06

## Goal
The repo is ready to publish v1.2.0:
- The versions agree everywhere.
- `CHANGELOG.md` exists.
- SECURITY.md lists the supported versions.
- The exact tag, release and topic commands are written out for the owner to run.

The agent itself publishes nothing.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvement **#5**.
- The repo has no tags or releases, and the repo has no topics. Since m1-05, the README supply-chain tip (README.md:69) clones `v1.2.0`, which doesn't exist until this task's owner-run tag step.
- README.md:8 still says "Gemini / Antigravity", while the Installation heading says "Gemini CLI, Antigravity" (m1-05 review nit 3). This task may change that one line to match.
- Publishing (tags, releases, topics) is outward-facing and needs the owner's explicit go-ahead. This task only prepares it.

## Scope
May create or change:
- `CHANGELOG.md` (new): 1.0.0, 1.1.0 and 1.2.0 entries, with 1.2.0 summarising m1-01 to m1-06.
- `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (if it carries a version) and the SKILL.md `metadata.version`: set to `1.2.0`.
- `SECURITY.md`: the supported-versions table.
- `README.md:8`: optionally, the "works with" agent list wording only.
- `scripts/validate.py`: optionally, check that `CHANGELOG.md` has a heading for the `plugin.json` version.

Out of scope:
- Running `git tag`, `git push --tags`, creating a GitHub release or setting topics. List these as owner-run commands in the progress log entry.

## Inputs / outputs
- Reads: `docs/progress.md` entries for m1-01 to m1-06.
- Produces: a release-ready tree and an owner checklist.

## Acceptance criteria
- [x] All version fields read `1.2.0`, and `python3 scripts/validate.py` passes (it already enforces agreement between the manifests and SKILL.md).
- [x] `CHANGELOG.md` has a `## 1.2.0` section that lists every m1 change.
- [x] SECURITY.md lists `1.2.x` as supported.
- [x] The progress log entry contains the exact owner-run commands, each in its own code block:
  - tag `v1.2.0`;
  - push the tag;
  - create the release;
  - verify the tag the README clones exists: `git ls-remote --tags origin v1.2.0` (after pushing it);
  - set the topics `agent-skills`, `claude-code-plugin`, `github-copilot`, `codex`, `ai-coding-agent`, `code-review` and `spec-driven-development` via `gh api -X PUT repos/iamantonio/milestone-tasks/topics`.
- [x] No tag, release or topic change was made by the agent. Confirm with `git tag` and `git ls-remote --tags origin`.

## Review focus
- Versions must stay consistent across all manifests.
- No publish action may slip into the task.
- The changelog must be accurate against the actual m1 commits.
