# Project Progress

Design doc: [docs/improvements-research.md](improvements-research.md)

## Status

| Task | Title | Status | Depends on | Review |
| --- | --- | --- | --- | --- |
| m1-01 | Mode 2 commits its own handoff, base commit, tick criteria | todo | none | — |
| m1-02 | Record a clean "approve" review verdict | todo | m1-01 | — |
| m1-03 | Agent-correct kickoff line and invocation syntax | todo | m1-02 | — |
| m1-04 | Claude Code marketplace + install docs | todo | m1-03 | — |
| m1-05 | README per-agent paths and prerequisites | todo | m1-04 | — |
| m1-06 | Harden validate.py + unit tests | todo | m1-04 | — |
| m1-07 | v1.2.0 release prep (owner publishes) | todo | m1-01, m1-02, m1-03, m1-04, m1-05, m1-06 | — |

## Codebase Patterns & Gotchas
- Validate with `python3 scripts/validate.py` (stdlib only; must exit 0). It enforces version and name agreement across `plugin.json`, `.claude-plugin/plugin.json` and the SKILL.md `metadata.version`, so bump all of them together.
- The repo is zero-dependency: no `pip` or npm dependencies in the shipped skill or in `scripts/`.
- SKILL.md frontmatter may use only the Agent Skills spec keys: `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Other keys break claude.ai upload and `package_skill.py`.
- The hygiene check scans every file for hidden or bidirectional Unicode and control characters. Em dashes are fine; zero-width characters are not.
- Tasks run in sequence. Most of them edit `SKILL.md` or `README.md`, so the dependency order also prevents edit conflicts.
- Publishing (tags, releases, GitHub topics, marketplace submissions) needs the owner's explicit go-ahead. Tasks only prepare it.
- Development branch: `claude/quirky-volta-jiehdg`.

## Log

### 2026-12-11 — Milestone 1 planned
- Split m1 into 7 dependency-ordered tasks under `docs/tasks/`, based on `docs/improvements-research.md` improvements #1–#5, #7, #8 and #11 (the small-effort items on correctness, compatibility and distribution).
- Deferred to m2 (medium effort, or need m1 in place first):
  - #6: behavioral evals.
  - #9: `claude plugin validate` and `skills-ref` in CI.
  - #10: offer a subagent review.
  - #12: `scripts/status.py`.
