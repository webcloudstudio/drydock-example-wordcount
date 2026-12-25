# Blueprint Analysis: drydock WordCount UAT Case

## Commander Expectations

- assert the product is a Python 3.11 standard-library command-line word counter named `wordcount.py` at the application root
- assert the product reads standard input and writes the decimal word count followed by one LF
- assert invalid UTF-8 input is rejected with exit code 3 and empty standard output
- assert any command-line argument is rejected with exit code 2 and empty standard output
- assert only the six ASCII separators (space, tab, LF, CR, VT, FF) separate words; NBSP belongs to a word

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
| WORD-COUNT-001 | Count words in UTF-8 standard input | Exit 0; stdout is decimal count plus LF; stderr empty on success; empty and separator-only input yield 0; `café naïve ☕` yields 3; trailing newline does not change count |
| WORD-COUNT-002 | Recognize the six ASCII word separators | Space, tab, LF, CR, VT (0x0b), FF (0x0c) separate words; NBSP and other non-ASCII bytes-as-characters belong to words; FS (0x1c) and NEL (0x85 as character) do not separate |

### Feature: Input Validation

| ID | Story | High-level AC |
|---|---|---|
| WORD-VALID-001 | Reject invalid UTF-8 standard input | Strict UTF-8 decoding; invalid bytes produce exit 3, empty stdout, diagnostic on stderr |
| WORD-VALID-002 | Reject command-line arguments | Any argument produces exit 2, empty stdout, diagnostic on stderr |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | WORD-COUNT-001 | On success the program writes exactly the decimal count followed by one LF to standard output and nothing to standard error |
| AC-002 | WORD-COUNT-001 | Input containing only separators, or no input, yields the count `0` |
| AC-003 | WORD-COUNT-002 | The character U+00A0 (NBSP) inside a run is part of a word and does not split it |
| AC-004 | WORD-VALID-001 | Invalid UTF-8 input writes nothing to standard output and exits 3 |
| AC-005 | WORD-VALID-002 | A command-line argument of any content causes exit 2 with empty standard output |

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
| sources/INSTRUCTIONS.md | instruction-to-test | sources/cases.py | Case B01–B08 map to instruction rules | Counting and validation stories verified by baseline cases |
| sources/cases.py | test-kit-to-implementation | wordcount.py | Cases invoke `wordcount.py` via harness `ENTRY` | Implementation must exist at application root before cases run |
| sources/harness.py | dependency | sources/cases.py | `cases.py` imports nothing from harness; `baseline.py` imports both | Harness and cases must be staged together |
| sources/baseline.py | dependency | sources/cases.py, sources/harness.py | `sys.path.insert` plus imports of `ENTRY`, `baseline`, `main` | All three files must be staged in `sources/` |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/INSTRUCTIONS.md | author intent | compass | prompt-only |
| sources/baseline.py | conformance test suite | context | stage |
| sources/cases.py | conformance test suite | context | stage |
| sources/harness.py | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

Pipeline-style CLI: standard input in, one line of decimal count out. Application entry is `wordcount.py` at the application root, run as `python3 wordcount.py`. No arguments are accepted. Exit codes: 0 success, 2 argument rejection, 3 invalid UTF-8. Standard library only.

### Story Realization Map

- WORD-COUNT-001: `sources/INSTRUCTIONS.md` (count rules, examples); verified by `sources/cases.py` B01, B03, B04, B05
- WORD-COUNT-002: `sources/INSTRUCTIONS.md` (separator set); verified by `sources/cases.py` B02, B08
- WORD-VALID-001: `sources/INSTRUCTIONS.md` (UTF-8 rule); verified by `sources/cases.py` B06
- WORD-VALID-002: `sources/INSTRUCTIONS.md` (argument rule); verified by `sources/cases.py` B07

### Test and Acceptance Strategy

Each feature story runs the baseline case slice it owns via `sources/baseline.py` with the story's case selector and declares `Suite: scoped`. The terminal verification story runs the full suite unfiltered via `sh bin/test.sh` and the `st-001` proof command, and declares `Suite: full`. The complete suite is a proof gate; no story asserts a numeric pass count.

### Sequencing and Dependencies

- `wordcount.py` implementation before any scoped story verification
- WORD-COUNT-001 before WORD-COUNT-002 (separator set extends the base counting rule)
- WORD-VALID-001 and WORD-VALID-002 may proceed in parallel with each other after WORD-COUNT-001
- Terminal verification story depends on all four implementation stories

### Source Conflicts and Gaps

- None. Sources are internally consistent; no cross-source conflict was identified.
- `sources/INSTRUCTIONS.md` does not state an interpreter path or a file encoding for the program's own source; the conventional Python 3.11 invocation `python3 wordcount.py` is assumed from the instruction text.

## Analysis Notes
generated: 2026-12-24
blueprint: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.003545/workspace/targets/WordCount/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 2
  stories: 4
  stack: Python 3.11 standard library
  display_name: not proposed
  short_description: not proposed

None.
