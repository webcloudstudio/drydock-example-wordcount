# Blueprint Analysis: drydock WordCount UAT Case

## Commander Expectations

- assert the product is a Python 3.11 standard-library command-line word counter named `wordcount.py` at the application root
- assert the product reads standard input and writes the decimal word count followed by one LF
- assert invalid UTF-8 input and unexpected arguments are rejected with the specified exit codes and empty standard output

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
| WORD-COUNT-001 | Count words in UTF-8 standard input | Counts maximal nonempty runs separated only by ASCII space, tab, LF, CR, VT, FF; NBSP belongs to a word; prints count plus LF and exits 0 with empty stderr |
| WORD-COUNT-002 | Report zero for empty or separator-only input | Empty input and separator-only input print `0` and exit 0 |
| WORD-COUNT-003 | Ignore a final newline in the count | Trailing LF does not change the count |

### Feature: Input Validation

| ID | Story | High-level AC |
|---|---|---|
| INPUT-VALIDATION-001 | Reject invalid UTF-8 standard input | Invalid UTF-8 input exits 3 with empty stdout; diagnostics go to stderr only |
| INPUT-VALIDATION-002 | Reject unexpected command-line arguments | Any argument exits 2 with empty stdout; diagnostics go to stderr only |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | WORD-COUNT-001 | Input `café naïve ☕` yields `3` |
| AC-002 | WORD-COUNT-001 | Each of the six separators (space, tab, LF, CR, VT, FF) splits words, and a single NBSP does not split |
| AC-003 | WORD-COUNT-002 | Input `a b c d e\x1cf\x85g` yields `3` because FS (0x1C) and NEL (0x85 as a UTF-8 code point) are not separators |
| AC-004 | INPUT-VALIDATION-001 | Input bytes `ok \xff\xfe` exit 3 with empty stdout |
| AC-005 | INPUT-VALIDATION-002 | Input with argument `extra` exits 2 with empty stdout |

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
| `sources/INSTRUCTIONS.md` | instruction-to-test | `sources/cases.py` | Instructions define separators, exit codes, and examples; `cases.py` cases B01–B08 check them | Cases must be staged and run against `wordcount.py` |
| `sources/cases.py` | test-kit-to-implementation | `wordcount.py` (application root) | `ENTRY = "wordcount.py"` | Implementation must exist at application root under that name |
| `sources/harness.py` | dependency | `sources/cases.py`, `sources/baseline.py` | `baseline.py` imports `cases` and `harness` | Harness and cases must be staged together |
| `sources/baseline.py` | test-kit-to-implementation | `sources/harness.py` | Calls `main(baseline, ENTRY)` | Baseline grader is the runnable entry point |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/INSTRUCTIONS.md | author intent | compass | prompt-only |
| sources/baseline.py | conformance harness | context | stage |
| sources/cases.py | conformance test suite | context | stage |
| sources/harness.py | test helper | context | stage |

## Planning Instructions

### Delivery Shape

Inferred system: a single-file Python 3.11 CLI program. Input: bytes on standard input and command-line arguments. Output: decimal count plus LF on standard output (exit 0), or empty standard output with exit 2 (arguments) or 3 (invalid UTF-8). Execution flow: parse arguments; reject any argument with exit 2; read all of stdin; decode strict UTF-8 (reject with exit 3 on failure); count maximal runs of non-separator characters; print count.

### Story Realization Map

- WORD-COUNT-001: `wordcount.py` at application root; evidence `sources/INSTRUCTIONS.md` bullets 3–4; cases B03, B04, B05, B08.
- WORD-COUNT-002: evidence `sources/INSTRUCTIONS.md` line 9; cases B01, B02.
- WORD-COUNT-003: evidence `sources/INSTRUCTIONS.md` line 10; case B03 (trailing LF).
- INPUT-VALIDATION-001: evidence `sources/INSTRUCTIONS.md` bullet 2; case B06.
- INPUT-VALIDATION-002: evidence `sources/INSTRUCTIONS.md` bullet 1; case B07.

Each story is a feature-level capability; none requires a migration, integration, or external service. Test harness is `sources/baseline.py` run against the application.

### Test and Acceptance Strategy

Focused story tests run the staged harness bounded to each story's cases. The terminal verification runs the unfiltered baseline suite (`sources/baseline.py .`) and succeeds only when every supplied case passes.

### Sequencing and Dependencies

WORD-COUNT-001 precedes WORD-COUNT-002 and WORD-COUNT-003 (shared counting logic). INPUT-VALIDATION-001 and INPUT-VALIDATION-002 may proceed in parallel with counting. The full-suite gate depends on all five stories.

### Source Conflicts and Gaps

- None. The sources define one behavior per concept; no cross-source conflicts found.
- Separator set, NBSP handling, and exit codes are fully specified; no questionnaire needed.

## Analysis Notes
generated: 2026-12-24
blueprint: /home/barlo/projects/drydock/uat/WordCount/runs/20261224.205536/workspace/targets/WordCount/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 2
  stories: 5
  stack: Python 3.11 standard library
  display_name: WordCount
  short_description: A Python 3.11 standard-library command-line tool that counts words read from standard input, rejecting invalid UTF-8 and unexpected arguments.
