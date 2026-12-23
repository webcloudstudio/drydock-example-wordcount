# COMPASS: WordCount

## Compass

Build the standard-input word counter defined in `sources/INSTRUCTIONS.md`.
Run `python3 sources/baseline.py .` from the application root to check exit codes and exact output.

## Constraints

- Use Python 3.11 and the standard library only. Put the executable script at `wordcount.py`.
- Provide automated tests through `sh bin/test.sh`.

## Guardrails

- Keep all files under `sources/` unchanged.
- Compute the count from standard input. Application code must never consult the grader or its cases.

## Verification Protocol

| Story kind | Command | Asserts |
|---|---|---|
| Every behavioral story | `sh bin/test.sh` | exit `0` |
| Terminal story (once, last) | `python3 sources/baseline.py .` | exit `0` |
