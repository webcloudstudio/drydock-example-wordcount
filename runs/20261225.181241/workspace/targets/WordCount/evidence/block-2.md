# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-25
- resulting state: closed/verified
- story points (combined assembled cost): 2863
- execution id: -

## Stories built
- Provide the POSIX automated test command for the project. (automated_tests) [story]

## Stacked context
- stack: python_compact.md (SP 972)
- compass: COMPASS.md (SP 470)
- implements: FEATURE-AutomatedTests.md (SP 295)
- stack: common_compact.md (SP 1079)

## Pre-build acceptance observation
- GREEN (prepassed): 271501c1-362d-5670-9209-7f1cab74bc3a (FEATURE-AutomatedTests.md)
  intent: The POSIX test command runs the project's automated tests successfully.
  return code: 0
  stdout:
    PASS B01
    PASS B02
    PASS B03
    PASS B04
    PASS B05
    PASS B06
    PASS B07
    PASS B08
    8 passed, 0 failed

## Post-build programmatic acceptance
- PASS: 271501c1-362d-5670-9209-7f1cab74bc3a (FEATURE-AutomatedTests.md)
  intent: The POSIX test command runs the project's automated tests successfully.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not requested
  return code: 0
  stdout:
    PASS B01
    PASS B02
    PASS B03
    PASS B04
    PASS B05
    PASS B06
    PASS B07
    PASS B08
    8 passed, 0 failed

## Build summary
(no summary returned)
