# m1-02: HTTP API routes (shorten, redirect, stats)

**Status:** todo
**Depends on:** m1-01

## Goal
Expose the FastAPI HTTP layer on top of `LinkStore` so clients can create short links (`POST /links`), follow redirects (`GET /{code}`), and fetch click statistics (`GET /links/{code}/stats`).

## Context
- Applies [docs/design.md](../design.md) sections **Architecture & Tech Stack** and **Key Design Constraints** (URL Safety, No PII in logs).
- Relies on `m1-01` discovery in [docs/progress.md](../progress.md): use `LinkStore.resolve_and_count(code)` directly for `GET /{code}` so read + click increment stays atomic.

## Scope
Create or change:
- `src/shorty/api.py`
- `tests/test_api.py`
- `pyproject.toml` (only if adding `fastapi` / `httpx` test dependency)

Out of scope:
- Rate limiting, authentication, custom slugs, or CLI server entrypoint (`m1-03`).
- Changes to `src/shorty/storage.py` or `src/shorty/codes.py` unless a blocking bug is discovered (stop and ask first).

## Inputs / outputs
- Reads: `LinkStore` and `validate_url` from `m1-01`; `SHORTY_DB_PATH` environment variable (defaults to `./shorty.db`).
- Produces: `create_app(db_path: str | None = None) -> FastAPI` factory in `src/shorty/api.py` and FastAPI `TestClient` tests in `tests/test_api.py`.

## Acceptance criteria
- [ ] The new tests in `tests/test_api.py` fail before the change because `shorty.api` doesn't exist yet, and pass after it.
- [ ] `POST /links` with `{"url": "https://example.com"}` returns `201` with `{"code": "...", "url": "https://example.com"}`.
- [ ] `POST /links` with an invalid scheme (`javascript:alert(1)`) or > 2,048 chars returns `422` with a clear error message.
- [ ] `GET /{code}` returns `302` with `Location` header set to the target URL and increments click count by 1.
- [ ] `GET /{unknown}` and `GET /links/{unknown}/stats` return `404`.
- [ ] `pytest -q` passes all existing `m1-01` tests plus new `test_api.py` tests.

## Review focus
- Route ordering: ensure `/links/{code}/stats` is never shadowed by `/{code}`.
- Open redirect / header injection: verify invalid URLs cannot slip past validation or inject CRLF into `Location`.
- Logging: verify no target URL query parameters or client IP addresses are logged.
- Database lifecycle: confirm `init_db()` runs via FastAPI lifespan/startup, not at module import time.
