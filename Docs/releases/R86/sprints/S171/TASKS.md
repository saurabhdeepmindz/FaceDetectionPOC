# Tasks R86 / S171 - Readiness

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R86 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S170 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R85.
  - Completed: 2026-12-10 - baseline = R85 gate (backend 3756, Vitest 1332, Playwright 290, PostgreSQL 80)

- [x] Task 2: Readiness service: one check per need, fails closed, time limit 2 s, answer kept 5 s, no reason in the answer (P0)  [US-API06-002]
  - Tests first: `test_readiness_service.py` (`TC-API06-002-P30`, `P31`, `S30`..`S32`)
  - Files: `libs/observability/services/readiness_service.py`
  - Acceptance: all good is ready; a failing, raising or hanging check is not ready; no checks is not ready.
  - Completed: 2026-12-10 - built

- [x] Task 3: Database ping repository (`SELECT 1`) in the observability library (P0)  [US-API06-002]
  - Tests first: `test_readiness_wiring.py`; PostgreSQL gate
  - Files: `libs/observability/repositories/ping/*`
  - Acceptance: the only SQL of the check lives in a repository.
  - Completed: 2026-12-10 - built

- [x] Task 4: `GET /health/ready` on the device API and the admin API; wiring of database, cache and model-file checks (P0)  [US-API06-002]
  - Tests first: `test_readiness_wiring.py` (`TC-API06-002-S33`, `P32`..`P34`, `S34`, `S35`)
  - Files: `health_router.py` (both apps), `readiness_wiring.py`, `admin_api/main.py`, `pipeline_wiring.py`
  - Acceptance: 200 ready or 503 with names only; with nothing installed 503.
  - Completed: 2026-12-10 - built
