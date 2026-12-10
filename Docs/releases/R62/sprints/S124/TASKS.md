# Tasks R62 / S124 - Tenant parameters, routes and release

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Routes and the release gate.

- [x] Task 1: Baseline: run every test of S01 to S123; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S123 closing (backend 3575, Vitest 1156, Playwright 246)

- [x] Task 2: Routes under `/admin/v1`: parameters, parameter-requests, parameter-history (+export), platform queue, approve, reject, direct set (P0)  [US-PLT05-003 to 011]
  - Tests first: `test_parameters_router.py`
  - Files: `parameters_router.py`, `parameter_schema.py`, `parameters_composition.py`, `main.py`
  - Acceptance: no session 401; wrong role 403; strict bodies.
  - Completed: 2026-12-08 - 8 routes, no-store replies, standard errors

- [x] Task 3: Release gate over all suites (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all gates clean.
  - Completed: 2026-12-08 - Vitest 1156, Playwright 246, PostgreSQL 62

- [x] Task 4: Release note (RELEASE.md and RELEASE.html), pending epics, runbook step (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R62/`
  - Acceptance: the release note is written and rendered.
  - Completed: 2026-12-08 - Go
