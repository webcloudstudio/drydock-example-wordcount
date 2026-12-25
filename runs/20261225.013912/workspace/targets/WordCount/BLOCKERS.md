# Blockers: Uat Stage
- target: WordCount
- source: drydock uat WordCount
- declared: 2026-12-24T20:43:48-05:00

<!-- drydock-state: {"owner": "uat WordCount", "execution": "", "attempts": 1} -->

## blocker-001: initial-build-2
- kind: environmental
- class: uat stage
- auto-continue: no

### Error

drydock build WordCount exited 1.

stderr:
error: build failed for WordCount: 1 step(s)
  Run Failed - Next Steps
  Target   WordCount
  Failed   count-stdin — closed/failed: Refit governing set incomplete: every required criterion and governed gate must pass
  Next     DRYDOCK_WORKSPACE=/home/barlo/projects/drydock/uat/WordCount/runs/20261225.013912/workspace drydock diagnose WordCount --no-apply

Evidence:
  stderr: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.013912/evidence/commands/15-initial-build-2.stderr.log
  stdout: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.013912/evidence/commands/15-initial-build-2.stdout.log

### Why blocked

The build did not complete. UAT stopped before acceptance tests and scoring because the application is unfinished. Resolve the build error above before rerunning UAT.
