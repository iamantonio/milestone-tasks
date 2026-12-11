# m1-06: Harden validate.py and give it unit tests

**Status:** done
**Base:** 011449c
**Depends on:** m1-04

## Goal
`scripts/validate.py` accepts valid YAML block scalars and rejects what would break real clients:
- non-spec frontmatter keys;
- non-schema `plugin.json` keys;
- manifest drift.

It also has stdlib `unittest` tests that run in CI.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvement **#8**.
- Known defects:
  - `scripts/validate.py:44-50` raises an error on `description: >`.
  - There is no allowed-key check at `:218-237`.
  - The schema check at `:157-166` is partial.
  - Only name and version are compared at `:177-189`.
  - The link scan at `:240-243` skips `docs/` and `.github/`.
- Builds on the marketplace check added in `m1-04`.
- Deferred from the m1-04 review (`docs/reviews/m1-04-review.md`, nits 2 and 3): accept a bare `"."` source as the repo root (the Claude Code docs allow it; `validate.py` currently rejects it with a misleading message), and report a root entry's name mismatch once instead of twice.

## Scope
May create or change:
- `scripts/validate.py`
- `tests/test_validate.py` and fixtures under `tests/fixtures/` (new)
- `.github/workflows/validate.yml`: one added step running the tests.

Out of scope:
- New third-party dependencies (stdlib only).
- The official `claude plugin validate` and `skills-ref` CI job, which is planned for m2.

## Inputs / outputs
- Reads: the repository files.
- Produces: a stricter validator, its tests and the CI step.

## Acceptance criteria
- [x] `python3 -m unittest discover -s tests -v` passes. The tests cover:
  - a folded `>` and a literal `|` description (both accepted);
  - an unknown key such as `argument-hint` (rejected);
  - a non-string `metadata` value (rejected);
  - `compatibility` over 500 characters (rejected);
  - an unknown key in `plugin.json` (rejected);
  - a mismatched `description` or `keywords` between the manifests (rejected);
  - a broken link in `docs/` (rejected).
  Evidence: `Ran 35 tests` … `OK` (Python 3.13 and 3.12); each bullet has its own test (see the progress entry).
- [x] `python3 scripts/validate.py` passes on the repo, after resolving the current `keywords` drift ("copilot") in whichever direction the log entry justifies. Evidence: `Validation passed (31 markdown files checked).`, exit 0; `"copilot"` added to `.claude-plugin/plugin.json`.
- [x] The CI workflow runs the unit tests. Actions stay pinned by SHA and `permissions: contents: read` is unchanged. Evidence: `git diff .github` adds only the step `python3 -m unittest discover -s tests -v`.
- [x] `pip` and `requirements` appear nowhere new. Evidence: `grep -rnE 'pip|requirements' scripts tests .github` → no matches, exit 1.

## Review focus
- The parser must not have false negatives on the real SKILL.md, and quoted values containing `:` must parse correctly.
- Error messages must keep the `path:line` style.
- The CI hardening from commit `2cd234f` must not regress.
