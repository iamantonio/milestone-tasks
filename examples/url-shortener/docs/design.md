# Shorty — URL Shortener Design

## Overview
Shorty is a small, self-hosted HTTP URL shortener backed by SQLite. It provides a minimal JSON API for creating short codes, HTTP `302` redirects for resolving them, and basic click counts.

## Goals
- Deterministic, collision-safe short code generation (7-character base62)
- Zero external infrastructure beyond a single local SQLite file
- Strict URL validation (`http://` and `https://` only)

## Non-goals
- User accounts, OAuth, or multi-tenancy (deferred to a future milestone)
- Custom vanity slugs or expiration policies in `m1`

## Architecture & Tech Stack
- Python 3.12+, standard library `sqlite3`, FastAPI + Uvicorn, `pytest`
- `src/shorty/storage.py`: SQLite schema, connection helper, and CRUD operations
- `src/shorty/codes.py`: base62 code generation and URL validation
- `src/shorty/api.py`: FastAPI routes (`POST /links`, `GET /{code}`, `GET /links/{code}/stats`)

## Key Design Constraints
- **URL Safety:** Reject any URL whose scheme is not `http` or `https`, or whose length exceeds 2,048 characters. Never redirect to `javascript:`, `data:`, or `file:` URLs.
- **SQL Safety:** All SQLite queries must use parameterized bindings (`?`) — no string interpolation.
- **Concurrency:** Enable SQLite WAL mode on database initialization so concurrent reads/redirects do not block on writes.
- **No PII in logs:** Do not log client IP addresses or full query strings of target URLs.

## Milestones
- **m1:** Core SQLite storage, code generator, HTTP API, and integration tests
- **m2:** Rate limiting, custom slugs, and link expiration
