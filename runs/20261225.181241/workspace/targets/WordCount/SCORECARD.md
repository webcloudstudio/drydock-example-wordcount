# Scorecard: WordCount

## Specification

> **NOT YET RUN**
> drydock score spec WordCount

## Acceptance

> **PASSED**
> drydock score ac WordCount · 2026-12-25T18:14:47.111+00:00

PASS 1   FAIL 0   UNVERIFIED 0   PREPASSED 1   (2 AC total)

## Build

> **RECORDED**
> drydock score build WordCount

Blocks: 2   Repaired: 0   Failed: 0
Tokens: 131,136 (cached 107,290, output 926)   Cache hit rate: 82.4%

## Release

> **RELEASED**
> drydock score release WordCount · 2026-12-25T18:14:55.371+00:00

- Verdict: PASSED

WordCount: PASSED — 2 of 2

  st-001  MET       ["python3", "sources/baseline.py", "."] exited 0; python3 sources/baseline.py . exited 0; Output: PASS B01 through PASS B08; 8 passed, 0 failed
  st-002  MET       ["sh", "bin/test.sh"] exited 0; sh bin/test.sh exited 0; Output: PASS B01 through PASS B08; 8 passed, 0 failed

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The application shall pass all eight supplied word count, UTF-8 and argument checks. | MET | ["python3", "sources/baseline.py", "."] exited 0; python3 sources/baseline.py . exited 0; Output: PASS B01 through PASS B08; 8 passed, 0 failed |
| st-002 | technical | The application shall provide a POSIX bin/test.sh that exits zero when all automated tests pass. | MET | ["sh", "bin/test.sh"] exited 0; sh bin/test.sh exited 0; Output: PASS B01 through PASS B08; 8 passed, 0 failed |
