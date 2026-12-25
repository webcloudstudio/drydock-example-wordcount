# Blueprint Analysis: WordCount

## Commander Expectations

- assert the program counts words from piped UTF-8 text using the six specified ASCII separators
- assert invalid UTF-8 and unexpected arguments are rejected with the specified exit codes and empty standard output

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Count Standard Input

| ID | Story | High-level AC |
|---|---|---|
| COUNT-001 | Count words in UTF-8 standard input | Writes the decimal count followed by LF and exits 0; empty input, separator-only input, Unicode words, and the supplied separator edge cases produce the specified counts. |

### Feature: Validate Invocation and Input

| ID | Story | High-level AC |
|---|---|---|
| VALIDATE-001 | Reject unexpected command-line arguments | Any argument causes exit 2 and empty standard output. |
| VALIDATE-002 | Reject invalid UTF-8 input | Invalid UTF-8 causes exit 3 and empty standard output. |

### Feature: Verify Delivery

| ID | Story | High-level AC |
|---|---|---|
| VERIFY-001 | Pass the complete supplied conformance suite | Every supplied case passes when the full suite is run. |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

None.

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
| `sources/INSTRUCTIONS.md` | instruction-to-test | `sources/baseline.py`, `sources/cases.py`, `sources/harness.py` | The instructions define input, counting, output, and rejection behavior; the baseline entry point runs the cases through the harness. | Implement the CLI behavior, then verify it against the complete supplied suite. |
| `sources/baseline.py` | test-kit-to-implementation | `wordcount.py` | `ENTRY` is `wordcount.py`; the baseline invokes the harness with that entry. | The application entry point must be at the application root. |
| `sources/cases.py` | test-kit-to-implementation | `wordcount.py` | Cases cover empty and separator-only input, multiple lines, Unicode, invalid bytes, extra arguments, and non-ASCII separators. | The counting and rejection behaviors are independently observable through the CLI. |
| `sources/baseline.py` | dependency | `sources/cases.py`, `sources/harness.py` | The baseline imports `ENTRY`, `baseline`, and `main` from those modules. | Stage both imported modules with the runnable baseline harness. |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | author intent | compass | prompt-only |
| `sources/baseline.py` | conformance harness | context | stage |
| `sources/cases.py` | normative specification and conformance test suite | context | stage |
| `sources/harness.py` | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

A standard-library Python CLI reads bytes from standard input as strict UTF-8, counts maximal nonempty runs separated only by ASCII space, tab, LF, CR, vertical tab, or form feed, and writes a decimal count plus LF. Its outputs are the count on standard output and the specified exit status; diagnostics, if any, go to standard error. The execution flow is argument validation, strict input decoding, counting, then output.

### Story Realization Map

| Story ID | Durable Blueprint scope | Evidence | Related files | Requires |
|---|---|---|---|---|
| COUNT-001 | Word counting and successful output | `sources/INSTRUCTIONS.md`, `sources/cases.py` | `wordcount.py` | capability |
| VALIDATE-001 | Argument rejection | `sources/INSTRUCTIONS.md`, `sources/cases.py` | `wordcount.py` | capability |
| VALIDATE-002 | Strict UTF-8 rejection | `sources/INSTRUCTIONS.md`, `sources/cases.py` | `wordcount.py` | capability |
| VERIFY-001 | Full conformance verification | `sources/baseline.py`, `sources/cases.py`, `sources/harness.py` | staged harness files, `wordcount.py` | acceptance contract |

### Test and Acceptance Strategy

Implementation stories use focused checks for their own observable behavior. The terminal verification story runs `python3 sources/baseline.py .` against the complete supplied suite and passes only when every supplied case passes. Its assertion declares `Suite: full`. Sea Trial `st-001` verifies the same full suite.

### Sequencing and Dependencies

Implement the CLI behavior before full-suite verification. Stage `sources/baseline.py`, `sources/cases.py`, and `sources/harness.py` together because the baseline imports the other two. No external service, persistence, migration, or fixture dependency is described.

### Source Conflicts and Gaps

None.

## Analysis Notes
generated: 2026-12-24
blueprint: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.013912/workspace/targets/WordCount/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 3
  stories: 4
  stack: Python 3.11 standard library
  display_name: not proposed
  short_description: not proposed

None.
