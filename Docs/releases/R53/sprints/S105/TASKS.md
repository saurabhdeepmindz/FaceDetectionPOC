# Tasks R53 / S105 - Tenant usage is counted and read (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R53 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S104 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R52 gate (backend 3300 / Vitest 991 / Playwright 180 + 2 known + 1 skipped / PostgreSQL 41)

- [x] Task 2: Migration 0023: table usage_daily (tenant, IST day, checks, photos) with row-level security; the device role may write, the platform role may write, nobody may delete (P0)  [US-TEN08-001]
  - Tests first: PostgreSQL tests
  - Files: `migrations/versions/0023_usage_daily.py`
  - Acceptance: migration runs on PostgreSQL 16; the device role sees only its own tenant's days and cannot delete.
  - Completed: 2026-12-08 - 0023

- [x] Task 3: IST day rule: `IstDayService` gives the IST calendar day of a moment and the first and last day of a month (P0)  [US-TEN08-001]
  - Tests first: `test_usage_query_service.py` (IstDayService)
  - Files: `libs/usage/services/ist_day_service.py`
  - Acceptance: tests pass; 18:30 UTC is already the next IST day; December and a leap February are right.
  - Completed: 2026-12-08 - `IstDayService`

- [x] Task 4: Metering switched on (CD-17): the pipeline counts one check for a verify or identify that compared a face (matched or not matched) with its photos; enrolment, refused, replayed and failed calls count nothing; the month and the day are written in the same transaction as the call row (P0)  [US-TEN08-001]
  - Tests first: `test_call_counting.py`, updated counter tests
  - Files: `call_record_service.py`, `usage_counter/database.py`, `check_log_port.py`
  - Acceptance: tests pass; a multi-photo check is one check and its photos are counted apart (Q-014, P-D6).
  - Completed: 2026-12-08 - `CallRecordService.is_counted`

- [x] Task 5: Read side: `UsageReadDatabaseRepository` gives the allowance, the month totals and the days of a period (P0)  [US-TEN08-001]
  - Tests first: PostgreSQL tests
  - Files: `libs/usage/repositories/usage_read`
  - Acceptance: tests pass; only the session's tenant is read.
  - Completed: 2026-12-08 - read repository

- [x] Task 6: `UsageQueryService.report`: month (default this IST month), allowance, checks used, photos, share, 80 per cent and used-up flags, days newest first with zeros for quiet days; a month badly written, in the future or older than the kept days is 400 (P0)  [US-TEN08-001]
  - Tests first: `test_usage_query_service.py`
  - Files: `usage_query_service.py`
  - Acceptance: tests pass; a platform person is 403 and nothing is read.
  - Completed: 2026-12-08 - `report`

- [x] Task 7: `UsageQueryService.export_csv`: day, checks, photos for a period of at most 93 days in the kept window; audited as `usage_exported` with the tenant and dates only; 10 a minute for each person, then 429 with Retry-After (P0)  [US-TEN08-002]
  - Tests first: `test_usage_query_service.py`
  - Files: `usage_query_service.py`
  - Acceptance: tests pass; the CSV equals the page.
  - Completed: 2026-12-08 - `export_csv`

- [x] Task 8: Routes `GET /admin/v1/usage` and `GET /admin/v1/usage/export`, wired into the admin API; the tenant is never a parameter; no-store headers (P0)  [US-TEN08-001, 002]
  - Tests first: `test_usage_router.py`
  - Files: `usage_router.py`, `usage_composition.py`, `main.py`
  - Acceptance: tests pass; Administrator and Viewer read; no session is 401, a platform person 403.
  - Completed: 2026-12-08 - two routes

- [x] Task 9: Whole-stack tests on PostgreSQL 16: a counted check writes month and day, an uncounted call writes nothing, a tenant reads only its own days, the device role cannot delete (P0)  [PA-01]
  - Tests first: `tests/postgres/test_usage_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (44)

- [x] Task 10: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3344 passed / 0 skipped / 3 xfailed; PostgreSQL 44; items 169 to 171
