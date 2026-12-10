# Tasks R55 / S109 - The platform overview figures (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R55 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S108 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R54 gate (backend 3387 / Vitest 1032 / Playwright 196 + 2 known + 1 skipped / PostgreSQL 46)

- [x] Task 2: Read side: one read gives every tenant with its state, the checks counted this IST month and its monthly allowance (P0)  [US-PLT03-005]
  - Tests first: PostgreSQL tests
  - Files: `platform_usage_read/contract.py`, `database.py`
  - Acceptance: tests pass; the same monthly rows the usage report adds up.
  - Completed: 2026-12-08 - `overview_rows`

- [x] Task 3: Counts by state: active, suspended and offboarded, with zeros for a state that has none (P0)  [US-PLT03-005]
  - Tests first: `test_platform_overview_service.py`
  - Files: `platform_overview_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `counts`

- [x] Task 4: Checks this month and the busiest tenants (at most 5, none with no checks) with their share of all checks (P0)  [US-PLT03-005]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass; the shares are whole numbers of the total.
  - Completed: 2026-12-08 - `busiest`

- [x] Task 5: Close to the allowance: active tenants with an allowance at 80 per cent or more, highest first (same whole-number rule as the warning job) (P0)  [US-PLT03-005]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass; no allowance and a state other than active are left out.
  - Completed: 2026-12-08 - `near_allowance`

- [x] Task 6: Route `GET /admin/v1/overview` for the two platform roles, no-store; tenant roles 403; no session 401 (P0)  [US-PLT03-005, 014]
  - Tests first: `test_overview_router.py`
  - Files: `overview_router.py`, `usage_composition.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - overview route

- [x] Task 7: Overview and usage report agree for the same month (checks and the busiest tenants) (P0)  [US-PLT03-013]
  - Tests first: `test_platform_overview_service.py`
  - Files: same
  - Acceptance: test passes.
  - Completed: 2026-12-08 - agreement test

- [x] Task 8: Whole-stack test on PostgreSQL 16: the overview counts by state, lists the busiest and a tenant at its allowance, from real rows (P0)  [PA-01]
  - Tests first: `tests/postgres/test_usage_on_postgres.py` (1 new)
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (47)

- [x] Task 9: Gates: static rules, structure, secrets scan, bandit, ruff (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all pass.
  - Completed: 2026-12-08 - all pass

- [x] Task 10: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3398 passed / 0 skipped / 3 xfailed; PostgreSQL 47; items 175 to 177
