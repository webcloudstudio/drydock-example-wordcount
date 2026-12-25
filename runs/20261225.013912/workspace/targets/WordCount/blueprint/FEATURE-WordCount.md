---
drydock_blueprint_id: 83049128-8f3e-4570-8fa7-0d99dfc9a767
drydock_core_id: 83049128-8f3e-4570-8fa7-0d99dfc9a767
---
# Feature: Word Count

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Counts words from standard input using the specified ASCII separators. |
| Depends On | ARCHITECTURE.md |

## Purpose

Count maximal nonempty runs of characters separated by ASCII space, tab, LF, CR, vertical tab, or form feed. Only those six characters separate words; a nonbreaking space is part of a word.

## Trigger

The user pipes text to `python3 wordcount.py`.

## Sequence

1. Read standard input as strict UTF-8.
2. Count maximal nonempty runs using only the six specified ASCII separators.
3. On success, write the decimal count followed by one LF, exit 0, and leave standard error empty.

## Programmatic Acceptance

=== AC wordcount-delivery ===
Intent: The application counts words using only the six specified ASCII separators.
Intent: The supplied conformance cases for standard-input word counting pass, including empty input, separators, multiple lines, Unicode words, and non-ASCII separators.
Suite: scoped
Probe: --list
Probe Count: lines

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/baseline.py", "--list"],
    capture_output=True,
    text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC wordcount-delivery ===

## User Acceptance

- None.

## Guardrails

- Decode input as strict UTF-8.
- Split words only on ASCII space, tab, LF, CR, vertical tab, and form feed.
- A nonbreaking space belongs to a word.
- Successful execution writes the decimal count followed by LF and leaves standard error empty.
