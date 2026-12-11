# m1-01 review

Reviewed `git diff 32ce403..560fb6d` (PR #1, branch `claude/project-thread-kxb8fi`) against `docs/tasks/m1-01-mode2-handoff-order.md`, `docs/improvements-research.md` (#3, #11) and `docs/progress.md`.

## Acceptance criteria (re-verified)
- [x] Mode 2 order: SKILL.md:60 step 7 "Update the files *before* committing", :63 step 8 "Commit", :64 step 9 "Write the review prompt".
- [x] Base + range: SKILL.md:55 adds `**Base:** <commit>`; SKILL.md:71 and review-prompt-template.md:6-8 use `git diff <base>..<head>` and keep `git show <commit>` as shorthand.
- [x] Prompt placement: SKILL.md:64 "Leave the prompt file uncommitted, or commit it on its own as `m<N>-<NN> (review prompt)`". The PR itself follows this (505ba0a holds only the prompt).
- [x] Mode 4 order: SKILL.md:85 step 5 updates docs, :86 step 6 commits.
- [x] Ticking rule at SKILL.md:60; `grep -c '\[x\]'` on example m1-01 → 4.
- [x] `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0; `wc -l SKILL.md` → 116. validate.py imports only json/re/sys/pathlib (zero-dependency holds). Frontmatter untouched.

## Findings

### should-fix
1. **README.md:156** — the `fix` row still says "commits, and updates `docs/progress.md`", which is now the wrong order (Mode 4 updates docs, then commits). Same class of false sentence the task fixed at README:134. Fix: "re-verifies…, updates `docs/progress.md`, then commits code and handoff together."
2. **SKILL.md:55** — step 3 always writes `**Base:**` from current HEAD, including when `next` resumes an `in progress` task from a checkpoint. If anything was committed between sessions, the base moves forward and the review range silently drops the earlier work. Fix: "If the task file has no `**Base:**` line yet, add…; on resume keep the existing one."
3. **SKILL.md:63-64** — git used but commits not allowed: step 9 asks for `<base>..<task commit>` and forbids `HEAD`, but no task commit exists. An agent following it literally has no valid range. Fix: add "If you did not commit, use `git diff <base>` (working tree) and list the uncommitted files."

### nit
4. **SKILL.md:87** — Mode 4's `<previous head>` is never written down; a fix session must note `git rev-parse --short HEAD` before it starts editing. Fix: say so in step 1 or 2 of Mode 4.

## README rewording (open point)
Acceptable in spirit. The allowance exists to fix sentences that became false, minimally. Diagram nodes D/E are one logical change, and the `next` line is one sentence; both were false under the new order and nothing new was added. The implementer disclosed it in the progress log. The miss in finding 1 shows the allowance is better read as "fix every sentence the change makes false, one line each" than as a literal single line.

## Verdict
**approve** — no blockers. Findings 1-3 are cheap and in scope; worth folding into a `m1-01 (fix)` commit before merging, since m1-02 builds on this wording.
