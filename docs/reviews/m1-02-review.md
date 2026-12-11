# m1-02 review

Reviewed `git diff 187e3e0..5b84d61` (PR #2, branch `claude/project-thread-2vlyqx`) against `docs/tasks/m1-02-record-approve-verdict.md`, `docs/improvements-research.md` (#4) and `docs/progress.md`. The only other commit on the branch, c8995f5, holds the review prompt alone.

## Acceptance criteria (re-verified)
- [x] Approve branch: SKILL.md:83 step 3 "Clean approval" sets Review `approved`, appends `### <date> — m<N>-<NN> review approved` with one line naming deferred nits, says "change no code", and ends with **Stop.** SKILL.md:88 routes `approve once the blockers are fixed`, and an `approve` that lists a blocker or should-fix, on to step 4.
- [x] README: the `fix` row (README.md:158) and Quick Start step 4 (README.md:138-143) both describe recording an approval as well as fixing findings.
- [x] Dry run, done on my own copy: I copied `examples/url-shortener`, set line 7's Review to `pending` and deleted the "m1-01 review approved" entry (old lines 33-35). Then I followed Mode 4 with `m1-01-review.md`. Steps 1-2 read the review as data. At step 3 the review shows Blockers `None.`, Should-fix `None.`, 1 nit and verdict `**Approve.**`, so the branch applies. I set Review to `approved` and appended the entry the template asks for, using the example's date. `diff -r copy examples/url-shortener` showed no differences, and only `docs/progress.md` changed from the starting state. Caveat: the branch fires only if an agent reads `**Approve.**` as "exactly `approve`" (see finding 1).
- [x] `python3 scripts/validate.py` → `Validation passed (14 markdown files checked).`, exit 0. `wc -l skills/milestone-tasks/SKILL.md` → 122. Frontmatter is unchanged (keys: name, description, license, metadata). No dependencies were added. CI `validate` on c8995f5 → success.

## Review-focus checks
- **Non-approvals:** SKILL.md:88 explicitly excludes `approve once the blockers are fixed` and any `approve` that lists a blocker or should-fix. Both paths are correct.
- **Guardrails:** the branch is step 3, after the fresh-context check (step 1) and treat-as-data (step 2). Both still apply.
- **Step renumbering:** a grep for `step N` across `skills/`, `README.md`, `assets/`, `examples/` and the later task files finds only SKILL.md:92 "step 6 updates" (correct) and SKILL.md:93 "Mode 2 step 9" (Mode 2 wasn't renumbered, so this is still correct). The Patterns line at progress.md:25 is accurate.
- **Fix path now sets only `fixes applied`:** no case is lost. A clean approval, including a clean re-review after blocker fixes, now reaches `approved` through step 3. This matches this repo's own m1-01 row. See nit 4 for a gap that already existed.
- **`(review)` commit:** this is the right call (details below).

## Findings

### should-fix
1. **SKILL.md:83** (also progress.md:25, :63): "If the verdict is **exactly** `approve`". The shipped example's verdict is `**Approve.** All acceptance criteria…` (examples/url-shortener/docs/reviews/m1-01-review.md:25), and real reviews vary too (this repo's m1-01 review says `**approve** — no blockers.`). "Exactly" is there to exclude "approve once the blockers are fixed", but read literally it also rejects capitalization, bold, trailing punctuation and a trailing sentence.
   - *Failure scenario:* a strict agent runs `fix m1-01` on the example. It rules that `**Approve.** All…` is not exactly `approve`, falls through to the fix path with nothing to fix, sets Review to `fixes applied` and commits as `(fix)`. That is the wrong end state, on the skill's own reference input.
   - *Fix:* "If the verdict is `approve` (in any capitalization or formatting, but not `approve once the blockers are fixed`) and the findings list 0 `blocker` and 0 `should-fix` items…". Mirror the wording in progress.md:25.
2. **README.md:31-33**: the workflow diagram, which the implementer flagged. The deferral has nowhere to land. m1-05's scope is "`README.md`: the Installation section only" (docs/tasks/m1-05-*.md, Scope), so the diagram is out of scope there too, and no later task covers it. After this change the diagram is wrong, not just incomplete. It draws `F -->|"Approved + more tasks"| C`, skipping the `fix` run that now records the approval. It routes only "Blockers found" to `fix`, while should-fix items also go there. And it now contradicts Quick Start step 4 in the same file.
   - *Failure scenario:* a user follows the diagram, goes from an approving review straight to `next`, and the task's Review stays `pending` forever. That is the exact defect #4 set out to fix, and `status` keeps flagging the task.
   - *Fix (preferred):* redraw the edges in this PR under the m1-01 precedent ("fix every sentence the change makes false"): `F --> G` labelled "save review", with G labelled `/milestone-tasks fix m1-01<br/>fix findings or record approval`; `G -->|"Blockers fixed"| F`; `G -->|"Approved + more tasks"| C`; `G -->|"Milestone complete"| H`. That is about 4 lines. *Alternative:* add "the workflow diagram (README.md:24-35)" to m1-05's Scope, so the deferral is real and not just a note in the log.

### nit
3. **docs/tasks/m1-02-record-approve-verdict.md:14, :33**: both still cite `examples/url-shortener/docs/progress.md:29-30`. Since m1-01 the entry is at :34-35 (the review prompt already uses 34-35). Criterion 3 was ticked without fixing the reference. *Fix:* change `:29-30` to `:34-35` on both lines.
4. **SKILL.md:91, :93** (this gap predates the PR, but the PR makes it easier to see): when step 8 fixes a blocker and writes a re-review prompt, Review is `fixes applied`, and Mode 5 (SKILL.md:103) flags only `pending`. A task waiting on its re-review therefore drops off `status`. *Fix:* in step 6, "set Review to `fixes applied`, or `pending` if a blocker was fixed and step 8 will request a re-review."
5. **README.md:142**: "No code changes" is accurate, but the line doesn't say the skill commits the doc update as `m1-01 (review):`, so a user may be surprised by the commit. *Fix (optional):* "…No code changes; the doc update is committed on its own."

## On the two points the implementer raised
- **Should the approve path commit? Yes, as written.** "No code changes" in the criterion and design #4 ("no other files change") is about code. It doesn't forbid committing the handoff. Since m1-01, Modes 2 and 4 both commit their own `progress.md` updates. If the approve path left `progress.md` dirty, the next `next` session would start with an unrelated uncommitted change and fold it into the next task's commit. That is the problem m1-01 fixed. The `(review)` prefix is clearly separate from `(fix)` and `(review prompt)`. Committing a saved `docs/reviews/…-review.md` alongside it is fine, because it's the input that justifies the state change.
- **README diagram deferred to m1-05:** I don't accept it as deferred. See should-fix 2: m1-05's scope excludes it.

## Verdict
**approve**, with no blockers. Findings 1 and 2 are cheap, in scope (or arguably in scope) and worth an `m1-02 (fix)` commit before merging. Finding 1 decides whether the shipped example works at all, and finding 2 keeps the README's main diagram from undoing the change.
