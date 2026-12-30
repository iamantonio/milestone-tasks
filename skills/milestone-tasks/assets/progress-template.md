# Project Progress

**Finish rule:** <ask the user; if no one can answer: commit only (assumed)>
<!-- Optional for `/milestone-tasks run`: **Role settings:** task/fix: effort=medium; review: effort=xhigh (host defaults apply if omitted; user-set only) -->

## Status

| Task | Title | Status | Depends on | Review |
| --- | --- | --- | --- | --- |
| m1-01 | <title> | todo | none | — |

## Codebase Patterns & Gotchas
Durable facts, build/test commands, and traps discovered across tasks. Every fresh session reads this first. Prune stale or superseded bullets at each milestone boundary (aim for <= 20 concise bullets).

- *(Add invariants, test commands, and gotchas as tasks uncover them.)*

## Log

### YYYY-MM-DD — Milestone 1 planned
- Created task specs for `m1` under `docs/tasks/`.
- **Decisions:** <an open question and the user's answer; one line each, or leave this out>
- **Assumption:** <a choice made because no one could answer, not confirmed by the user; one line each, or leave this out>

<!-- Task handoff entries use this shape:
### YYYY-MM-DD — m1-01: <title>
- **Base:** <commit the task started from, or "none" without git>
- **Built:** <what now works>
- **Files changed:** <paths>
- **Test first:** `<test command>` before the code -> <the failure it showed>; after it -> <pass> <or: no new test: docs | configuration | refactor that keeps behavior | no test runner>
- **Full suite:** `<full test command>` after the last edit -> <result>; failures: <None, or each by name, with "already there at the base" if you saw it fail there, or the user's words if they accepted it>
- **Acceptance:** <each criterion with the command run and its observed result>
- **Discoveries for next tasks:** <facts later tasks need>
- **Open items:** <anything left open, or None>
-->

<!-- A milestone of two or more tasks is reviewed as a whole before it closes. That review adds this row under the milestone's last task:
| m<N> | Milestone review | done | <last task id> | <review> |

At milestone closeout (when that review settles, or the only task's review), append the summary under exactly this heading, which marks the milestone as closed:
### YYYY-MM-DD — Milestone <N> complete
Keep the milestone summary (linking docs/archive/m<N>-progress.md) and active milestone entries here, and move the completed milestone's detailed dated entries into docs/archive/m<N>-progress.md. -->
