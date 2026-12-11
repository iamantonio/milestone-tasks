# m1-04: Ship a Claude Code marketplace and fix the Claude Code and VS Code install docs

**Status:** done
**Base:** 30e2e18
**Depends on:** m1-03

## Goal
Users can install the plugin in Claude Code with the documented two-step marketplace flow. The README shows those exact commands plus a VS Code deep link, and CI catches a mismatch between the marketplace entry name and the plugin name.

## Context
- Design: [docs/improvements-research.md](../improvements-research.md), improvement **#1**.
- README.md:93 uses an undocumented `claude plugin install <url>` form.
- The marketplace format needs a `name`, an `owner` and a `plugins[]` entry with `name` and `source`. The install id is `<entry>@<marketplace>`.
- Open question from the report: whether `"source": "./"` is accepted.

## Scope
May create or change:
- `.claude-plugin/marketplace.json` (new).
- `README.md`: the "Claude Code plugin install" block and a VS Code deep-link line in Option 1.
- `scripts/validate.py`: a marketplace JSON parse check and a check that the entry name matches `plugin.json`.

Out of scope:
- Other agents' install docs (`m1-05`).
- Broader validator hardening (`m1-06`).
- Submitting to any external directory.

## Inputs / outputs
- Reads: both `plugin.json` manifests.
- Produces: `marketplace.json`, updated README commands and a validator check.

## Acceptance criteria
- [x] `.claude-plugin/marketplace.json` parses, has a unique top-level `name` (not a reserved one such as `claude-plugins-official`), an `owner`, and one plugin entry named `milestone-tasks`.
- [x] If the Claude Code CLI is available, `claude plugin validate .` exits 0, and the output is quoted in the log. If it isn't available, record that as an open item; don't claim it passed.
- [x] The README Claude Code block shows `claude plugin marketplace add iamantonio/milestone-tasks` and `claude plugin install milestone-tasks@<marketplace-name>`.
- [x] The README VS Code section includes `vscode://chat-plugin/install?source=iamantonio%2Fmilestone-tasks&plugin=milestone-tasks`, or its documented HTTPS wrapper.
- [x] `validate.py` fails if the marketplace entry name differs from `plugin.json` `name`. Demonstrate this on a temporary copy, not by editing the real file.
- [x] `python3 scripts/validate.py` passes.

## Review focus
- Path rules for `source`: no `..`, and the path resolves inside the repo.
- The deep link has the correct URL-encoding.
- No network or install commands are run against the user's real Claude config without confirmation.
