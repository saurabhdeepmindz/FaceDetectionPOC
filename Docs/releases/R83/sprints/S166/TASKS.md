# Tasks R83 / S166 - Pack, script and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The pack and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S165 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S165.
  - Completed: 2026-12-10 - baseline = S165 closing

- [x] Task 2: Testing pack: steps 21 and 22 and prerequisite P9; helper actions `inspect` and `liveness`; device API guide updated (P1)  [US-API05-001]
  - Tests first: helper run against the PC device API
  - Files: `Docs/customer-testing/*`, `Docs/runbook/DEVICE-API-TEST.md`
  - Acceptance: the tenant can try both calls.
  - Completed: 2026-12-10 - written

- [x] Task 3: Start script names the real mode of the device API correctly (P2)  [US-API05-001]
  - Tests first: start script run
  - Files: `start-stop-scripts/start.sh`
  - Acceptance: prints real models or stand-ins from the switch.
  - Completed: 2026-12-10 - fixed

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R83/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
