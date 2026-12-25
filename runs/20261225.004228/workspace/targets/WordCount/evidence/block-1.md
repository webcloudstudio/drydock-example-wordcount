# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 6776
- execution id: 20261225.004457.810Z-ffb54ba6

## Stories built
- Establish the Python 3.11 standard-library project root and environment contract. (foundation) [story]

## Stacked context
- implements: python.md (SP 1735)
- compass: COMPASS.md (SP 720)
- implements: ARCHITECTURE.md (SP 1479)
- stack: common.md (SP 2776)

## Build directory changes
- .gitignore
- bin/test.sh
- tests/__init__.py
- tests/test_wordcount.py
- uv.lock
- wordcount.py

## Pre-build acceptance observation
- RED: 09d75be0-bbd1-5c84-8f6b-944079d89051 (ARCHITECTURE.md)
  intent: The entry point `wordcount.py` exists at the application root and imports only standard-library modules.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "09d75be0-bbd1-5c84-8f6b-944079d89051.py", line 5, in <module>
        assert Path("wordcount.py").is_file()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 56434734-408e-5ee2-9663-0701495264d4 (ARCHITECTURE.md)
  intent: The POSIX test runner `bin/test.sh` exists and is a valid POSIX sh script.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "56434734-408e-5ee2-9663-0701495264d4.py", line 4, in <module>
        assert Path("bin/test.sh").is_file()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 09d75be0-bbd1-5c84-8f6b-944079d89051 (ARCHITECTURE.md)
  intent: The entry point `wordcount.py` exists at the application root and imports only standard-library modules.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    ['__future__', 're', 'sys', 'typing']
- PASS: 56434734-408e-5ee2-9663-0701495264d4 (ARCHITECTURE.md)
  intent: The POSIX test runner `bin/test.sh` exists and is a valid POSIX sh script.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    b'' b''

## Build summary
Baseline case B08 uses NBSP and U+2028 rather than the bare control characters I first read, so the six-separator rule is consistent with it. Writing the entry point, runner, tests, and ignore rules now.The NBSP/U+2028 test I just wrote has a garbled string literal. Fixing it to use explicit escapes.All 27 tests pass under Python 3.11 and the baseline grader passes 8/8. The top of the `sh bin/test.sh` output was cut off, so I'll confirm its exit status and add the ignore file and lock file.Created the Python 3.11 standard-library project root: `wordcount.py`, the POSIX `bin/test.sh` runner, and a unittest suite. `sh bin/test.sh` exits 0 with 27 tests passing, and `python3 sources/baseline.py .` passes all 8 baseline cases.

RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- bin/test.sh
- tests/__init__.py
- tests/test_wordcount.py
- .gitignore
- uv.lock

SUMMARY:
- `wordcount.py` reads `sys.stdin.buffer`, rejects any argument with exit 2 (nothing read or written to stdout), decodes strict UTF-8 (invalid input exits 3 with diagnostics on stderr only), and prints the count plus one LF. Words are maximal runs split only on space, tab, LF, CR, VT and FF, via a regex, so NBSP and U+2028 stay inside words. It imports only the standard library.
- `bin/test.sh` is POSIX sh. It runs `python3 -m unittest discover -s tests -t . -v` from the application root and passes the exit status through.
- `tests/test_wordcount.py` covers the separator rules, boundaries (empty, one word, many words, whitespace-only), the three exit codes, and the two ARCHITECTURE acceptance checks as tests (entry point at root, stdlib-only imports). Tests run the program as a subprocess and assert on exit status and read-back bytes.
- `pyproject.toml` was already present with `requires-python = ">=3.11"` and no dependencies, so I left it as is. I ran `uv lock` to produce `uv.lock`, which has no dependencies to resolve.
- `sources/` is unchanged (git diff is empty there). I did not run git add or commit.

Checks run:
- `sh bin/test.sh`: exit 0, 27 tests OK.
- `python3.11 -m unittest discover -s tests -t . -q`: 27 tests OK, run under Python 3.11 explicitly.
- `python3 sources/baseline.py .`: 8 passed, 0 failed, exit 0.
- `sh -n bin/test.sh`: OK.

Choices I made:
- `bin/test.sh` runs plain `python3`, not a `.venv` interpreter, as ARCHITECTURE.md specifies. The stack's `bin/` logging pattern (tee to `data/logs`) is not applied because the POSIX sh requirement conflicts with the bash template. The logging can be added if you want it.
- `.gitignore` covers `__pycache__/`, `*.pyc`, `.venv/`, `.env` and `data/`.
- `sources/INSTRUCTIONS.md` is referenced by COMPASS but is not on disk. I built from ARCHITECTURE.md and the grader cases instead.

Note: the `python3` on PATH here is 3.12. The 3.11 run used `python3.11` directly.

<blueprint-decisions>
[{"spec":"ARCHITECTURE.md","severity":"Low","subject":"Test runner interpreter and logging","decision":"bin/test.sh invokes plain python3 with no .venv selection and no tee logging to data/logs, following ARCHITECTURE.md (POSIX sh, python3) over the stack's bash launcher template. Acceptable, or should it adopt the stack logging pattern?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- bin/test.sh
- tests/__init__.py
- tests/test_wordcount.py
- .gitignore
- uv.lock

SUMMARY:
Created the Python 3.11 standard-library project root: `wordcount.py` (entry point), the POSIX `bin/test.sh` runner, a unittest suite (27 tests), `.gitignore`, and `uv.lock`. `sh bin/test.sh` exits 0; `python3 sources/baseline.py .` passes 8/8. `sources/` is unchanged.
