# Close out a milestone

A milestone closes when its last review settles. Mode 3 and Mode 4 open this file at that step:

- **Two or more tasks:** when the milestone review settles (`milestone-review.md` step 6, or `fix.md` under **Fix a milestone review**).
- **One task:** when its task review settles (`run-review.md` step 5, or `fix.md` step 3 or 6). It has no milestone review, because the task review covered the same diff.

They have the rest of their own step to do: once the files below are updated, go back to where you left off and finish it. Don't commit here: that mode's own commit includes these changes.

**Check first.** Change nothing here unless every task of the milestone is `done` and settled (`approved` or `fixes applied`) and, with two or more tasks, the `m<N>` row is settled too. If `docs/progress.md` already has the milestone's summary or `docs/archive/m<N>-progress.md` exists, it was closed before, and a milestone never closes twice: follow only **Already closed** below.

Then close it out in `docs/progress.md`:

- Append a milestone summary (what works now, open issues carried forward, unresolved review findings, unconfirmed assumptions) linking the archive below. Its heading is exactly `### <date> — Milestone <N> complete`: that is how every mode sees that the milestone is closed. List as unresolved findings each milestone review `blocker` the user accepted, and each failing test or task `blocker` that they accepted on a `Decisions:` line.
- In that summary, give each choice that nobody confirmed its own `Assumption:` line: every `Assumption:` line in the plan entries of `m<N>` and in its task files, except one that a later entry answers with a `Decisions:` line, and one about the **Finish rule** if that rule's line no longer ends in `(assumed)`. The next plan reads the summary, not the archive. Without the line, it would take what was built for the user's decision.
- Move that completed milestone's detailed dated entries into `docs/archive/m<N>-progress.md` (updating any relative links that move one directory deeper), keeping the milestone summary and any active milestone's entries in `docs/progress.md`. The entries of the milestone review, its fixes, their checkpoints and accepted blockers move too. The status table keeps all its rows.
- Prune stale or superseded bullets from **Codebase Patterns & Gotchas**, keeping only active invariants (aim for <= 20 concise bullets).

**Already closed:** when the milestone review of a milestone that was closed before settles, keep its record right instead:

- Move the entries of that review, its fixes, their checkpoints and accepted blockers from `docs/progress.md` into the existing archive.
- Correct the summary in place where it no longer holds: what it says about the review, what works now, open issues, unresolved findings and unconfirmed assumptions (as described above). Its heading stays as it is.
- If an older log has no archive or no summary, don't create one now. Without an archive, the entries stay in `docs/progress.md`.

When that mode ends, name each unconfirmed assumption to the user, and say that `/milestone-tasks plan m<N+1>, <answers>` confirms or corrects it. Also tell them to open a new session for the next step that the mode prints: usually `/milestone-tasks plan m<N+1>`, or something else if `m<N+1>` is already planned or a pull request isn't merged yet.
