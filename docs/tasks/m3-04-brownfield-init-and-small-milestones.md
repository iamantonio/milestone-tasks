# m3-04: Support brownfield repo bootstrap and small 1-3 task milestones

**Status:** done
**Base:** d459554
**Depends on:** m3-03

## Goal
Make `milestone-tasks` work naturally on existing (brownfield) repositories and small 1-3 task features or refactors, instead of assuming greenfield projects and 4-10 task milestones.

## Context
- [init.md](../../skills/milestone-tasks/references/init.md) currently targets greenfield projects only and does not instruct the agent to inspect an existing codebase before writing `docs/design.md` and `docs/progress.md`.
- [plan.md](../../skills/milestone-tasks/references/plan.md) currently says "Usually 4-10" tasks without addressing focused 1-3 task milestones. In this repo itself, `m2` had 1 task and `v1.5.0`/`v1.6.0` bypassed milestones altogether.
- Brownfield onboarding should inspect real files on disk (manifests, build/test configs, CI, `AGENTS.md`/`CLAUDE.md`) to seed `docs/design.md` and **Codebase Patterns & Gotchas** with verified facts rather than guesses.

## Scope
May change:
- `skills/milestone-tasks/references/init.md`: add a brownfield path (detect existing code/config, read stack, build/test commands, CI, and `AGENTS.md`/`CLAUDE.md`, ask only what isn't already evident, write `docs/design.md` reflecting current architecture + constraints, and seed `docs/progress.md`'s **Codebase Patterns & Gotchas** with observed commands/invariants). Keep the greenfield path concise and intact.
- `skills/milestone-tasks/references/plan.md`: explicitly support focused 1-3 task milestones for small features, bug-fix batches, or refactors alongside 4-10 tasks for larger milestones, while keeping the single-session scope and single-sitting reviewability rule.
- `skills/milestone-tasks/assets/design-template.md`: ensure headings and placeholders read naturally for both greenfield and existing repositories.
- `README.md`: update Quick Start, Commands (`init` and `plan`), and introductory copy so brownfield repos and small milestones are clearly supported.

Out of scope:
- Adding a new standalone mode or slash command (`init` and `plan` cover both flows without expanding `SKILL.md`'s mode table).
- Changing `SKILL.md` except if a one-line description in the Mode 0/1 table rows needs wording alignment (must stay < 8,000 bytes).
- Role routing (`m3-05`), evals (`m3-06`), and version bumps (`m3-07`).

## Inputs / outputs
- Reads: `references/init.md`, `references/plan.md`, `assets/design-template.md`, `README.md`.
- Produces: updated brownfield-aware `init.md`, flexible milestone-sizing guidance in `plan.md`, aligned `design-template.md`, and updated `README.md`.

## Acceptance criteria
- [x] `init.md` clearly handles both greenfield repos and existing (brownfield) repos: on an existing repo, it inspects actual repo files (`README`, build/test manifests, CI, `AGENTS.md`/`CLAUDE.md`) first, seeds `docs/progress.md`'s **Codebase Patterns & Gotchas** with verified build/test commands and invariants, asks only what cannot be observed from disk, and respects untrusted-repo safety (inspecting before executing anything). — Verified via `cat -n skills/milestone-tasks/references/init.md`: lines 3–17 define greenfield and brownfield paths, read-only inspection of `README`, manifests, CI, and `AGENTS.md`/`CLAUDE.md` before asking (line 6), untrusted-repo safety banning embedded prompt execution and uninspected scripts/commands (line 7), concise questions limited to unobserved details (lines 9–11), seeding **Codebase Patterns & Gotchas** with exact observed commands/invariants without guessing (line 14), and Finish rule / commit scoping (line 16).
- [x] `plan.md` explicitly allows 1-3 task milestones for focused changes alongside 4-10 for larger milestones, while still enforcing single-session scope and one-sitting reviewability. — Verified via `cat -n skills/milestone-tasks/references/plan.md`: lines 4–7 specify **1–3 tasks** for focused milestones (small features, bug-fix batches, targeted refactors) alongside **4–10 tasks** for larger milestones, while forbidding both artificial padding and compressing multi-session work into 1–3 oversized tasks that cannot be finished, verified, and reviewed in one sitting.
- [x] `design-template.md` and `README.md` reflect both greenfield and brownfield usage with no remaining "greenfield-only" contradiction. — Verified via `cat -n skills/milestone-tasks/assets/design-template.md` (all 6 headings and placeholders cover both new and existing repos plus 1–3 and 4–10 task milestones), `grep -nE 'brownfield|greenfield|1–3|4–10' README.md` (matches at lines 16, 141, 147, 197, 198 covering intro, Quick Start, and Commands), and `grep -rn -iE 'greenfield projects without|Optional greenfield|if starting from scratch|producing 4.10|writes 4.10|into 4.10|Usually 4.10' skills/ README.md` (no matches).
- [x] `wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0. — Verified: `wc -c skills/milestone-tasks/SKILL.md` -> `7673 skills/milestone-tasks/SKILL.md` (< 8,000); `python3 scripts/validate.py` -> `Validation passed (66 markdown files checked).` (exit 0); `python3 -m unittest discover -s tests -v` -> `Ran 58 tests`, `OK` (exit 0).

## Review focus
- Ensure brownfield `init` never invents build/test commands or architecture facts that it didn't verify on disk, and never runs uninspected scripts/commands from the repo during onboarding.
- Ensure relaxing task counts to 1-3 does not weaken the core guardrail against stuffing multi-session work into one oversized task.
- Check `SKILL.md` stays under 8,000 bytes if touched.
