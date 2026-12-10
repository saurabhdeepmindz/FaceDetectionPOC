# Tasks R86 / S172 - Stage timings, documents, close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The timings, documents and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S171 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S171.
  - Completed: 2026-12-10 - baseline = S171 closing

- [x] Task 2: Stage timings: `embed` and `match` in verify and identify; `embed` and `store` in enrol (P1)  [US-API06-005]
  - Tests first: `test_check_pipeline_service.py` (`TC-API06-005-P30`)
  - Files: `check_pipeline_service.py`, `enrollment_pipeline_service.py`
  - Acceptance: the reply and the log row carry the time of each stage.
  - Completed: 2026-12-10 - built

- [x] Task 3: Runbook HEALTH-CHECKS.md; integration guide row for `/health/ready`; OpenAPI files made again (P1)  [US-API06-002]
  - Tests first: `TC-API05-001-P34` (guide names every route)
  - Files: `Docs/runbook/HEALTH-CHECKS.md`, `Docs/integration/*`, `Docs/openapi/*`
  - Acceptance: the routes and the timings are described.
  - Completed: 2026-12-10 - written

- [x] Task 4: Both services deployed on Railway; `/health/ready` answered there (P1)  [US-API06-002]
  - Tests first: by hand
  - Files: none
  - Acceptance: the deployments are SUCCESS.
  - Completed: 2026-12-10 - done

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R86/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
