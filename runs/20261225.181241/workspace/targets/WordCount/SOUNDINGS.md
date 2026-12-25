# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | FEATURE-WordCount.md | 553d61f4-ce03-5b40-8f09-cbba5f596cae | The root CLI follows the supplied cases for word counting, UTF-8 validation, and argument rejection. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T18:14:46+00:00 |
| ~ PREPASSED | FEATURE-AutomatedTests.md | 271501c1-362d-5670-9209-7f1cab74bc3a | The POSIX test command runs the project's automated tests successfully. | yes | VALID existing-behavior | yes | block-2 | green at this block's baseline too, before its code existed — confirm the criterion exercises the story's work | 2026-12-25T18:14:46+00:00 |
