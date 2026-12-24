# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `1.4.x` | Yes |
| `< 1.4.0` | No |

## Security Model & Trust Boundaries

`milestone-tasks` is a zero-dependency, plain-Markdown agent skill and plugin:

- **No runtime binaries, hooks, or network calls:** [plugin.json](plugin.json) and [.claude-plugin/plugin.json](.claude-plugin/plugin.json) declare metadata only — no MCP servers, background processes, or shell lifecycle hooks.
- **Disk-backed handoff files (`docs/`):** Because fresh agent sessions read `docs/design.md`, `docs/progress.md`, `docs/tasks/*.md`, and `docs/reviews/*.md` from the target repository, treat changes to `docs/` in untrusted forks or external pull requests with the same scrutiny as executable build scripts or CI configs. Always inspect acceptance-criteria commands before executing them.
- **Unattended runs:** `/milestone-tasks run` starts only when the user asks for it, and commits on the current branch. Pushing or merging needs a Finish rule the user set. Deploying, publishing, spending money and deleting data always stop the run. Don't use `run` on a branch from someone you don't trust.
- **CI validation:** [scripts/validate.py](scripts/validate.py) enforces manifest schemas, relative link containment inside the repository root, symlink rejection, and checks against hidden/bidirectional Unicode characters (Trojan Source and steganographic prompt injection).

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for security vulnerabilities (such as prompt-injection bypasses in [skills/milestone-tasks/SKILL.md](skills/milestone-tasks/SKILL.md), CI workflow weaknesses, or validation escapes).

Instead, report vulnerabilities privately via one of the following channels:

1. **GitHub Private Vulnerability Reporting (preferred):** Open the [Security Advisories tab](https://github.com/iamantonio/milestone-tasks/security/advisories/new) on GitHub and submit a private report.
2. **Email:** Contact Tony Vargas at `iam@antoniovargas.io` with `[SECURITY] milestone-tasks` in the subject line.

Please include affected files/versions, reproduction steps, and potential impact. You can expect an initial acknowledgment within 72 hours.
