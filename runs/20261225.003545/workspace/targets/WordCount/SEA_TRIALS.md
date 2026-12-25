# Sea Trials: WordCount

## Policy

| Consequence | On FAIL | On INCONCLUSIVE |
|---|---|---|
| blocks  | fail   | attest |
| scores  | score  | score  |
| attests | report | report |

## st-001: Word count and error handling
Type: technical
Required: yes
Criterion: The application shall pass all eight supplied word count, UTF-8 and argument checks.
Testability: deterministic
Consequence: blocks
Verification: proof
Command: ["python3", "sources/baseline.py", "."]
Pattern: ubiquitous

## st-002: Automated tests
Type: technical
Required: yes
Criterion: The application shall provide a POSIX bin/test.sh that exits zero when all automated tests pass.
Testability: deterministic
Consequence: blocks
Verification: proof
Command: ["sh", "bin/test.sh"]
Pattern: ubiquitous
