# MANIFEST: WordCount
updated:     2026-12-25T01:40:56+00:00
state:       approved
blocks:      3

applied_specs: |
  ARCHITECTURE.md sha256=f859f2ec5dc59fc871aeb1849802569d2a031d108f6f54d45dc255795bfb5253 commit=2752636a1009900a951596bd023847d1daae7d6d applied_by=block-1 applied_at=2026-12-25T01:42:13+00:00 build_sha256=a4c35ebff2c3db57c88b5c3150e9072abe78edf8db80674808fe640cd305182a
  ARCHITECTURE_compact.md sha256=a7652d03f36f5f889bca773256d7fda28cdfb52b73b500d2bae69ed2d49d490a commit=ef8cb828d7b87ad95ffdbdd7ccac2423288c28f4 applied_by=block-2 applied_at=2026-12-25T01:42:51+00:00 build_sha256=a7652d03f36f5f889bca773256d7fda28cdfb52b73b500d2bae69ed2d49d490a
  FEATURE-InvocationValidation.md sha256=7b62907caed628c8e53ade57004f1ddd0c6e2d3f2977bbe893e31531407c507c commit=2752636a1009900a951596bd023847d1daae7d6d applied_by=block-2 applied_at=2026-12-25T01:42:51+00:00 build_sha256=fee0442026bb770cc362b20e7611b134520daebcfffa8bf84eeb0c97eb05072a
  FEATURE-UTF8Validation.md sha256=185f87ddb2fd4001ae181e49bd03eed7e89cc0322b8b8091211e4da013c2b979 commit=2752636a1009900a951596bd023847d1daae7d6d applied_by=block-2 applied_at=2026-12-25T01:42:51+00:00 build_sha256=3c572de094d50c2261a133eb56f2badb9b4ab3d1f4c9a8427e3afaef476c7899
  VERIFICATION.md sha256=dd14c6a469dca079d0eb8257b977360508db7e1447a6580bb8c80b14a81af8fd commit=2752636a1009900a951596bd023847d1daae7d6d applied_by=block-3 applied_at=2026-12-25T01:42:55+00:00 build_sha256=fb1a2d369db92ed68feb3d48e75cef74b38ae629671a4ad0ea2b88e25f526582
  baseline.py sha256=ad30d96ce66e186f08d3d5673c93dbafd386578213006e33b02f90663769ece2 commit=e6927ce234575c6b867b4824db4aed3413e7c65c applied_by=block-3 applied_at=2026-12-25T01:42:55+00:00 build_sha256=ad30d96ce66e186f08d3d5673c93dbafd386578213006e33b02f90663769ece2
  cases.py sha256=15dbf277068837b39ca9f545e9ebcdcd86f30404b1c62748b86a79016b4a3899 commit=e6927ce234575c6b867b4824db4aed3413e7c65c applied_by=block-3 applied_at=2026-12-25T01:42:55+00:00 build_sha256=15dbf277068837b39ca9f545e9ebcdcd86f30404b1c62748b86a79016b4a3899
  harness.py sha256=a2065d59ae0c67a1419f287f25c5e717c879a26671e4b0794872c3771d975c74 commit=e6927ce234575c6b867b4824db4aed3413e7c65c applied_by=block-3 applied_at=2026-12-25T01:42:55+00:00 build_sha256=a2065d59ae0c67a1419f287f25c5e717c879a26671e4b0794872c3771d975c74

## story 1: Establish the Python CLI project and test runner.
id:           cli-foundation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
summary:      Establish the Python CLI project and test runner.
type:         foundational
kind:         test harness
phase:        1
block:        1
implements:   ARCHITECTURE.md
instructions: |
  Establish the Python 3.11 standard-library project layout and POSIX test entry point.
  Define `wordcount.py` as the application entry point and provide `bin/test.sh` to run
  the automated project tests. Keep all source-kit files under `sources/` unchanged.
stack:        python.md, common.md
stack_mode:   builder
size:         3839
provides:     wordcount.py executable, bin/test.sh
acceptance:   yes
state: closed/implemented

## story 2: Count words from standard input.
id: count-stdin
finding: Refit governing set incomplete: every required criterion and governed gate must pass: excluded check: PREBUILD_PASSES empty-tree
evidence: evidence/block-2.md
summary: Count words from standard input.
type: service
kind: capability
phase: 1
block: 2
implements: FEATURE-WordCount.md
covers: COUNT-001
accepts: st-001
context: cases.py, ARCHITECTURE_compact.md
stack: python.md, common.md
stack_mode: consumer
size: 3696
provides: wordcount.py word counting
consumes: wordcount.py executable
instructions: |
  Implement the single-command word counter. Read stdin as strict UTF-8 and count
  maximal nonempty runs separated only by ASCII space, tab, LF, CR, vertical tab, and
  form feed. A nonbreaking space remains part of a word. On success write the decimal
  count followed by LF, exit 0, and leave stderr empty.
acceptance: yes
depends: cli-foundation
state: closed/failed

## story 3: Reject command-line arguments.
id: reject-arguments
finding: ADVISORY: implemented, not verified — every criterion this story declared settled UNVERIFIED, so nothing was measured against the built code. Repair the criteria in the Blueprint and rebuild to obtain a verdict.
evidence: evidence/block-2.md
summary: Reject command-line arguments.
type: service
kind: capability
phase: 1
block: 2
implements: FEATURE-InvocationValidation.md
covers: VALIDATE-001
context: cases.py, ARCHITECTURE_compact.md
stack: python.md, common.md
stack_mode: consumer
size: 3534
provides: wordcount.py argument validation
consumes: wordcount.py executable
instructions: Reject any supplied command-line argument with exit code 2 and empty standard output.
acceptance: yes
depends: cli-foundation
state: closed/implemented

## story 4: Reject input that is not valid UTF-8.
id: reject-invalid-utf8
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
summary: Reject input that is not valid UTF-8.
type: service
kind: capability
phase: 1
block: 2
implements: FEATURE-UTF8Validation.md
covers: VALIDATE-002
context: cases.py, ARCHITECTURE_compact.md
stack: python.md, common.md
stack_mode: consumer
size: 3550
provides: wordcount.py UTF-8 validation
consumes: wordcount.py executable
instructions: |
  Decode standard input as strict UTF-8. Reject invalid bytes with exit code 3 and empty
  standard output.
acceptance: yes
depends: cli-foundation
state: closed/implemented

## story 5: Verify all supplied conformance cases.
id: verify-suite
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
summary: Verify all supplied conformance cases.
type: service
kind: test harness
phase: 1
block: 3
implements: VERIFICATION.md
covers: VERIFY-001
accepts: st-001, st-002
context: baseline.py, cases.py, harness.py
stack: python.md, common.md
stack_mode: consumer
size: 4733
provides: full WordCount conformance verification
instructions: |
  Run and pass the complete supplied eight-case suite using
  `python3 sources/baseline.py .`. Preserve the staged baseline, cases, and harness files.
acceptance: yes
depends: count-stdin, reject-arguments, reject-invalid-utf8
state: closed/implemented
