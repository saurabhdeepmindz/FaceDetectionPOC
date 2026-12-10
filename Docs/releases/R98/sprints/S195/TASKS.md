# Tasks R98 / S195 - Gate choice on the Reports page

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R98 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S194 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R97.
  - Completed: 2026-12-10 - baseline = R97 gate (backend 3887, Vitest 1344, Playwright 293, PostgreSQL 86)

- [x] Task 2: Gate list for the Reports page: `ReportService.gates` and `GET /admin/v1/reports/gates` (tenant Administrator only, no-store) (P0)  [US-API06-001]
  - Tests first: `test_report_service.py` (`TC-API06-001-P03`), `test_reports_router.py` (`TC-API06-001-J03`)
  - Files: `report_service.py`, `reports_router.py`
  - Acceptance: the page can list the tenant's groups; other roles are refused.
  - Completed: 2026-12-10 - built

- [x] Task 3: Gate choice on the Reports page (All gates or one group); the gate goes into the request and the file name; a bad gate is refused on the page (P0)  [US-API06-001]
  - Tests first: `reports.service.test.ts`, `ReportsRoute.test.tsx`, `reports.spec.ts` (`TC-API06-001-J40`)
  - Files: `reports.service.ts`, `ReportsRoute.tsx`, `reports.constants.ts`
  - Acceptance: a report for one gate downloads with the gate in its name.
  - Completed: 2026-12-10 - built
