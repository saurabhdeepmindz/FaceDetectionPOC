# Tasks R95 / S189 - Reports page

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R95 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S188 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R94.
  - Completed: 2026-12-10 - baseline = R94 gate (backend 3877, Vitest 1337, Playwright 290, PostgreSQL 84)

- [x] Task 2: Reports service and page: `reports.service.ts` (type and days checked before a call, each status its own kind), `ReportsRoute` (report, period, Download CSV, plain refusals, session ended), `/reports` page (P0)  [US-API06-001]
  - Tests first: `reports.service.test.ts` (`TC-API06-001-F01`), `ReportsRoute.test.tsx` (`TC-API06-001-F02`)
  - Files: `features/reports/*`, `app/(console)/reports/page.tsx`
  - Acceptance: a tenant Administrator saves the CSV; a bad period never reaches the server.
  - Completed: 2026-12-10 - built

- [x] Task 3: The server list of pages: `/reports` for the tenant Administrator only (P0)  [US-API06-001]
  - Tests first: `test_console_routes.py` (`TC-API06-001-J43`)
  - Files: `config/console_routes.py`
  - Acceptance: a Viewer and the platform roles cannot open the page.
  - Completed: 2026-12-10 - built
