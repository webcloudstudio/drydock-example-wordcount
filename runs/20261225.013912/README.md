# WORDCOUNT

- Short description: Drydock uat - WordCount builds a Python command-line word counter from a native Drydock brief. Eight cases check exact output and exit codes for UTF-8 input, the six ASCII separators, invalid bytes and unexpected arguments. Standard library only. Run with drydock uat WordCount.
- Status: BLOCKED: UAT STAGE

1 of 4 receipt claims proven. Open `index.html` for the linked proof kit; verify it with `sha256sum -c SHA256SUMS`.

## Receipt

| Claim | Verdict | Recorded outcome | Proof |
|---|---|---|---|
| Lifecycle completed | FAIL | 17 lifecycle commands executed; the run ended at 17-after-initial-build-build-status. | [result.json](result.json) |
| External conformance suite passed | UNPROVEN | The configured external conformance suite was not executed. | — |
| Release score passed | UNPROVEN | No release score was recorded for this run. | — |
| Integrity verification passed | PASS | 286 files digested; verify with sha256sum -c SHA256SUMS. | [SHA256SUMS](SHA256SUMS) |

## Run facts

- Drydock: `1.0.0` (commit `7d84c4b05b6893d9680fcd6ecdf924fd9a887125`)
- Provider and model: `codex` / `gpt-6-luna`
- Platform: `Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.35` on Python `3.12.13`
- Run: `20261225.013912`
- Elapsed: 276.5s
- LLM calls: 11
- Tokens: cached 524,328; uncached 218,350; output 10,349
- LLM elapsed: 232.5s
- Build passes: 2; repairs: 6 attempts allowed
- Conformance: not executed
- Advisory scores: none recorded

## RUN SUMMARY

- Input specification: [`sources/INSTRUCTIONS.md`](sources/INSTRUCTIONS.md)
- Delivered Code: [`build/WordCount/`](build/WordCount)
- Test Results: not recorded for this run.

## Shortfall

- Degraded: initial-build-2 exited 1

## Commands

| # | Command | Exit | Elapsed | Output |
|---|---|---|---|---|
| 01-init | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock init WordCount` | 0 | 0.1s | [stdout](evidence/commands/01-init.stdout.log) · [stderr](evidence/commands/01-init.stderr.log) |
| 02-import-sources | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock import WordCount sources --format markdown` | 0 | 0.1s | [stdout](evidence/commands/02-import-sources.stdout.log) · [stderr](evidence/commands/02-import-sources.stderr.log) |
| 03-analyze | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock analyze WordCount` | 0 | 28.7s | [stdout](evidence/commands/03-analyze.stdout.log) · [stderr](evidence/commands/03-analyze.stderr.log) · [llm](evidence/commands/03-analyze.llm.log) |
| 04-plan | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock plan WordCount --override` | 0 | 94.5s | [stdout](evidence/commands/04-plan.stdout.log) · [stderr](evidence/commands/04-plan.stderr.log) · [llm](evidence/commands/04-plan.llm.log) |
| 05-plan-verify | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock plan verify WordCount` | 0 | 0.2s | [stdout](evidence/commands/05-plan-verify.stdout.log) · [stderr](evidence/commands/05-plan-verify.stderr.log) |
| 06-after-plan-build-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build status WordCount` | 0 | 0.1s | [stdout](evidence/commands/06-after-plan-build-status.stdout.log) · [stderr](evidence/commands/06-after-plan-build-status.stderr.log) |
| 07-after-plan-target-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status WordCount` | 0 | 0.1s | [stdout](evidence/commands/07-after-plan-target-status.stdout.log) · [stderr](evidence/commands/07-after-plan-target-status.stderr.log) |
| 08-after-plan-workspace-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status` | 0 | 0.1s | [stdout](evidence/commands/08-after-plan-workspace-status.stdout.log) · [stderr](evidence/commands/08-after-plan-workspace-status.stderr.log) |
| 09-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status WordCount --ready` | 0 | 0.1s | [stdout](evidence/commands/09-initial-ready.stdout.log) · [stderr](evidence/commands/09-initial-ready.stderr.log) |
| 10-initial-build-1 — Build every story that is ready, with repair calls on failed checks | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build WordCount --override --repair-attempts 6` | 0 | 100.5s | [stdout](evidence/commands/10-initial-build-1.stdout.log) · [stderr](evidence/commands/10-initial-build-1.stderr.log) · [llm](evidence/commands/10-initial-build-1.llm.log) |
| 11-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status WordCount --ready` | 1 | 0.1s | [stdout](evidence/commands/11-initial-ready.stdout.log) · [stderr](evidence/commands/11-initial-ready.stderr.log) |
| 12-initial-complete — Confirm every story is implemented (status --check) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status WordCount --check` | 1 | 0.1s | [stdout](evidence/commands/12-initial-complete.stdout.log) · [stderr](evidence/commands/12-initial-complete.stderr.log) |
| 13-initial-diagnose-1 | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock diagnose WordCount --apply` | 0 | 32.4s | [stdout](evidence/commands/13-initial-diagnose-1.stdout.log) · [stderr](evidence/commands/13-initial-diagnose-1.stderr.log) |
| 14-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status WordCount --ready` | 0 | 0.1s | [stdout](evidence/commands/14-initial-ready.stdout.log) · [stderr](evidence/commands/14-initial-ready.stderr.log) |
| 15-initial-build-2 — Build every story that is ready, with repair calls on failed checks | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build WordCount --override --repair-attempts 6` | 1 | 18.9s | [stdout](evidence/commands/15-initial-build-2.stdout.log) · [stderr](evidence/commands/15-initial-build-2.stderr.log) · [llm](evidence/commands/15-initial-build-2.llm.log) |
| 16-initial-diagnose-2 | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock diagnose WordCount --apply` | 1 | 0.2s | [stdout](evidence/commands/16-initial-diagnose-2.stdout.log) · [stderr](evidence/commands/16-initial-diagnose-2.stderr.log) |
| 17-after-initial-build-build-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build status WordCount` | 1 | 0.1s | [stdout](evidence/commands/17-after-initial-build-build-status.stdout.log) · [stderr](evidence/commands/17-after-initial-build-build-status.stderr.log) |

## Evidence

- [`evidence/commands/`](evidence/commands) — stdout and stderr of every command
- [`evidence/prompts/`](evidence/prompts) — the assembled prompt for every LLM call
- [`evidence/provider_raw/`](evidence/provider_raw) — unmodified provider transcripts
- [`evidence/llm_logs/`](evidence/llm_logs) — call banners and token accounting
- [`result.json`](result.json) — the machine-readable record of this run
