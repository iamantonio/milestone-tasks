# Project Progress

**Finish rule:** commit only

## Status

| Task | Title | Status | Depends on | Review |
| --- | --- | --- | --- | --- |
| m1-01 | SQLite storage & short-code generator | done | none | approved |
| m1-02 | HTTP API routes (shorten, redirect, stats) | todo | m1-01 | — |
| m1-03 | End-to-end integration tests & CLI runner | todo | m1-02 | — |

## Codebase Patterns & Gotchas
- Full test command: `pytest -q` (uses temporary `tmp_path` SQLite DBs; never writes to repo root).
- `LinkStore.init_db()` enables `PRAGMA journal_mode=WAL` and `PRAGMA busy_timeout=5000`; callers must invoke `init_db()` once on startup.
- `validate_url()` strips surrounding whitespace before checking scheme and rejects URLs without a hostname (e.g. `https://`).
- `LinkStore.create_link()` retries up to 5 times only when a short-code collision violates the unique constraint before raising `CodeGenerationError`.

## Log

### 2026-04-01 — Milestone 1 planned
- Split `m1` into 3 dependency-ordered tasks under `docs/tasks/` based on `docs/design.md`.

### 2026-04-01 — m1-01: SQLite storage & short-code generator
- **Base:** 7d3e0b1
- **Built:** `src/shorty/codes.py` (URL validation + `secrets`-backed 7-char base62 generator), `src/shorty/storage.py` (`LinkStore` with WAL mode, atomic click increment, collision retries), and unit tests in `tests/test_storage.py` and `tests/test_codes.py`.
- **Files changed:** `pyproject.toml`, `src/shorty/__init__.py`, `src/shorty/codes.py`, `src/shorty/storage.py`, `tests/test_codes.py`, `tests/test_storage.py`
- **Test first:** `pytest -q` before the code -> `ModuleNotFoundError: No module named 'shorty'`, `2 errors`; after it -> `14 passed`
- **Full suite:** `pytest -q` after the last edit -> `14 passed in 0.18s`; failures: None
- **Acceptance:**
  - `pytest -q` → `14 passed in 0.18s`.
  - `pytest -q tests/test_codes.py -k rejects` → `6 passed` (`javascript:`, `data:`, `file:`, empty hostname, 2,049-char URL, whitespace-only).
  - `pytest -q tests/test_storage.py -k wal` → `1 passed`; the test asserts `PRAGMA journal_mode` returns `"wal"`.
  - `grep -nE 'execute\(f|%s|\.format\(' src/shorty/storage.py` → no matches; every `execute` call passes a `?` parameter tuple.
- **Discoveries for next tasks:** `LinkStore.resolve_and_count(code)` returns `None` when a code does not exist and atomically increments `clicks` in a single `UPDATE ... RETURNING target_url` statement (requires SQLite 3.35+, bundled with Python 3.12). `m1-02` should call this directly in `GET /{code}` instead of separate read + write queries.
- **Open items:** None.

### 2026-04-01 — m1-01 review approved
- Independent reviewer verified `7d3e0b1..a4f91c2`: 0 blockers, 0 should-fix, 1 nit (docstring typo in `codes.py`, deferred). Verdict: **approve**.
