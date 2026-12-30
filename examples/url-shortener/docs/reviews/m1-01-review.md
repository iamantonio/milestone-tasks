# Review — m1-01: SQLite storage & short-code generator

Illustrative review of `git diff 7d3e0b1..a4f91c2` against `docs/design.md`, `docs/tasks/m1-01-storage-and-shortener.md`, and `docs/progress.md`.

## Verification
- `pytest -q` passed all 14 tests in 0.18 seconds, including collision retries and click counting. It is the project's full test command. The progress entry quotes the same tests failing with `ModuleNotFoundError` before the code existed.
- `pytest -q tests/test_codes.py -k rejects` passed 6 cases covering unsafe schemes, an empty hostname, an overlong URL and whitespace-only input.
- `pytest -q tests/test_storage.py -k wal` passed 1 test confirming WAL mode.
- `grep -nE 'execute\(f|%s|\.format\(' src/shorty/storage.py` returned no matches. Manual inspection of every SQL call in that file confirmed that it binds input values with `?` placeholders.

## Probes
1. Called `init_db()` a second time on a database that already held a link, as every restart does. `get_stats` still returned the link and its click count.
2. Called `resolve_and_count` 100 times from each of 8 threads for the same code. `get_stats` reported 800 clicks, and no call raised `database is locked`.
3. Called `resolve_and_count` with a code that was never created, as a mistyped link does. It returned `None`, and the clicks of the existing link didn't change.
4. Passed `HTTPS://Example.com/Path` to `validate_url`. It was accepted, and the path kept its capital letter.

Not checked: a full disk, and two server processes writing to the same database file.

## Findings

### Blockers
None.

### Should-fix
None.

### Nits
- **`src/shorty/codes.py:18`** — Docstring typo: `"bas62"` instead of `"base62"`.
  - **Failure scenario:** A developer searching for `base62` misses the generator’s docstring.
  - **Suggested fix:** Change `"bas62"` to `"base62"` when next touching `codes.py`.

## Verdict
**`approve`**
