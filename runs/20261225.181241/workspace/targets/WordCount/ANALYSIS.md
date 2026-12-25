# Blueprint Analysis: WordCount

## Commander Expectations

- assert the program counts words from piped UTF-8 text using the six specified ASCII separators
- assert invalid UTF-8 and unexpected command-line arguments are rejected with the specified exit codes and empty standard output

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
| WC-001 | Count words from standard input | Counts maximal nonempty runs separated only by ASCII space, tab, LF, CR, vertical tab, or form feed; writes the decimal count followed by LF. |

### Feature: Input Validation and CLI Behavior

| ID | Story | High-level AC |
|---|---|---|
| IV-001 | Reject command-line arguments | Any argument is rejected with exit code 2 and empty standard output. |
| IV-002 | Reject invalid UTF-8 input | Invalid UTF-8 is rejected with exit code 3 and empty standard output. |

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
| `sources/INSTRUCTIONS.md` | instruction-to-test | `sources/cases.py` | The instructions specify input counting, separator, UTF-8, and argument behavior exercised by cases B01–B08. | Build the CLI behavior to satisfy the supplied black-box cases. |
| `sources/cases.py` | test-kit-to-implementation | `wordcount.py` | `ENTRY = "wordcount.py"` and each case invokes that entry with byte input and expected outputs. | Implement the root CLI entry point. |
| `sources/baseline.py` | test-kit-to-implementation | `wordcount.py` | The baseline runner imports the suite and runs it against the application directory. | Use the baseline harness for full conformance verification. |
| `sources/baseline.py` | dependency | `sources/cases.py`, `sources/harness.py` | Imports `ENTRY`, `baseline`, and `main`; the suite registers cases on the harness oracle. | Stage both runtime dependencies with the baseline runner. |
| `sources/harness.py` | test-kit-to-implementation | `wordcount.py` | Oracle launches the application entry point and compares exit code, stdout, and successful stderr. | Harness and suite are conformance context and executable acceptance assets. |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | author intent | compass | prompt-only |
| `sources/baseline.py` | conformance harness | context | stage |
| `sources/cases.py` | normative specification and conformance test suite | context | stage |
| `sources/harness.py` | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

A standard-library Python CLI reads bytes from standard input as strict UTF-8, counts maximal nonempty runs using exactly the six specified ASCII separators, and writes one decimal count plus LF. Its execution flow rejects any command-line argument before processing input, rejects invalid UTF-8 without standard output, and otherwise exits successfully with no standard error.

### Story Realization Map

| Story ID | Durable Blueprint scope | Evidence | Related files | Capability / integration / migration / test harness / acceptance contract |
|---|---|---|---|---|
| WC-001 | Root CLI word-count behavior for valid UTF-8 input | `sources/INSTRUCTIONS.md`; `sources/cases.py` B01–B05, B08 | `sources/cases.py`, `sources/harness.py` | capability; conformance harness |
| IV-001 | Root CLI argument rejection | `sources/INSTRUCTIONS.md`; `sources/cases.py` B07 | `sources/cases.py`, `sources/harness.py` | capability; conformance harness |
| IV-002 | Root CLI strict UTF-8 rejection | `sources/INSTRUCTIONS.md`; `sources/cases.py` B06 | `sources/cases.py`, `sources/harness.py` | capability; conformance harness |

### Test and Acceptance Strategy

Focused story checks should cover each story's supplied cases. Add exactly one terminal verification story for all supplied cases: it depends on every implementation story and declares `Suite: full` in its assertion heading block, using `python3 sources/baseline.py .` as the full run. The harness uses subprocesses in isolated working directories and checks the specified exit code and stdout; successful runs must also have empty stderr.

### Sequencing and Dependencies

Implement the root entry point and its input behavior before the terminal full-suite verification. Stage `sources/baseline.py`, `sources/cases.py`, and `sources/harness.py` together because the runner imports both modules. No external services or persistence are described.

### Source Conflicts and Gaps

The project is a CLI, but no command help behavior is defined or needed for the no-option program. The sources specify no deployment target or external integrations.

## Analysis Notes
generated: 2026-12-25
blueprint: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 2
  stories: 3
  stack: Python 3.11 standard library
  display_name: not proposed
  short_description: not proposed

None.
