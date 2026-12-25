---
drydock_blueprint_id: 64180e10-7c46-48cc-b54b-bb3eb685130d
drydock_core_id: 64180e10-7c46-48cc-b54b-bb3eb685130d
---
# ARCHITECTURE: WordCount

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Single-file Python 3.11 standard-library command-line word counter with a POSIX test runner. |

## Overview

The application is one executable module, `wordcount.py`, at the application root. It reads bytes from standard input, decodes them as strict UTF-8, counts maximal runs of characters separated by the six ASCII separators, and writes the decimal count plus one LF to standard output.

## Modules

| Module | Path | Responsibility |
|--------|------|----------------|
| Word counter | `wordcount.py` | Rejects command-line arguments, reads standard input, decodes strict UTF-8, counts words, writes output. |
| Test runner | `bin/test.sh` | POSIX sh entry point that runs the unittest suite with `python3`. |
| Test suite | `tests/` | unittest modules written by the builder alongside the code. |

## Interfaces

- Invocation: `python3 wordcount.py` with no arguments; input on standard input.
- Success: standard output is the decimal count and one LF; standard error is empty; exit code 0.
- Argument rejection: any argument gives exit code 2, empty standard output.
- Invalid UTF-8 rejection: exit code 3, empty standard output, diagnostics on standard error only.

## Boundaries

- The program reads `sys.stdin.buffer` only. It opens no file named by the user and makes no network calls.
- The separator set is exactly space, tab, LF, CR, VT, and FF. Implementations must not use argument-less `str.split()`, because it also splits on other Unicode whitespace such as NBSP. A regular expression over the six characters or an equivalent explicit scan is required.
- No application code imports or reads `sources/`, the grader, or its cases.

## Module Ownership

| Boundary | Owner | Status |
|----------|-------|--------|
| Persistence | None | No persistent state. |
| Configuration | None | No configuration. |
| File store | None | No file store. |
| External service | None | No external service. |

## Technical Decisions

- Python 3.11 standard library only. No third-party imports, so no `pyproject.toml`, `uv.lock`, or startup dependency check is required.
- The tests use `unittest`, as COMPASS and TECHNOLOGY_STACK both permit.
- The interpreter is `python3`; no `.venv` is selected.

## Programmatic Acceptance

=== AC arch-entry-point ===
Intent: The entry point `wordcount.py` exists at the application root and imports only standard-library modules.

import ast
import sys
from pathlib import Path

assert Path("wordcount.py").is_file()
tree = ast.parse(Path("wordcount.py").read_text(encoding="utf-8"))
modules = []
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        modules.extend(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
        modules.append(node.module.split(".")[0])
allowed = set(sys.stdlib_module_names)
print(sorted(set(modules)))
assert all(name in allowed for name in modules)
=== END AC arch-entry-point ===

=== AC arch-test-runner ===
Intent: The POSIX test runner `bin/test.sh` exists and is a valid POSIX sh script.

import subprocess
from pathlib import Path

assert Path("bin/test.sh").is_file()
result = subprocess.run(["sh", "-n", "bin/test.sh"], capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == 0
=== END AC arch-test-runner ===

## User Acceptance

- None.

## Guardrails

- Keep all files under `sources/` unchanged.
- Application code must never consult the grader or its cases.
- Use Python 3.11 and the standard library only.
- Write only inside the authorized build directory and Target directory named in COMPASS.md.
