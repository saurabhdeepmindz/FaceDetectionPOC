# Tasks R56 / S111 - The audit log (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R56 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S110 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R55 gate (backend 3398 / Vitest 1042 / Playwright 203 + 2 known + 1 skipped / PostgreSQL 47)

- [x] Task 2: Read side: one read gives a page of the tenant's checks (newest first, filters, keyset position) and one check by id; test calls never listed (P0)  [US-TEN07-002]
  - Tests first: PostgreSQL test
  - Files: `check_log_read/contract.py`, `database.py`
  - Acceptance: passes on PostgreSQL 16; another tenant's rows never appear.
  - Completed: 2026-12-08 - `CheckLogReadRepository`

- [x] Task 3: List: last 7 IST days by default, at most 93 days, filters outcome, call, group, key, check id; a bad filter is 400 and nothing is read (P0)  [US-TEN07-002]
  - Tests first: `test_check_log_query_service.py`
  - Files: `check_log_query_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `list_checks`

- [x] Task 4: Pages by a cursor that stays right while new checks arrive; limit 1 to 200, default 50 (P0)  [US-TEN07-002]
  - Tests first: same
  - Files: same
  - Acceptance: no row repeated or missed over pages.
  - Completed: 2026-12-08 - cursor

- [x] Task 5: Detail: one check with its step times, strictness used and liveness pass mark; unknown, expired and another tenant's check are the same 404 (P0)  [US-TEN07-003]
  - Tests first: same
  - Files: same, `check_not_found_exception.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `detail`

- [x] Task 6: CSV of a window (at most 31 days and 100,000 rows) with a BOM, IST times, cells safe against formulas; audited as `check_log_exported`; 10 a minute per person (P0)  [US-TEN07-004]
  - Tests first: same
  - Files: same, `csv_safe_text_service.py` (moved to common)
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `export_csv`

- [x] Task 7: Routes `GET /admin/v1/logs` (and `format=csv`) and `GET /admin/v1/logs/{id}` for Administrator and Viewer; platform roles 403; no session 401; no-store (P0)  [US-TEN07-002, 003, 004]
  - Tests first: `test_logs_router.py`
  - Files: `logs_router.py`, `logs_composition.py`, `main.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - logs routes

- [x] Task 8: Whole-stack test on PostgreSQL 16: a tenant sees only its own checks newest first, never a test call; filter and keyset position work (P0)  [PA-01]
  - Tests first: `tests/postgres/test_usage_on_postgres.py` (1 new)
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (48)

- [x] Task 9: Gates: static rules, structure, secrets scan, bandit, ruff (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all pass.
  - Completed: 2026-12-08 - all pass

- [x] Task 10: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3425 passed / 0 skipped / 3 xfailed; PostgreSQL 48; items 178 to 180
