# MANIFEST: WordCount
updated:     2026-12-25T00:44:26+00:00
state:       approved
blocks:      4

applied_specs: |
  ARCHITECTURE.md sha256=ab1675736f05671538b3f881697f0e34bb29d96b49a7a235cfa93a6b0f3163aa commit=4223c8a5aa701000fddde698726ad345e5126000 applied_by=block-3 applied_at=2026-12-25T00:46:10+00:00 build_sha256=5d553172d72dd95088c10140a7d7c97b886e20911593f0013b9a51cb45025ad4
  FEATURE-InputValidation.md sha256=7e30a0704b292c176383394b40de3ba78d26b81187045688516d2967d03b8623 commit=4223c8a5aa701000fddde698726ad345e5126000 applied_by=block-3 applied_at=2026-12-25T00:46:10+00:00 build_sha256=99c0083eeb68e63710d026ab2b6113db1e77272b1f9c1b3c9d2dff301cdca561
  FEATURE-WordCount.md sha256=7ce6f7de55a69997c207f6407e75508e39b597e6dfa5b30d07069dd16101fecc commit=4223c8a5aa701000fddde698726ad345e5126000 applied_by=block-2 applied_at=2026-12-25T00:45:56+00:00 build_sha256=617e02120bd52a5e7af99c5b275a6dba274199d0ad12c2d7fe42ab8c8124ac1a
  VERIFICATION.md sha256=f7a7557e37ba6ae6ac543cdb7556390680be850cd2737ebe5a4d8351fb936e23 commit=4223c8a5aa701000fddde698726ad345e5126000 applied_by=block-4 applied_at=2026-12-25T00:46:13+00:00 build_sha256=f6d647dea7c6e9b673a4ab4f6d0a31d59626d4076f98b8bb0a3b063d52be45df
## story 1: Establish the Python 3.11 standard-library project root and environment contract.
id:           foundation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
summary:      Establish the Python 3.11 standard-library project root and environment contract.
type:         foundational
kind:         capability
phase:        1
block:        1
implements:   ARCHITECTURE.md
instructions: |
  Create the project root with wordcount.py as the application entry point location. Provide the
  POSIX bin/test.sh test runner entry. Use Python 3.11 standard library only.
stack:        common.md, python.md
stack_mode:   builder
size:         6901
acceptance:   yes
state: closed/implemented

## story 2: Count whitespace-delimited words from standard input.
id: word-count
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
summary: Count whitespace-delimited words from standard input.
type: service
kind: capability
phase: 1
block: 2
implements: FEATURE-WordCount.md
covers: WORD-001, WORD-002, WORD-003, WORD-004
context: ARCHITECTURE_compact.md
stack_mode: builder
size: 6180
provides: wordcount.py
instructions: |
  Read standard input as strict UTF-8. Split on the six ASCII separators (space, tab, LF, CR, VT, FF).
  Write the decimal count plus one LF to standard output and exit 0 with empty standard error.
  Empty and separator-only input yield 0. A final newline does not change the count.
acceptance: yes
depends: foundation
state: closed/implemented

## story 3: Reject invalid UTF-8 input and unexpected command-line arguments.
id: input-validation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
summary: Reject invalid UTF-8 input and unexpected command-line arguments.
type: service
kind: capability
phase: 1
block: 3
implements: FEATURE-InputValidation.md
covers: VALID-001, VALID-002
context: ARCHITECTURE_compact.md
stack_mode: builder
size: 4974
provides: wordcount.py
instructions: |
  Reject any command-line argument with exit 2 and empty stdout. Reject invalid strict UTF-8 standard
  input with exit 3 and empty stdout, writing diagnostics only to stderr.
acceptance: yes
depends: word-count
state: closed/implemented

## story 4: Run the full baseline suite as the terminal release gate.
id:           terminal-verification
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
summary:      Run the full baseline suite as the terminal release gate.
type:         feature
kind:         test harness
phase:        1
block:        4
implements:   VERIFICATION.md
instructions: |
  Assemble the complete baseline run as the terminal gate. Execute the full suite unfiltered.
stack_mode:   builder
size:         3090
depends:      word-count, input-validation
acceptance:   yes
state: closed/implemented
