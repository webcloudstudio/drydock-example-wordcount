# MANIFEST: WordCount
updated:     2026-12-25T18:14:03+00:00
state:       approved
blocks:      2

applied_specs: |
  FEATURE-AutomatedTests.md sha256=a0be38648458fe92e94b8cabf117423c2cac1fbc370ef60097670e3147ac6347 commit=4d4495da9788817b2312d169db36b6a14987b079 applied_by=block-2 applied_at=2026-12-25T18:14:45+00:00 build_sha256=8adf1788f5e0289d488074f2a42c18bf4de242163e38f5fd55f10988c4f724ca
  FEATURE-WordCount.md sha256=83cf43e19d6d38220b9ea481a6653d741437ba0666c0b9ebb316483968bc6676 commit=4d4495da9788817b2312d169db36b6a14987b079 applied_by=block-1 applied_at=2026-12-25T18:14:44+00:00 build_sha256=763226c425b5bb2bea50279ef5689afc27a64c30bdaa2f9613d1f88aa3e39226
  cases.py sha256=15dbf277068837b39ca9f545e9ebcdcd86f30404b1c62748b86a79016b4a3899 commit=260e4fb0fa98d0f447b5f19372970e80a5148fe2 applied_by=block-1 applied_at=2026-12-25T18:14:44+00:00 build_sha256=15dbf277068837b39ca9f545e9ebcdcd86f30404b1c62748b86a79016b4a3899
  harness.py sha256=a2065d59ae0c67a1419f287f25c5e717c879a26671e4b0794872c3771d975c74 commit=260e4fb0fa98d0f447b5f19372970e80a5148fe2 applied_by=block-1 applied_at=2026-12-25T18:14:44+00:00 build_sha256=a2065d59ae0c67a1419f287f25c5e717c879a26671e4b0794872c3771d975c74
## story 1: Count words from UTF-8 standard input using the specified ASCII separators.
id: word_count
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
summary: Count words from UTF-8 standard input using the specified ASCII separators.
type: service
kind: capability
phase: 1
block: 1
implements: FEATURE-WordCount.md
covers: IV-001, IV-002, WC-001
accepts: st-001
context: cases.py, harness.py
stack: python.md, common.md
stack_mode: builder
size: 5704
provides: python3 wordcount.py
instructions: |
  Implement the root `wordcount.py` CLI. Read standard input as bytes and decode it as strict UTF-8.
  Count maximal nonempty runs separated only by ASCII space, tab, LF, CR, vertical tab, and form feed;
  all other characters, including nonbreaking space, belong to words. Write the decimal count followed
  by one LF. Return exit 0 with empty stderr on success.
  
  Reject any command-line argument before reading or processing standard input, with exit code 2 and
  empty stdout. Reject invalid UTF-8 with exit code 3 and empty stdout. Send diagnostics to stderr.
  
  Preserve the supplied B01–B08 cases as the authoritative CLI conformance corpus. This is the
  completed behavior story and terminal suite gate.
acceptance: yes
state: closed/implemented

## story 2: Provide the POSIX automated test command for the project.
id:           automated_tests
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
summary:      Provide the POSIX automated test command for the project.
type:         service
kind:         test harness
phase:        1
block:        2
implements:   FEATURE-AutomatedTests.md
accepts:      st-002
instructions: |
  Provide a POSIX `bin/test.sh` that runs the project automated tests and exits zero when they pass.
  Keep the test command within the Python 3.11 standard-library-only project constraints.
stack:        python.md, common.md
stack_mode:   consumer
size:         2832
provides:     sh bin/test.sh
acceptance:   yes
state: closed/implemented
