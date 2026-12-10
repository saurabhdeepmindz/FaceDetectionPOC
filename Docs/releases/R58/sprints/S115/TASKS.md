# Tasks R58 / S115 - The tenant dashboard (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R58 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S114 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R57 gate (backend 3449 / Vitest 1102 / Playwright 220 + 2 known + 1 skipped / PostgreSQL 50)

- [x] Task 2: Read the check log for the dashboard: totals, outcome mix, refusals by reason, spoofs, p95 and average time, all inside a window and for one gate or all (P0)  [US-TEN01-003, 004, 005]
  - Tests first: PostgreSQL test
  - Files: `dashboard_read/contract.py`, `database.py`
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - `DashboardReadRepository` (literal SQL, no hourly roll-up job)

- [x] Task 3: Series over time (hour or day step, IST) with checks, average and p95 time (P0)  [US-TEN01-006]
  - Tests first: `test_dashboard_service.py`, PostgreSQL test
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `series`

- [x] Task 4: Summary: tiles, percentages, 250 ms target, allowance meter (same figure as Tenant Usage), tenant status, the gates of the tenant (P0)  [US-TEN01-003, 007, 009, 010]
  - Tests first: same
  - Files: `dashboard_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `summary`

- [x] Task 5: Window rules: default last 7 IST days, at most 92 days, from not after to; a gate that is not the tenant's is refused (P0)  [US-TEN01-008, 011]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - window and gate checks

- [x] Task 6: CSV of a panel (outcome, reason, checks, latency), spoof-safe cells, 20 exports a minute for each person, audit row `dashboard_exported` (P0)  [US-TEN01-013]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `export_csv`

- [x] Task 7: Roles: Administrator and Viewer read and export; platform people and no session refused (P0)  [US-TEN01-015]
  - Tests first: `test_kpis_router.py`
  - Files: `kpis_router.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - roles

- [x] Task 8: Routes `GET /admin/v1/kpis` and `GET /admin/v1/kpis/series` (with `format=csv&metric=`), no-store (P0)  [US-TEN01-003, 006, 013]
  - Tests first: same
  - Files: `kpis_router.py`, `dashboard_composition.py`, `main.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - routes

- [x] Task 9: Whole-stack test on PostgreSQL 16 with real rows and row-level security (P0)  [US-TEN01-003]
  - Tests first: `tests/postgres/test_dashboard_on_postgres.py` (1 new)
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (51)

- [x] Task 10: Gates, regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: all gates pass; earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3470 passed / 0 skipped / 3 xfailed; PostgreSQL 51; items 184 to 186
