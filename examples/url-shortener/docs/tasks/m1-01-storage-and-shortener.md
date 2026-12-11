# m1-01: SQLite storage & short-code generator

**Status:** done
**Base:** 7d3e0b1
**Depends on:** none

## Goal
Create the foundational package layout, strict URL validator, cryptographically random 7-character base62 short-code generator, and SQLite `LinkStore` layer with WAL mode and collision-safe inserts.

## Context
- Applies [docs/design.md](../design.md) sections **Architecture & Tech Stack** and **Key Design Constraints** (URL Safety, SQL Safety, Concurrency).
- First task in `m1`; no prior task dependencies.

## Scope
Create:
- `pyproject.toml`
- `src/shorty/__init__.py`
- `src/shorty/codes.py`
- `src/shorty/storage.py`
- `tests/test_codes.py`
- `tests/test_storage.py`

Out of scope:
- FastAPI application, HTTP routes, Uvicorn entrypoint (handled in `m1-02` and `m1-03`).

## Inputs / outputs
- Reads: `docs/design.md`
- Produces: Python package `shorty` with `validate_url`, `generate_code`, and `LinkStore` (`init_db`, `create_link`, `resolve_and_count`, `get_stats`), backed by SQLite at a configurable path.

## Acceptance criteria
- [x] `pytest -q` runs and passes all unit tests covering URL validation, code generation, CRUD, collision retry, and click counting.
- [x] `validate_url` rejects `javascript:`, `data:`, `file:`, empty hostnames, and URLs > 2,048 chars.
- [x] `LinkStore.init_db()` sets SQLite `journal_mode` to `wal` (verified by test).
- [x] All SQL statements use parameterized bindings (`?`).

## Review focus
- Collision retry logic: ensure only `UNIQUE` constraint violations trigger a retry, not unrelated `sqlite3.IntegrityError` or database lock errors.
- Randomness source: use `secrets` rather than `random` for short codes.
- SQLite connection cleanup: ensure connections close cleanly (context managers) and don't leak file descriptors.
