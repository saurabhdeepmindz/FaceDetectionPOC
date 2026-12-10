# Tasks R68 / S135 - The decision notice, server part

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R68 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S134; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R67.
  - Completed: 2026-12-09 - baseline = R67 gate (backend 3609 / Vitest 1261 / Playwright 273 + 2 known + 1 skipped / PostgreSQL 72)

- [x] Task 2: Migration 0031: the time a decision was seen; decisions made before count as seen (P0)  [US-PLT05-009]
  - Tests first: `test_parameters_on_postgres.py` (`TC-PLT05-009-P01`)
  - Files: `0031_parameter_decision_seen.py`
  - Acceptance: no old decision shows as a new notice after the upgrade.
  - Completed: 2026-12-09 - parameter_requests.seen_at

- [x] Task 3: The store lists the unseen decisions of one person and dismisses one (P0)  [US-PLT05-009]
  - Tests first: `test_parameter_services.py` (`TC-PLT05-009-J01`, `S01`, `F01`, `F02`)
  - Files: `parameter_store/{contract,database}.py`
  - Acceptance: only a request of this person, of origin tenant, decided (approved, rejected or expired) and not yet dismissed.
  - Completed: 2026-12-09 - unseen, mark_seen

- [x] Task 4: The parameters list carries the notices; a route dismisses one (P0)  [US-PLT05-009]
  - Tests first: `test_parameters_router.py` (`TC-PLT05-009-J20`)
  - Files: `parameter_request_service.py`, `parameters_router.py`
  - Acceptance: a Viewer and a platform person get 403 on dismiss; a request that is not the person's own, not decided or already dismissed is 404.
  - Completed: 2026-12-09 - route POST /parameter-requests/{id}/seen

- [x] Task 5: Gates, PostgreSQL run and close of the sprint; change list (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3614 passed; PostgreSQL 73
