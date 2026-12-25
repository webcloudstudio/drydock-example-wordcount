<!-- drydock: generated README -->
# drydock WordCount UAT Case

Drydock uat - WordCount builds a Python command-line word counter from a native Drydock brief. Eight cases check exact output and exit codes for UTF-8 input, the six ASCII separators, invalid bytes and unexpected arguments. Standard library only. Run with drydock uat WordCount.

## Intent

Build the standard-input word counter defined in `sources/INSTRUCTIONS.md`.
Run `python3 sources/baseline.py .` from the application root to check exit codes and exact output.

## What It Does

Reject any supplied command-line argument with exit code 2 and empty standard output.

Decode standard input as strict UTF-8 and reject invalid bytes with exit code 3 and empty standard output.

Count maximal nonempty runs of characters separated by ASCII space, tab, LF, CR, vertical tab, or form feed. Only those six characters separate words; a nonbreaking space is part of a word.

## Stack

Python

## Setup and Running

**Before first run:**

- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
pip install -e .
```

## Verification

```bash
bash bin/test.sh
```

## Next Steps

- Complete the first-run checks above.
- Run `bash bin/test.sh` before making release or deployment changes.
