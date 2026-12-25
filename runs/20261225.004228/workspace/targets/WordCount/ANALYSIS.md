# Blueprint Analysis: drydock WordCount UAT Case

## Commander Expectations

- assert the product is a Python 3.11 standard-library command-line word counter named `wordcount.py` at the application root
- assert piped standard input is counted and the decimal count is written to standard output followed by one LF
- assert invalid UTF-8 input and unexpected command-line arguments are rejected with the specified exit codes and empty standard output

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Word Counting

| ID | Story | High-level AC |
|---|---|---|
| WORD-001 | Count whitespace-delimited words from standard input | Counts maximal nonempty runs separated only by ASCII space, tab, LF, CR, VT, FF; NBSP and other characters belong to words; writes decimal count plus LF and exits 0 with empty stderr |
| WORD-002 | Treat empty and separator-only input as zero words | Empty input and separator-only input write `0` and exit 0 |
| WORD-003 | Count UTF-8 multibyte text as words | Valid UTF-8 text such as `café naïve ☕` counts words by character runs and yields 3 |
| WORD-004 | Ignore a final newline in the count | Trailing LF does not change the count |

### Feature: Input Validation

| ID | Story | High-level AC |
|---|---|---|
| VALID-001 | Reject invalid UTF-8 standard input | Input that is not strict UTF-8 writes nothing to stdout, sends diagnostics to stderr, and exits 3 |
| VALID-002 | Reject unexpected command-line arguments | Any argument writes nothing to stdout and exits 2 |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

| Story ID | Provenance | Gate | Note |
|---|---|---|---|
| WORD-001 | plan | `python3 sources/harness.py B03` | sources/cases.py baseline cases B01–B08; WORD-001 covers the counting rule exercised by B03, B04, B08 |
| WORD-002 | plan | `python3 sources/harness.py B01` | sources/cases.py B01 and B02 (empty and separator-only input) |
| WORD-003 | plan | `python3 sources/harness.py B05` | sources/cases.py B05 (UTF-8 multibyte example) |
| WORD-004 | plan | `python3 sources/harness.py B03` | sources/cases.py B03 (final newline does not change the count) |
| VALID-001 | plan | `python3 sources/harness.py B06` | sources/cases.py B06 (invalid UTF-8 rejected with exit 3) |
| VALID-002 | plan | `python3 sources/harness.py B07` | sources/cases.py B07 (unexpected argument rejected with exit 2) |

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | WORD-001 | The program shall read standard input only and shall not open any file named by the user. |
| AC-002 | WORD-001 | On success the program shall leave standard error empty. |
| AC-003 | VALID-001 | On invalid UTF-8 input the program shall write diagnostics only to standard error. |
| AC-004 | VALID-002 | On any command-line argument the program shall write nothing to standard output. |

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | markdown | analyzed | readable UTF-8 |
| `sources/baseline.py` | code | analyzed | readable UTF-8 |
| `sources/cases.py` | code | analyzed | readable UTF-8 |
| `sources/harness.py` | code | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| sources/INSTRUCTIONS.md | instruction-to-test | sources/cases.py | Cases B01–B08 cover every instruction bullet and example | Word counting and validation stories are verified by the cases |
| sources/cases.py | test-kit-to-implementation | wordcount.py | `ENTRY = "wordcount.py"` | Application root must contain `wordcount.py` |
| sources/harness.py | test-kit-to-implementation | sources/cases.py | `main(baseline, ENTRY)` imports cases and runs them against the application | Harness and cases must be staged together |
| sources/baseline.py | dependency | sources/cases.py, sources/harness.py | Imports `ENTRY`, `baseline`, and `main` | All three files must be staged in `sources/` |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/INSTRUCTIONS.md | author intent | compass | prompt-only |
| sources/baseline.py | conformance harness | context | stage |
| sources/cases.py | normative specification and conformance test suite | context | stage |
| sources/harness.py | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

The system is a single-file Python 3.11 standard-library CLI. Input: bytes on standard input. Output: decimal word count and LF on standard output, or no stdout with a non-zero exit code on rejection. Execution flow: validate argument count, decode standard input as strict UTF-8, split on the six ASCII separators, write the count.

### Story Realization Map

- WORD-001: `sources/INSTRUCTIONS.md` (counting rules); verified by `sources/cases.py` B03, B04, B08
- WORD-002: `sources/INSTRUCTIONS.md` (empty and separator-only rule); verified by B01, B02
- WORD-003: `sources/INSTRUCTIONS.md` (example `café naïve ☕` yields 3); verified by B05
- WORD-004: `sources/INSTRUCTIONS.md` (final newline rule); verified by B03
- VALID-001: `sources/INSTRUCTIONS.md` (strict UTF-8, exit 3); verified by B06
- VALID-002: `sources/INSTRUCTIONS.md` (arguments rejected, exit 2); verified by B07

No story requires a capability, integration, migration, or external service.

### Test and Acceptance Strategy

Focused story tests run the relevant case IDs through `sources/harness.py` with `sources/baseline.py` as the entry point. Final verification is the full unfiltered suite via `sources/baseline.py`, declared as `Suite: full` in the terminal verification assertion. The harness run is deterministic; no measurement thresholds are present in the sources.

### Sequencing and Dependencies

- WORD-001 precedes WORD-002, WORD-003, and WORD-004 (shared counting behavior).
- VALID-001 and VALID-002 may follow WORD-001 in parallel with WORD-002–004.
- Terminal full-suite verification depends on every implementation story.

### Source Conflicts and Gaps

None. The sources are internally consistent, the case file matches the instruction examples, and no question remains open for the Commander.

## Analysis Notes
generated: 2026-12-24
blueprint: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/workspace/targets/WordCount/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 2
  stories: 6
  stack: Python 3.11 standard library
  display_name: drydock WordCount UAT Case
  short_description: not proposed

None.
