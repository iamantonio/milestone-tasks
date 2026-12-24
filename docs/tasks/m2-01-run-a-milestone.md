# m2-01: Run a whole milestone with one command

**Status:** done
**Base:** f004644
**Depends on:** m1-07

## Goal
`/milestone-tasks run <milestone>` works through a planned milestone without the user starting each session. Plans are committed, and each project states once what happens to finished commits.

## Context
- The owner picked this on 2026-12-24 from three options. Replaces deferred improvement #10 in [improvements-research.md](../improvements-research.md) (offer a subagent review).
- Evidence from four of the owner's repositories: reviews find real problems (12 of 54 reviewed tasks had a blocker, 34 had something worth fixing), one 10-task milestone took about 31 hand-started sessions, and one repository's status table lists five planned tasks whose files were never committed.
- Tested and rejected: moving the log out of `docs/progress.md`. It cut startup tokens by about 6% (111k to 104k, one run each).

## Scope
- `skills/milestone-tasks/SKILL.md`, `skills/milestone-tasks/assets/progress-template.md`.
- `README.md`, `CHANGELOG.md`, `SECURITY.md`, both `plugin.json` manifests, the example's `docs/progress.md`.
- Out of scope: `scripts/validate.py`, a status script, behavioral evals, tags and releases.

## Inputs / outputs
- Reads: a milestone planned by Mode 1.
- Produces: Mode 6, the Finish rule section, plan and checkpoint commits, version 1.4.0.

## Acceptance criteria
- [x] A run takes a pending review with a planted blocker through review, fix and re-review in separate subagents, then does the next task.
- [x] A run stops at a task that needs the owner, leaves a clean tree, and the same command finishes the milestone once the owner answers.
- [x] A run refuses to start when a task file in the table is missing.
- [x] `plan` commits only the files it wrote and points the Finish rule at an existing `CLAUDE.md` rule.
- [x] `python3 scripts/validate.py` and `python3 -m unittest discover -s tests` pass, and SKILL.md stays under 500 lines.

## Review focus
- Any path where a run could push, merge, deploy or approve its own work without the user having asked for it.
- Contradictions between Mode 6 and Modes 2 to 4 on status, commits and who writes the review prompt.
- States in which a run could loop, skip a review, or refuse to resume.
