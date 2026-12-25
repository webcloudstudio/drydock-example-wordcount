# COMPASS: WordCount

## Compass

Build the standard-input word counter defined in `sources/INSTRUCTIONS.md`.
Run `python3 sources/baseline.py .` from the application root to check exit codes and exact output.

## Constraints

- Use Python 3.11 and the standard library only. Put the executable script at `wordcount.py`.
- Provide automated tests through `sh bin/test.sh`.

## Guardrails

- Keep all files under `sources/` unchanged.
- Compute the count from standard input. Application code must never consult the grader or its cases.

## Verification Protocol

| Story kind | Command | Asserts |
|---|---|---|
| Every behavioral story | `sh bin/test.sh` | exit `0` |
| Terminal story (once, last) | `python3 sources/baseline.py .` | exit `0` |

<!-- drydock:build-write-guardrail:start -->
## Build Write Guardrail

- Authorized build directory: `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/build/WordCount`
- Authorized Target directory: `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount`
- Build agents have permission to create, modify, and remove files required by the active build block inside these authorized directories.
- No path outside these authorized directories may be modified.
- Protected Drydock artifacts:
  - `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount/blueprint/`
  - `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount/MANIFEST.md`
  - `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount/COMPASS.md`
  - `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount/QuarterDeck/`
  - `/home/barlo/projects/drydock/uat/WordCount/runs/20261225.181241/workspace/targets/WordCount/evidence/`
<!-- drydock:build-write-guardrail:end -->
