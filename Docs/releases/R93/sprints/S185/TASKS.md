# Tasks R93 / S185 - Report service and route

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R93 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S184 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R92.
  - Completed: 2026-12-10 - baseline = R92 gate (backend 3864, Vitest 1337, Playwright 290, PostgreSQL 84)

- [x] Task 2: `ReportService`: three report types as CSV, Tenant Administrator only, period at most 31 days, gate checked, 6 a minute, audit entry, safe cells (P0)  [US-API06-001]
  - Tests first: `test_report_service.py` (`TC-API06-001-P01`, `P02`, `S01`..`S05`)
  - Files: `libs/telemetry/services/report_service.py`
  - Acceptance: the CSV carries counts only; bad input reads nothing.
  - Completed: 2026-12-10 - built

- [x] Task 3: `GET /admin/v1/reports` router and wiring (P0)  [US-API06-001]
  - Tests first: `test_reports_router.py` (`TC-API06-001-J01`, `J02`)
  - Files: `reports_router.py`, `dashboard_composition.py`
  - Acceptance: CSV attachment with no-store; 401 and 403 as stated.
  - Completed: 2026-12-10 - built
