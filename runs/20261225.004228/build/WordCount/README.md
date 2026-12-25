<!-- drydock: generated README -->
# drydock WordCount UAT Case

Drydock uat - WordCount builds a Python command-line word counter from a native Drydock brief. Eight cases check exact output and exit codes for UTF-8 input, the six ASCII separators, invalid bytes and unexpected arguments. Standard library only. Run with drydock uat WordCount.

## Intent

Build the standard-input word counter defined in `sources/INSTRUCTIONS.md`.
Run `python3 sources/baseline.py .` from the application root to check exit codes and exact output.

## What It Does

Guard the counter against undecodable input and unexpected arguments. Rejections write nothing to standard output and report the declared exit code.

Read standard input as strict UTF-8, split it on the six ASCII separators (space, tab, LF, CR, VT, FF), and write the number of nonempty runs followed by one LF. Empty and separator-only input yield 0. A final newline does not change the count. Nonbreaking space and all other characters belong to words.

## Stack

Python

## Setup and Running

**Before first run:**

- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
uv sync
```

## Verification

```bash
bash bin/test.sh
```

## Next Steps

- Complete the first-run checks above.
- Run `bash bin/test.sh` before making release or deployment changes.
