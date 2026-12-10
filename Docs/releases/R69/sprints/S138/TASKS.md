# Tasks R69 / S138 - Smoke run, run guide and the epic map

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Proof and documents of the same release.

- [x] Task 1: Baseline: run every test of S01 to S137 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S137.
  - Completed: 2026-12-09 - baseline = S137 closing (backend 3629, Vitest 1267, Playwright 275)

- [x] Task 2: Smoke run on Docker: build, start, migrations, health, first admin, console to API call (P0)  [US-API08-001]
  - Tests first: manual run, result in `test-results/deploy-smoke.txt`
  - Files: none
  - Acceptance: all services healthy; migrations at 0031; the seeded address printed; the console reaches the API.
  - Completed: 2026-12-09 - run on this machine with throwaway values

- [x] Task 3: Deployment run guide for the server operator (P0)  [US-API08-001]
  - Tests first: none
  - Files: `Docs/runbook/DEPLOY-ADMIN.md`, `RUN-LOCAL.md` step 35
  - Acceptance: settings, start, smoke, first admin, hardening, known limits.
  - Completed: 2026-12-09 - written

- [x] Task 4: Epics mapped to releases and sprints with priority (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/planned/EPIC-RELEASE-SPRINT-MAP.md`
  - Acceptance: Priority 1 and 2 and the sequence R69 to R76.
  - Completed: 2026-12-09 - written and rendered

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R69/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1267, Playwright 275 passed + 2 known failures + 1 skipped; Go
