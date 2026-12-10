# Tasks R87 / S174 - Integrator dashboard routes and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The routes, the documents and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S173 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S173.
  - Completed: 2026-12-10 - baseline = S173 closing

- [x] Task 2: Key-based dashboard routes `GET /v1/telemetry/summary` and `/series` (key with scope recognize; tenant from the key; read as a Viewer) (P0)  [US-TEN01-003, US-TEN01-004]
  - Tests first: `test_telemetry_route.py` (`TC-TEN01-003-P40`, `S40`..`S44`, `TC-TEN01-004-P40`)
  - Files: `telemetry_router.py`, `telemetry_wiring.py`, `telemetry_response_schema.py`, `real_guards.py`, `real_wiring.py`, `main.py`, `openapi_enrichment.py`
  - Acceptance: the same figures as the console, read with a key; no key 401; a bad period 400.
  - Completed: 2026-12-10 - built

- [x] Task 3: Documents: integration guide rows, HEALTH-CHECKS runbook, OpenAPI files made again (P1)  [US-TEN01-003]
  - Tests first: `TC-API05-001-P34`
  - Files: `Docs/integration/*`, `Docs/runbook/HEALTH-CHECKS.md`, `Docs/openapi/*`
  - Acceptance: the guide names both routes.
  - Completed: 2026-12-10 - written

- [x] Task 4: By hand on the PC with the real models: ready after 16 s, first check 846 ms, both telemetry routes with a key (P0)  [US-API06-002]
  - Tests first: by hand
  - Files: none
  - Acceptance: no slow first call; the figures are returned.
  - Completed: 2026-12-10 - done

- [x] Task 5: Both services deployed on Railway (P1)  [US-API06-002]
  - Tests first: deployment status
  - Files: none
  - Acceptance: the deployments are SUCCESS.
  - Completed: 2026-12-10 - done

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R87/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
