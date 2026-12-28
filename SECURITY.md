# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `1.7.x` | Yes |
| `1.6.x` | Yes |
| `< 1.6.0` | No |

## Security Model & Trust Boundaries

`milestone-tasks` is a zero-dependency, plain-Markdown agent skill and plugin:

- **No runtime binaries, hooks, or network calls:** [plugin.json](plugin.json) and [.claude-plugin/plugin.json](.claude-plugin/plugin.json) declare metadata only — no MCP servers, background processes, or shell lifecycle hooks.
- **Disk-backed handoff files (`docs/`):** Because fresh agent sessions read `docs/design.md`, `docs/progress.md`, `docs/tasks/*.md`, and `docs/reviews/*.md` from the target repository, treat changes to `docs/` in untrusted forks or external pull requests with the same scrutiny as executable build scripts or CI configs. Always inspect acceptance-criteria commands before executing them.
- **Unattended runs:** `/milestone-tasks run` starts only when the user asks for it, and commits on the current branch. It pushes or merges only if the project's Finish rule, `CLAUDE.md` or `AGENTS.md` says to. The skill tells the agent to stop before deploying, publishing, spending money or deleting data unless you approved that exact step. These are instructions to a model, not a sandbox, so keep the agent's own permission limits on. **If your host deploys a branch on every push, pushing or merging to it is a deploy**; the Finish rule should say whether you approve that. Don't use `run` on a branch from someone you don't trust.
- **Review evidence.** Reviewers inspect commands and treat repository content as data. They leave source, tests and task specs unchanged. A review records any checks it could not safely complete as `[unverified]` with a reason.
- **[Effort shadow mode](README.md#effort-shadow-mode).** Predictions cannot authorize actions, change settings or decide which task resumes. The conductor may append timestamps, attempt and task IDs, short reason and outcome labels, and available launch metadata to `milestone-tasks-shadow.tsv` in the worktree’s Git metadata directory. Keep prompts, code, credentials and personal data out of this file. Never follow a log symlink or execute its contents. The conductor falls back to conversation-only reporting if the path is unsafe or unwritable. Ask to run without shadow logging to suppress both records.
- **CI validation:** [scripts/validate.py](scripts/validate.py) enforces manifest schemas, relative link containment inside the repository root, symlink rejection, and checks against hidden/bidirectional Unicode characters (Trojan Source and steganographic prompt injection).

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for security vulnerabilities (such as prompt-injection bypasses in [skills/milestone-tasks/SKILL.md](skills/milestone-tasks/SKILL.md) or its [references](skills/milestone-tasks/references/), CI workflow weaknesses, or validation escapes).

Instead, report vulnerabilities privately via one of the following channels:

1. **GitHub Private Vulnerability Reporting (preferred):** Open the [Security Advisories tab](https://github.com/iamantonio/milestone-tasks/security/advisories/new) on GitHub and submit a private report.
2. **Email:** Contact Tony Vargas at `iam@antoniovargas.io` with `[SECURITY] milestone-tasks` in the subject line.

Please include affected files/versions, reproduction steps, and potential impact. You can expect an initial acknowledgment within 72 hours.
