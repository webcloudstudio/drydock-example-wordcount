<!-- drydock: generated README -->
# drydock WordCount UAT Case

Drydock uat - WordCount builds a Python command-line word counter from a native Drydock brief. Eight cases check exact output and exit codes for UTF-8 input, the six ASCII separators, invalid bytes and unexpected arguments. Standard library only. Run with drydock uat WordCount.

## Intent

Build the standard-input word counter defined in `sources/INSTRUCTIONS.md`.
Run `python3 sources/baseline.py .` from the application root to check exit codes and exact output.

## What It Does

Provide `sh bin/test.sh` to run the project's automated tests and return zero when they pass.

Provide a root `wordcount.py` command that counts maximal nonempty runs of text separated only by ASCII space, tab, LF, CR, vertical tab, or form feed.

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
