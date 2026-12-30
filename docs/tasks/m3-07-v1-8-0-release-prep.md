# m3-07: Prepare v1.8.0 release

**Status:** done
**Base:** 5bb5a53
**Depends on:** m3-01, m3-02, m3-03, m3-04, m3-05, m3-06

## Goal
Prepare the repository for the `v1.8.0` release—synchronized manifests, updated changelog and security policy, consistent README and worked example, full local validation, and copy-pasteable owner-run publish commands—without tagging or publishing anything.

## Context
- Publishing (git tags, GitHub releases, marketplace submissions) requires the owner's explicit go-ahead; this task prepares everything up to the publish commands, following the same pattern as [m1-07-release-prep.md](m1-07-release-prep.md).
- `scripts/validate.py` enforces version agreement across `plugin.json`, `.claude-plugin/plugin.json`, `skills/milestone-tasks/SKILL.md` (`metadata.version`, quoted), and a `## 1.8.0` heading in `CHANGELOG.md`.

## Scope
May change:
- `plugin.json`, `.claude-plugin/plugin.json`, `skills/milestone-tasks/SKILL.md` (bump version from `1.7.0` to `1.8.0`; `.claude-plugin/marketplace.json` only if any shared field changed).
- `CHANGELOG.md`: add `## 1.8.0 - <date>` summarizing `m3-01` through `m3-06` accurately against `git log`.
- `SECURITY.md`: update supported versions table to `1.8.x` and `1.7.x` (`< 1.7.0` unsupported) and verify the Security Model reflects all `m3` changes.
- `README.md` and `examples/url-shortener/`: fix any small cross-reference, repository tree, or wording inconsistencies left across `m3-01`..`m3-06`.
- `docs/progress.md`: record task entry and owner-run publish commands (tag, push tag, GitHub release).

Out of scope:
- Creating or pushing git tags, publishing a GitHub release, or modifying GitHub repo settings.
- Functional changes to skill modes or `scripts/validate.py`.

## Inputs / outputs
- Reads: `git log` since `v1.7.0`, all manifests, `CHANGELOG.md`, `SECURITY.md`, `README.md`, `examples/url-shortener/`, `docs/progress.md`.
- Produces: release-ready `1.8.0` tree and exact owner-run publish commands in `docs/progress.md`.

## Acceptance criteria
- [x] `plugin.json`, `.claude-plugin/plugin.json`, and `skills/milestone-tasks/SKILL.md` (`metadata.version`, quoted string) all report version `1.8.0`, and `CHANGELOG.md` has an accurate `## 1.8.0` section covering `m3-01` through `m3-06`.
- [x] `SECURITY.md` lists `1.8.x` and `1.7.x` as supported (`< 1.7.0` unsupported) and accurately describes the current skill (including role routing and plan review, with no stale shadow-mode claims).
- [x] `README.md`'s repository tree, command table, workflow diagram, and `examples/url-shortener/` are mutually consistent with all `m3` changes.
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, and `python3 evals/run_evals.py --dry-run` all pass with exit 0; `wc -c skills/milestone-tasks/SKILL.md` is strictly under 8,000 bytes.
- [x] If `claude` CLI is installed locally, `claude plugin validate .` exits 0 (otherwise record `[unverified]` with reason).
- [x] No `v1.8.0` tag or GitHub release is created (`git tag -l v1.8.0` is empty); `docs/progress.md` lists exact owner-run publish commands.

## Review focus
- Every bullet in `CHANGELOG.md`'s `1.8.0` entry matches actual commits since `v1.7.0` (no unshipped claims, no omitted breaking/behavioral changes such as removing shadow TSV logging).
- Manifest fields stay in lockstep across `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `SKILL.md`.
- Confirm zero tags were created and no release/deploy command was executed.
