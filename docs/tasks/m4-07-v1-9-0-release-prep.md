# m4-07: Prepare v1.9.0 release

**Status:** done
**Base:** 238b680
**Depends on:** m4-01, m4-02, m4-03, m4-04, m4-05, m4-06

## Goal
The repository is ready to release as `v1.9.0`: versions, changelog, security policy, README and example agree with the shipped skill, and the owner has exact publish commands. Nothing is tagged or published.

## Context
- Same pattern as [m3-07](m3-07-v1-8-0-release-prep.md). Tags, releases and marketplace submissions need the owner each time.
- `scripts/validate.py` enforces matching versions in `plugin.json`, `.claude-plugin/plugin.json` and `SKILL.md`, and a matching heading in `CHANGELOG.md`.
- `v1.8.0` was tagged and released on 2026-12-30.
- Constraints and the follow-up review of `m4` itself: [m4-design.md](../m4-design.md#after-m4).

## Scope
May change:
- `plugin.json`, `.claude-plugin/plugin.json`, `skills/milestone-tasks/SKILL.md` (version `1.8.0` to `1.9.0`), and `.claude-plugin/marketplace.json` only if a shared field changed.
- `CHANGELOG.md`: a `## 1.9.0 - <date>` section covering `m4-01` to `m4-06`.
- `SECURITY.md`: supported versions `1.9.x` and `1.8.x`, and the security model if `m4` changed it.
- `README.md` and `examples/url-shortener/`: small inconsistencies left by `m4-01` to `m4-06`.

Out of scope:
- Creating or pushing tags, publishing a release, or changing GitHub settings.
- Changes to what any mode does, or to `scripts/validate.py`.

## Inputs / outputs
- Reads: `git log v1.8.0..HEAD`, the progress entries of `m4-01` to `m4-06`, the manifests and docs.
- Produces: a release-ready tree, and the owner's publish commands in this task's progress entry.

## Acceptance criteria
- [x] All three version fields say `1.9.0`, and `CHANGELOG.md` has a `## 1.9.0` section whose every line matches a merged change.
- [x] The changelog names the behavior changes a current user will notice: `run` and `next` can stop on a plan review, a milestone now needs a final review before it closes, `plan` asks before writing files, and behavior changes need a failing test first.
- [x] `CHANGELOG.md` and `README.md` claim better review results only if the counts recorded in `m4-04` show them.
- [x] `README.md`'s diagram, command table, guardrails, files list and repository tree match the skill files.
- [x] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and `python3 evals/run_evals.py --dry-run` exit 0, and `wc -c skills/milestone-tasks/SKILL.md` prints less than 8,000.
- [x] `claude plugin validate .` exits 0, or is recorded as `[unverified]` with the reason.
- [x] The whole live suite, `python3 evals/run_evals.py --agent claude`, is run once and its results recorded, or recorded as `[unverified]` with the reason. *(Met by the last option: the live suite was not run.)*
- [x] `git tag -l v1.9.0` prints nothing, and the progress entry lists the owner's exact publish commands and how to run the milestone review on `m4`.

## Review focus
- Compare every changelog line with the actual commits.
- Look for text that still says a milestone closes with its last task review.
- Confirm that no tag, release or deploy command was run.
