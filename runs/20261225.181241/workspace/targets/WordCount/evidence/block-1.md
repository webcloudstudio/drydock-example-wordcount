# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-25
- resulting state: closed/verified
- story points (combined assembled cost): 5574
- execution id: 20261225.181422.070Z-e62a25fd

## Stories built
- Count words from UTF-8 standard input using the specified ASCII separators. (word_count) [story]

## Stacked context
- stack: python_compact.md (SP 972)
- compass: COMPASS.md (SP 470)
- implements: FEATURE-WordCount.md (SP 490)
- context: cases.py (SP 149)
- context: harness.py (SP 1506)
- stack: common.md (SP 1812)

## Build directory changes
- bin/test.sh
- wordcount.py

## Pre-build acceptance observation
- RED: 553d61f4-ce03-5b40-8f09-cbba5f596cae (FEATURE-WordCount.md)
  intent: The root CLI follows the supplied cases for word counting, UTF-8 validation, and argument rejection.
  return code: 1
  stderr:
    ERROR application entry point not found: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/build/.drydock-candidates/a932b78c-2d25-4a20-bd4c-c93322e3c7c5/69f3d9ac-af1d-4a38-93f9-67a44418cdce/application/wordcount.py
    
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', 'sources/baseline.py', '.'], returncode=2, stdout='', stderr='ERROR application entry point not found: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/build/.drydock-candidates/a932b78c-2d25-4a20-bd4c-c93322e3c7c5/69f3d9ac-af1d-4a38-93f9-67a44418cdce/application/wordcount.py\n')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "553d61f4-ce03-5b40-8f09-cbba5f596cae.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 553d61f4-ce03-5b40-8f09-cbba5f596cae (FEATURE-WordCount.md)
  intent: The root CLI follows the supplied cases for word counting, UTF-8 validation, and argument rejection.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
  stdout:
    PASS B01
    PASS B02
    PASS B03
    PASS B04
    PASS B05
    PASS B06
    PASS B07
    PASS B08
    8 passed, 0 failed

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- bin/test.sh

SUMMARY:
Implemented the strict UTF-8 stdin word counter with the specified ASCII separators, argument rejection, and error codes. `sh bin/test.sh` and `python3 sources/baseline.py .` both passed all 8 cases.

BLOCKERS:
- None
