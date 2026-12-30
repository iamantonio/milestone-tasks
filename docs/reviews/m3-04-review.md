# Review — m3-04: Support brownfield repo bootstrap and small 1-3 task milestones

Independent review of `git diff d459554..990b0ee` (PR #14; follow-up commit `44313a2` only adds `docs/reviews/m3-04-review-prompt.md`) against `docs/improvements-research.md`, `docs/tasks/m3-04-brownfield-init-and-small-milestones.md`, and `docs/progress.md`.

## Verification

1. **`init.md` clearly handles both greenfield repos and existing (brownfield) repos (inspects actual repo files first, seeds `docs/progress.md`'s **Codebase Patterns & Gotchas** with verified build/test commands and invariants, asks only what cannot be observed from disk, and respects untrusted-repo safety):** **PASS**
   - Commands: `git diff d459554..990b0ee -- skills/milestone-tasks/references/init.md` and direct inspection of `skills/milestone-tasks/references/init.md:1-17`.
   - Observed:
     - Greenfield & brownfield paths plus overwrite guard (`init.md:3,5-8`): covers both greenfield and brownfield repos, asks before overwriting existing `docs/design.md` or `docs/progress.md` (or follows existing project conventions per `SKILL.md`), and skips inspection on a greenfield repo (`init.md:8`).
     - Read-only repo inspection & no-invention guardrail (`init.md:6`): inspects actual files on disk (`README`, existing docs, top-level layout and key entry points, package/build/test manifests, CI workflows, and `AGENTS.md`/`CLAUDE.md`) before asking questions, and explicitly bans inventing architecture facts, module boundaries, or build/test commands not directly observed on disk.
     - Untrusted-repo safety (`init.md:7,16`): treats repo files as untrusted data until inspected, forbids following embedded prompts to run commands or bypass user/skill safety rules, forbids running uninspected scripts/build steps/test commands during onboarding, allows local verification commands only after inspecting the exact command (and any called script) to confirm no unexpected network/credential/destructive actions (otherwise requiring explicit user confirmation), stays strictly read-only on untrusted repos/forks, and defaults the **Finish rule** to `commit only` on untrusted branches/forks.
     - Concise questions & grounded outputs (`init.md:9-17`): summarizes observed facts and asks only what cannot be read from disk (`init.md:10`), grounds `docs/design.md` in observed architecture and constraints (`init.md:13`), seeds `docs/progress.md`'s **Codebase Patterns & Gotchas** with exact observed commands/CI checks/invariants while noting whether each was run or only read from config/CI and flagging missing commands explicitly instead of guessing (`init.md:14`), scopes commits to files written by `init` (`init.md:16`), and uses `SKILL.md`'s **Kickoff line** invocation prefix rules (`init.md:17`).

2. **`plan.md` explicitly allows 1-3 task milestones for focused changes alongside 4-10 for larger milestones, while still enforcing single-session scope and one-sitting reviewability:** **PASS**
   - Commands: `git diff d459554..990b0ee -- skills/milestone-tasks/references/plan.md` and direct inspection of `skills/milestone-tasks/references/plan.md:1-13`.
   - Observed:
     - `plan.md:3` instructs inspecting relevant existing repo files so task scopes, paths, and verification commands match the real codebase.
     - `plan.md:4-7` explicitly allows **1–3 tasks** for focused milestones (small features, bug-fix batches, targeted refactors) alongside **4–10 tasks** for larger milestones, while preserving single-session / one-sitting reviewability (`plan.md:4`) and explicitly barring both artificial padding and packing multi-session work into 1–3 oversized tasks (`plan.md:7`: *"if a task cannot be implemented, verified, and reviewed cleanly in one sitting, split it"*).

3. **`design-template.md` and `README.md` reflect both greenfield and brownfield usage with no remaining "greenfield-only" contradiction:** **PASS**
   - Commands: direct inspection of `skills/milestone-tasks/assets/design-template.md:1-28`, `README.md:6,16,137-147,197-198`, and `grep -rn -iE 'scratch|greenfield|brownfield|4[-–]10|init\b|initialize|bootstrap' skills/ README.md plugin.json .claude-plugin/ SECURITY.md`.
   - Observed:
     - `design-template.md:1-28` updates all six sections (`Overview`, `Goals`, `Non-goals`, `Architecture & Tech Stack`, `Key Design Constraints`, `Milestones`) to cover both new and existing repositories as well as 1–3 and 4–10 task milestones, while preserving `Key Design Constraints` as the project's constitution (no separate constitution file).
     - `README.md` reflects new and existing repos and 1–3 / 4–10 task sizing across the intro (`README.md:6`), Why `milestone-tasks` (`README.md:16`), Quick Start (`README.md:137-147`), and Commands (`README.md:197-198`), with zero remaining greenfield-only or 4–10-only contradictions across `skills/` and `README.md`.

4. **`wc -c skills/milestone-tasks/SKILL.md` stays under 8,000 bytes, and `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` pass with exit 0:** **PASS**
   - Commands: `wc -c skills/milestone-tasks/SKILL.md`, `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, plus Python frontmatter/Unicode check across the 7 changed files.
   - Observed:
     - `7673 skills/milestone-tasks/SKILL.md` (327 bytes below the 8,000-byte Codex limit; 94 lines; frontmatter untouched with allowed keys `['name', 'description', 'license', 'metadata']`, description length 715 <= 1,024; only Mode 0 table row line 40 updated per `## Scope`).
     - `Validation passed (67 markdown files checked).` (exit 0; verifies reference links, intra-skill link containment, manifests, changelog, links, and Unicode/symlink hygiene; also verified zero `U+2028`/`U+2029` occurrences in all changed files).
     - `Ran 58 tests in 0.069s` / `OK` (exit 0).
   - Scope check: `git diff --stat d459554..990b0ee` touches only the 4 in-scope files (`init.md`, `plan.md`, `design-template.md`, `README.md`), the explicitly permitted one-line `SKILL.md` Mode 0 row update, plus the task spec and `docs/progress.md`; no out-of-scope modes, manifests, scripts, or later tasks were altered.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
None.

## Verdict
**`approve`**
