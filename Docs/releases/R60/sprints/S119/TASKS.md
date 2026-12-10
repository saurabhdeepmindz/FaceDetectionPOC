# Tasks R60 / S119 - Accuracy and speed figures (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R60 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S118 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R59 gate (backend 3505 / Vitest 1148 / Playwright 238 + 2 known + 1 skipped / PostgreSQL 56)

- [x] Task 2: Migration 0026: `evaluation_runs`, `evaluation_results`, `evaluation_points`; read-only to the app and platform roles, row-level security by tenant (P0)  [US-TEN10-003]
  - Tests first: PostgreSQL test
  - Files: `0026_evaluation_runs.py`
  - Acceptance: passes on PostgreSQL 16; the app role cannot insert.
  - Completed: 2026-12-08 - three tables, SELECT only

- [x] Task 3: Read repository of evaluation runs, curve points, live speed figures and step times (literal SQL) (P0)  [US-TEN10-002, 003]
  - Tests first: `test_accuracy_on_postgres.py`
  - Files: `accuracy_read/*`
  - Acceptance: tenant isolation proved on PostgreSQL.
  - Completed: 2026-12-08 - `AccuracyReadRepository`

- [x] Task 4: Target policy: the eight parameters with their targets and the status (met, close to the limit, not met, not available) set on the server only (P0)  [US-TEN10-001]
  - Tests first: `test_parameter_target_policy.py`, service tests
  - Files: `parameter_target_policy.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `ParameterTargetPolicy`

- [x] Task 5: Service: parameter table, source line, 90-day age flag, curves with the chosen threshold, step times with total (P0)  [US-TEN10-001, 002, 003, 004]
  - Tests first: `test_accuracy_dashboard_service.py`
  - Files: `accuracy_dashboard_service.py`, `run_not_found_exception.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `AccuracyDashboardService`

- [x] Task 6: CSV export of each panel, audited, 20 a minute per person, spreadsheet-safe text (P0)  [US-TEN10-012]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `export_csv`, event `accuracy_exported`

- [x] Task 7: Routes `GET /admin/v1/kpis/parameters`, `/evaluations`, `/steps`, `/export?panel=`; tenant Administrator and Viewer only, no-store (P0)  [US-TEN10-001, 002, 003, 012]
  - Tests first: `test_accuracy_router.py`
  - Files: `accuracy_router.py`, composition
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - four routes

- [x] Task 8: Whole-stack tests on PostgreSQL 16: tenant isolation of runs, results, points and live figures; the app role cannot write a run (P0)  [US-TEN10-003]
  - Tests first: `tests/postgres/test_accuracy_on_postgres.py` (2 new)
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (58)

- [x] Task 9: Gates, regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: all gates pass; earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3535 passed / 0 skipped / 3 xfailed; PostgreSQL 58; items 190 to 192
