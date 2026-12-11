# m1-03: Make the kickoff line and invocation syntax correct for each agent

**Status:** done
**Base:** 24d12fd
**Depends on:** m1-02

## Goal
Each agent gets a kickoff line it can run:
- Claude Code plugin installs use `/milestone-tasks:milestone-tasks`.
- Codex uses `$milestone-tasks`.
- Copilot and Claude standalone installs use `/milestone-tasks`.
- Any agent can use the natural-language long form.

The README documents which to use.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvement **#2**, and the inspection findings on namespacing and README.md:213.
- Current kickoff section: `skills/milestone-tasks/SKILL.md:100-112`.
- Codex shortens skill descriptions when many skills are installed, so trigger words in the `description` frontmatter should come first.
- Depends on `m1-02` only to keep SKILL.md and README edits in sequence.

## Scope
May change:
- `skills/milestone-tasks/SKILL.md`: the "Kickoff line" section and the `description` frontmatter (reorder only; keep it ≤1024 characters).
- `README.md`: "Commands & Modes" (add the invocation table), the terminal tip block at lines 204–219, and "Using without installing".

Out of scope:
- Install instructions (`m1-04`, `m1-05`).
- Adding non-spec frontmatter keys such as `argument-hint`, which would break claude.ai upload.

## Inputs / outputs
- Reads: SKILL.md and README.md.
- Produces: an agent-aware kickoff rule and a README invocation table.

## Acceptance criteria
- [x] SKILL.md "Kickoff line" tells the agent to echo the invocation form it was called with, and to fall back to the long natural-language form.
- [x] The README has an invocation table with rows for Claude Code standalone, Claude Code plugin, Codex and Copilot.
- [x] The README Codex terminal example no longer uses `/milestone-tasks`.
- [x] The frontmatter `description` still matches `^[^\n]{1,1024}$`, and its first sentence names the use case and the trigger words.
- [x] Frontmatter keys are still only from {name, description, license, compatibility, metadata, allowed-tools}.
- [x] `python3 scripts/validate.py` passes.

## Review focus
- No invocation syntax may be stated that isn't backed by the sources in the research report's section 6.
- The description rewrite must not drop any trigger phrase the README "Tip" (README.md:145) promises.
