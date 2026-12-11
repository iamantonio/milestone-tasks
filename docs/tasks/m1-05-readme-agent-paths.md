# m1-05: Correct the per-agent install paths and prerequisites in README

**Status:** done
**Base:** 011449c
**Depends on:** m1-04

## Goal
Every install path and command in README matches each agent's current documentation:
- Gemini CLI and Antigravity are split into separate rows.
- Codex has a row.
- The `gemini skills install` one-liner is present.
- The VS Code `chat.plugins.enabled` prerequisite is noted.
- The supply-chain tip is updated.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvement **#7**.
- Current README sections: README.md:39-51 (VS Code), 67 (supply-chain tip), 96-104 (manual paths).
- The documented paths are cited in section 6 of the report:
  - Gemini CLI: `~/.gemini/skills/`
  - Antigravity: `~/.gemini/config/skills/`
  - Codex: `~/.agents/skills/` and `.agents/skills/`

## Scope
May change:
- `README.md`: the Installation section only.

Out of scope:
- The release tag referenced by the supply-chain tip. Point it at `v1.2.0`; the tag itself is created in `m1-07`.
- Any file other than README.

## Inputs / outputs
- Reads: README.md and the report's section 6 sources.
- Produces: a corrected Installation section.

## Acceptance criteria
- [x] The manual-install table has separate rows for Gemini CLI, Antigravity and Codex, with the documented paths.
- [x] A Gemini CLI one-liner is present: `gemini skills install https://github.com/iamantonio/milestone-tasks.git --path skills/milestone-tasks`. It is marked untested unless it was actually run.
- [x] VS Code Option 1 mentions the `chat.plugins.enabled` setting.
- [x] The supply-chain tip mentions `skills-lock.json` and `--frozen-lockfile`, and references `v1.2.0`.
- [x] `python3 scripts/validate.py` passes.

## Review focus
- Every path or command must trace to a source in the report. Flag any that doesn't.
- The edits must not remove the Copilot rows the VS Code option relies on.
