# Tasks R73 / S145 - Dashboard extra panels

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R73 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S144 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R72.
  - Completed: 2026-12-09 - baseline = R72 gate (backend 3671, Vitest 1282, Playwright 278, PostgreSQL 77)

- [x] Task 2: Dashboard read: spoofs by reason, the busiest minute (IST) and the server-error count (three reads) (P0)  [US-TEN01-003]
  - Tests first: `test_dashboard_on_postgres.py` (`TC-TEN01-003-P09`)
  - Files: `dashboard_read/contract.py`, `dashboard_read/database.py`
  - Acceptance: counts of this tenant only, test calls never counted, no call gives an empty answer.
  - Completed: 2026-12-09 - built; PostgreSQL proof

- [x] Task 3: Summary answer carries `extras`; stand-in reader updated (P0)  [US-TEN01-003]
  - Tests first: `test_dashboard_service.py` (`TC-TEN01-003-P10`, `P11`)
  - Files: `dashboard_service.py`, `libs/telemetry/__init__.py`
  - Acceptance: an `extras` object with spoof reasons, busiest minute and server errors.
  - Completed: 2026-12-09 - built

- [x] Task 4: Console: the More detail card, with the reader of the new fields (P0)  [US-TEN01-003]
  - Tests first: `kpis.types.test.ts` (`TC-TEN01-003-F13`), `DashboardPage.test.tsx` (`F10` to `F12`), `dashboard.spec.ts` (`TC-TEN01-003-J30`)
  - Files: `kpis.types.ts`, `DashboardPage.tsx`, `dashboard.constants.ts`
  - Acceptance: an older server without `extras` still shows the page.
  - Completed: 2026-12-09 - built

- [x] Task 5: Gates of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - clean
