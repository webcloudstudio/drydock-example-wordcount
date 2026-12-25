# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 3870
- execution id: 20261225.014117.683Z-a8a5da54

## Stories built
- Establish the Python CLI project and test runner. (cli-foundation) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#5dad4259-ee04-50dc-a505-afd91fa4100c: executable=python3; scope=test; authorization=existing Target environment

## Reusable compacts
- ARCHITECTURE_compact.md

## Stacked context
- implements: python.md (SP 1132)
- compass: COMPASS.md (SP 470)
- implements: ARCHITECTURE.md (SP 392)
- stack: common.md (SP 1812)

## Build directory changes
- bin/test.sh
- tests/test_wordcount.py
- wordcount.py

## Pre-build acceptance observation
- RED: 5dad4259-ee04-50dc-a505-afd91fa4100c (ARCHITECTURE.md)
  intent: The root entry point accepts piped text and completes successfully with an empty input.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/projects/drydock/.venv/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount/runs/20261225.013912/build/.drydock-candidates/7cba17d7-bf6b-4cab-b601-238926730167/fd7fb1b3-e0c7-4a3d-a89e-8b56b9bcf57a/application/wordcount.py': [Errno 2] No such f… (+20 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5dad4259-ee04-50dc-a505-afd91fa4100c.py", line 9, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 5dad4259-ee04-50dc-a505-afd91fa4100c (ARCHITECTURE.md)
  intent: The root entry point accepts piped text and completes successfully with an empty input.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0

## Build summary
<reusable-compact filename="ARCHITECTURE.md">
- Python 3.11 standard-library CLI; root entry point: `wordcount.py`.
- The CLI reads standard input and writes its result to standard output.
- `bin/test.sh` is the POSIX test entry point; automated tests live under `tests/`.
- Keep all files under `sources/` unchanged.
</reusable-compact>

RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- bin/test.sh
- tests/test_wordcount.py

SUMMARY:
Added the CLI, POSIX test runner, and five tests covering input, whitespace, invalid UTF-8, and argument handling. `sh bin/test.sh` passed; `python3 sources/baseline.py .` passed all 8 cases.

BLOCKERS:
- `pytest` is unavailable in the environment. The runner uses standard-library `unittest` to keep the project dependency-free.
