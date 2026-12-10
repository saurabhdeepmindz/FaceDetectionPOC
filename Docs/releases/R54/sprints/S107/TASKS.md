# Tasks R54 / S107 - Platform usage is counted by outcome and read (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R54 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S106 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R53 gate (backend 3344 / Vitest 1016 / Playwright 188 + 2 known + 1 skipped / PostgreSQL 44)

- [x] Task 2: Migration 0024: the outcome columns matched, not_matched and spoof on usage_monthly (the existing rejected column holds the refused calls) (P0)  [US-PLT03-001]
  - Tests first: PostgreSQL tests
  - Files: `migrations/versions/0024_usage_monthly_outcomes.py`
  - Acceptance: migration runs on PostgreSQL 16; the figures start at zero.
  - Completed: 2026-12-08 - 0024

- [x] Task 3: Counter records what a call ended in: matched, not matched, refused or spoof for verify and identify, in the same transaction as the call row; a refused or spoof call adds no check, no photos and no day (P0)  [US-PLT03-001, 012]
  - Tests first: `test_usage_counter_database.py`, `test_call_counting.py`
  - Files: `usage_counter/database.py`, `call_record_service.py`, the counter ports
  - Acceptance: tests pass; an unknown kind is refused.
  - Completed: 2026-12-08 - `CallRecordService.usage_kind`, `count(..., kind)`

- [x] Task 4: Platform read repository: the tenant list and the monthly sums of a period for every tenant (P0)  [US-PLT03-003]
  - Tests first: PostgreSQL tests
  - Files: `libs/usage/repositories/platform_usage_read`
  - Acceptance: tests pass; only the platform role reads across tenants.
  - Completed: 2026-12-08 - read repository

- [x] Task 5: `CsvSafeTextService`: a cell that a spreadsheet could run as a formula is made plain text; commas, quotes and line breaks are quoted (P0)  [US-PLT03-004]
  - Tests first: `test_platform_usage_service.py`
  - Files: `csv_safe_text_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `CsvSafeTextService`

- [x] Task 6: `PlatformUsageService.report`: one row for each tenant (zeros included) and a total for a period of months (default this IST month, at most 24); a bad month, period or tenant is 400; a tenant person is 403; the outcomes are checked to add up to the checks (P0)  [US-PLT03-003]
  - Tests first: `test_platform_usage_service.py`
  - Files: `platform_usage_service.py`
  - Acceptance: tests pass; nothing is read for a refused person.
  - Completed: 2026-12-08 - `report`

- [x] Task 7: `PlatformUsageService.export_csv`: byte order mark, header, one row each and a total; audited as `platform_usage_exported`; 10 a minute for each person (P0)  [US-PLT03-004]
  - Tests first: `test_platform_usage_service.py`
  - Files: same
  - Acceptance: tests pass; a formula in a tenant name is plain text.
  - Completed: 2026-12-08 - `export_csv`

- [x] Task 8: Route: `GET /admin/v1/usage` gives the platform report to the two platform roles (with `from`, `to`, `tenant`, `format=csv`) and the tenant's own page to tenant roles; no-store headers (P0)  [US-PLT03-003, 004]
  - Tests first: `test_platform_usage_router.py`
  - Files: `usage_router.py`, `usage_composition.py`
  - Acceptance: tests pass; support may read and export.
  - Completed: 2026-12-08 - route dispatch by role

- [x] Task 9: Whole-stack tests on PostgreSQL 16: the platform reads every tenant's outcomes, a refused call adds no check, the device role sees only its own month row and cannot delete it (P0)  [PA-01]
  - Tests first: `tests/postgres/test_usage_on_postgres.py` (2 new)
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (46)

- [x] Task 10: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3387 passed / 0 skipped / 3 xfailed; PostgreSQL 46; items 172 to 174
