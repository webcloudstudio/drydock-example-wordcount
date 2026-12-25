# Scorecard: WordCount

## Specification

> **NOT YET RUN**
> drydock score spec WordCount

## Acceptance

> **PASSED**
> drydock score ac WordCount · 2026-12-25T00:46:19.320+00:00

PASS 2   FAIL 0   UNVERIFIED 0   PREPASSED 13   (15 AC total)

## Build

> **RECORDED**
> drydock score build WordCount

Blocks: 4   Repaired: 0   Failed: 0
Tokens: 258,004 (cached 243,016, output 14,966)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release WordCount · 2026-12-25T00:46:24.001+00:00

- Verdict: PASSED

WordCount: PASSED — 2 of 2

  st-001  MET       ["python3", "sources/baseline.py", "."] exited 0; governed gate 'full' PASS, return_code 0, build_identity f81ff15a2b74de7e; stdout: 'PASS B01' through 'PASS B08', '8 passed, 0 failed'; stderr empty, timed_out false
  st-002  MET       ["sh", "bin/test.sh"] exited 0; observation st-002: `sh bin/test.sh` return_code 0 (pinned MET); output: 'Ran 27 tests in 0.080s' followed by 'OK'; output lists CountWordsTests (8) and MainInProcessTests (6 shown in the output as ok, with the remaining tests in the same run passing)

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The application shall pass all eight supplied word count, UTF-8 and argument checks. | MET | ["python3", "sources/baseline.py", "."] exited 0; governed gate 'full' PASS, return_code 0, build_identity f81ff15a2b74de7e; stdout: 'PASS B01' through 'PASS B08', '8 passed, 0 failed'; stderr empty, timed_out false |
| st-002 | technical | The application shall provide a POSIX bin/test.sh that exits zero when all automated tests pass. | MET | ["sh", "bin/test.sh"] exited 0; observation st-002: `sh bin/test.sh` return_code 0 (pinned MET); output: 'Ran 27 tests in 0.080s' followed by 'OK'; output lists CountWordsTests (8) and MainInProcessTests (6 shown in the output as ok, with the remaining tests in the same run passing) |

**Ranked improvements:**
1. Both trials are command-backed and deterministic, so no MANUAL verdicts were needed; keep this pattern for future trials.
2. st-002 says 'all automated tests pass' but names no test count; a criterion that states a minimum count or a required test set would make a silently shrunk suite detectable.
3. st-001 'eight supplied checks' ties the criterion to a count of eight; if the supplied check set changes, the criterion text should be updated to name the checks it covers.
