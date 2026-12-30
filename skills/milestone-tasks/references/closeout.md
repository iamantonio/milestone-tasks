# Close out a milestone

Mode 3 (**run a review**) step 5 and Mode 4 steps 3 and 6 use this file. They have their own next step: once the files below are updated, go back to it. Don't commit here: that mode's own commit includes these changes.

When every task of a milestone is `done` and the last review is settled (`approved` or `fixes applied`), close it out in `docs/progress.md`. Otherwise change nothing here.

- Append a milestone summary (what works now, open issues carried forward, unresolved review findings) linking the archive below.
- Move that completed milestone's detailed dated entries into `docs/archive/m<N>-progress.md` (updating any relative links that move one directory deeper), keeping the milestone summary and any active milestone's entries in `docs/progress.md`.
- Prune stale or superseded bullets from **Codebase Patterns & Gotchas**, keeping only active invariants (aim for <= 20 concise bullets).

When that mode ends, tell the user to open a new session for `/milestone-tasks plan m<N+1>`.
