# Review — m1-01: SQLite storage & short-code generator

Reviewed commit `a4f91c2` against `docs/design.md`, `docs/tasks/m1-01-storage-and-shortener.md`, and `docs/progress.md`.

## Verification
- Re-ran `pytest -q`: **14 passed in 0.18s**.
- Confirmed `validate_url` rejects `javascript:`, `data:`, `file:`, empty hostnames, and URLs > 2,048 chars.
- Confirmed `LinkStore.init_db()` enables `PRAGMA journal_mode=WAL` and `PRAGMA busy_timeout=5000`.
- Audited all SQL statements in `src/shorty/storage.py`: every query uses `?` bindings; zero string interpolation.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
- **`src/shorty/codes.py:18`** — Docstring typo: `"bas62"` instead of `"base62"`.
  - **Failure scenario:** None (documentation only).
  - **Suggested fix:** Change `"bas62"` to `"base62"` when next touching `codes.py`.

## Verdict
**Approve.** All acceptance criteria and design constraints hold, scope is clean, and `LinkStore.resolve_and_count()` gives `m1-02` an atomic redirect + counter primitive.
