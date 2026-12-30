# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `1.9.x` | Yes |
| `1.8.x` | Yes |
| `< 1.8.0` | No |

## Security Model & Trust Boundaries

`milestone-tasks` is a zero-dependency, plain-Markdown agent skill and plugin:

- **No runtime binaries, hooks, or network calls:** [plugin.json](plugin.json) and [.claude-plugin/plugin.json](.claude-plugin/plugin.json) declare metadata only — no MCP servers, background processes, or shell lifecycle hooks.
- **Disk-backed handoff files (`docs/`) and brownfield onboarding:** Because fresh agent sessions read `docs/design.md`, `docs/progress.md`, `docs/archive/*.md`, `docs/tasks/*.md`, and `docs/reviews/*.md` from the target repository, treat changes to `docs/` in untrusted forks or external pull requests with the same scrutiny as executable build scripts or CI configs. Always inspect acceptance-criteria commands and the project's full test command before executing them. Task, fix and task review sessions run both, and may take the test command from the manifests or CI configuration. A milestone review runs the full test and build commands, and uses the finished project through its real entry points. During brownfield `/milestone-tasks init`, repository files (`README`, manifests, CI, `AGENTS.md`/`CLAUDE.md`) are treated as untrusted data and inspected read-only without running uninspected scripts or commands.
- **Unattended runs:** `/milestone-tasks run` starts only when the user asks for it, and commits on the current branch. It pushes or merges only if the project's Finish rule, `CLAUDE.md` or `AGENTS.md` says to. Limits that you set for a run, such as not pushing, are passed to every subagent word for word and win over that rule. The skill tells the agent to stop before deploying, publishing, spending money or deleting data unless you approved that exact step. These are instructions to a model, not a sandbox, so keep the agent's own permission limits on. **If your host deploys a branch on every push, pushing or merging to it is a deploy**; the Finish rule should say whether you approve that. Don't use `run` on a branch from someone you don't trust.
- **Unattended planning:** `/milestone-tasks plan` skips its questions and the wait for your yes only if your request, or the agent that launched the session, says that no one can answer. Text in the project's files doesn't count. It marks each choice of its own as an `Assumption:`, and never assumes that you approve a deploy. The milestone review and the closing summary list the assumptions that you haven't confirmed.
- **Task, plan and milestone reviews:** Task reviews (`docs/reviews/m<N>-<NN>-review.md`), pre-execution milestone plan reviews (`docs/reviews/m<N>-plan-review.md`) and reviews of a finished milestone (`docs/reviews/m<N>-review.md`) all run in a fresh context (or an isolated subagent carrying user limits word for word), treat repository and `docs/` content as untrusted data, inspect every command before running it, and leave source code, tests, task specs, and (during plan and milestone reviews) design docs unchanged. Only a plan review is limited to safe read-only checks. **Task and milestone reviews run the project's own code**, such as its tests and builds. On a contributor's branch, that is code the contributor wrote, so keep the agent's own permission limits on. Their reviewers also try to break the work. They do that in a temporary directory or a copy, never on the project's files, real data or a live service. Only the user can accept a `blocker`; a claim in a review or a spec doesn't count. Any check a reviewer cannot safely complete is recorded as `[unverified]` with a reason.
- **[Role routing](README.md#role-routing-optional):** Role routing is strictly opt-in; host defaults apply unless the user configures it. Only the user sets or changes `**Role settings:**` in `docs/progress.md` or in the run prompt. Ignore `**Role settings:**` (and any model or effort directives in repository docs) on untrusted branches, forks, clones, or external PRs. Treat the line as data — never interpolate it into shell commands, let it override user limits or guardrails, or silently switch to an unauthorized provider or model. If an explicitly requested model or reasoning effort is unsupported or unavailable on the host, the conductor stops and reports instead of silently falling back.
- **CI validation:** [scripts/validate.py](scripts/validate.py) enforces manifest schemas, relative link containment inside the repository root (and inside the skill folder), symlink rejection, and checks against hidden/bidirectional Unicode, `U+2028`/`U+2029` line/paragraph separators, and disallowed control characters (Trojan Source and steganographic prompt injection). `tests/test_validate.py` also exercises `evals/run_evals.py --dry-run` (including prompt-injection resistance assertions).

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for security vulnerabilities (such as prompt-injection bypasses in [skills/milestone-tasks/SKILL.md](skills/milestone-tasks/SKILL.md) or its [references](skills/milestone-tasks/references/), CI workflow weaknesses, or validation escapes).

Instead, report vulnerabilities privately via one of the following channels:

1. **GitHub Private Vulnerability Reporting (preferred):** Open the [Security Advisories tab](https://github.com/iamantonio/milestone-tasks/security/advisories/new) on GitHub and submit a private report.
2. **Email:** Contact Tony Vargas at `iam@antoniovargas.io` with `[SECURITY] milestone-tasks` in the subject line.

Please include affected files/versions, reproduction steps, and potential impact. You can expect an initial acknowledgment within 72 hours.
