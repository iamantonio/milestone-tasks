# m1-03: End-to-end integration tests & CLI runner

**Status:** todo
**Depends on:** m1-02

## Goal
Add a thin CLI entrypoint (`shorty serve`) that runs Uvicorn against `create_app()`, plus end-to-end integration tests verifying persistence across process restarts and concurrent redirect safety under SQLite WAL mode.

## Context
- Applies [docs/design.md](../design.md) sections **Architecture & Tech Stack** and **Key Design Constraints** (Concurrency, No PII in logs).
- Relies on `m1-01` (`LinkStore` WAL mode) and `m1-02` (`create_app`).

## Scope
Create or change:
- `src/shorty/cli.py`
- `tests/test_integration.py`
- `pyproject.toml` (add `[project.scripts]` entry `shorty = "shorty.cli:main"`)

Out of scope:
- Dockerfiles, systemd units, TLS termination, or `m2` features (rate limiting, custom slugs, expiration).

## Inputs / outputs
- Reads: `SHORTY_DB_PATH`, `--host`, `--port` CLI flags.
- Produces: runnable `shorty serve` command and integration test suite in `tests/test_integration.py`.

## Acceptance criteria
- [ ] A new test of `shorty serve` in `tests/test_integration.py` fails before the change because `shorty.cli` doesn't exist yet, and passes after it. The two integration tests below can pass at once: they check behavior that `m1-01` and `m1-02` built.
- [ ] `shorty serve --help` exits `0` and documents `--host`, `--port`, and `--db-path`.
- [ ] Integration test creates a link, shuts down and recreates the app against the same SQLite file, and verifies `GET /{code}` still redirects and preserves click counts.
- [ ] Integration test runs 20 concurrent `GET /{code}` requests against a file-backed SQLite DB and confirms final click count equals `20` with zero `database is locked` errors.
- [ ] `pytest -q` passes the full suite (`m1-01`, `m1-02`, and `m1-03`).

## Review focus
- Default bind host: default to `127.0.0.1` (not `0.0.0.0`) so local dev runs aren't exposed on the LAN by default.
- Test isolation: ensure integration tests clean up servers/files inside `tmp_path` and never touch `./shorty.db`.
- Log hygiene: confirm Uvicorn access logging configuration does not leak target URL query strings.
