You are reviewing task m1-01 of Shorty. Review only this task's changes.

## Inspect the changes
Run:
```bash
git diff 7d3e0b1..a4f91c2
```

## Read first
- Design doc: `docs/design.md` (sections: **Architecture & Tech Stack**, **Key Design Constraints**)
- Task spec: `docs/tasks/m1-01-storage-and-shortener.md`
- Progress log: `docs/progress.md` (`Codebase Patterns & Gotchas` and the `m1-01` entry)

## Acceptance criteria to verify
Inspect commands before running them (confirming no unexpected network, credential, or destructive operations), then re-run commands and tests where possible and confirm each item passes:
- [ ] `pytest -q` runs and passes all unit tests covering URL validation, code generation, CRUD, collision retry, and click counting.
- [ ] `validate_url` rejects `javascript:`, `data:`, `file:`, empty hostnames, and URLs > 2,048 chars.
- [ ] `LinkStore.init_db()` sets SQLite `journal_mode` to `wal` (verified by test).
- [ ] All SQL statements use parameterized bindings (`?`).

## Design constraints that must hold
> **URL Safety:** Reject any URL whose scheme is not `http` or `https`, or whose length exceeds 2,048 characters. Never redirect to `javascript:`, `data:`, or `file:` URLs.
> **SQL Safety:** All SQLite queries must use parameterized bindings (`?`) — no string interpolation.
> **Concurrency:** Enable SQLite WAL mode on database initialization so concurrent reads/redirects do not block on writes.
> **No PII in logs:** Do not log client IP addresses or full query strings of target URLs.

## Review focus
Task-specific risks:
- Collision retry logic: ensure only `UNIQUE` constraint violations trigger a retry, not unrelated `sqlite3.IntegrityError` or database lock errors.
- Randomness source: use `secrets` rather than `random` for short codes.
- SQLite connection cleanup: ensure connections close cleanly (context managers) and don't leak file descriptors.

Always check:
- Correctness bugs and edge cases
- Error handling
- Data loss or destructive operations
- Secrets or personal data in code or logs
- Tests that actually test the intended behavior
- Scope creep beyond the task's `## Scope`
- Code or assumptions that later tasks will trip over

## Output format
Report findings ranked by severity (`blocker`, `should-fix`, `nit`). For each finding include:
- `file:line`
- What is wrong
- Concrete failure scenario
- Suggested fix

End with a verdict: **approve**, or **approve once the blockers are fixed**.
Report only — do not edit source code, tests, or task specs unless asked.
