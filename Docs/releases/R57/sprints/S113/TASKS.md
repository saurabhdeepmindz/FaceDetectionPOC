# Tasks R57 / S113 - The tenant policy (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R57 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S112 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R56 gate (backend 3425 / Vitest 1077 / Playwright 211 + 2 known + 1 skipped / PostgreSQL 48)

- [x] Task 2: Table `tenant_policy` (one row a tenant, four values, who and when) with row-level security; migration 0025 (P0)  [US-TEN06-001]
  - Tests first: PostgreSQL test
  - Files: `0025_tenant_policy.py`
  - Acceptance: passes on PostgreSQL 16; another tenant cannot read or change the row.
  - Completed: 2026-12-08 - migration 0025

- [x] Task 3: Values, defaults (0.42, 80 px, 25 degrees, 0.85) and allowed ranges; the rule that checks a set of values against the ranges (P0)  [US-TEN06-003]
  - Tests first: `test_policy_service.py`
  - Files: `policy_values_model.py`, `platform_limits_policy.py`
  - Acceptance: tests pass; not a number, not whole and outside the range each refused.
  - Completed: 2026-12-08 - `PlatformLimitsPolicy`

- [x] Task 4: Store: read and replace a tenant's row (P0)  [US-TEN06-001]
  - Tests first: PostgreSQL test
  - Files: `policy_value/contract.py`, `database.py`
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - `PolicyValueRepository`

- [x] Task 5: Read: the saved values or the defaults, with the ranges, who changed them last and when (P0)  [US-TEN06-001]
  - Tests first: `test_policy_service.py`
  - Files: `policy_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `PolicyService.read`

- [x] Task 6: Save: ranges current now, never sent by the request; a save that changes nothing writes nothing (P0)  [US-TEN06-002, 003]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `PolicyService.save`

- [x] Task 7: Change record: one audit row for each changed value with its old and new value; a refused save recorded too (P0)  [US-TEN06-004]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `policy_changed`, `policy_change_refused`

- [x] Task 8: What a check reads: the saved values of the tenant or the defaults (P0)  [US-TEN06-013]
  - Tests first: same, PostgreSQL test
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `values_for_checks`

- [x] Task 9: Routes `GET` and `PUT /admin/v1/policy` for the Administrator; a Viewer and platform people 403; no session 401; no-store; whole-stack test on PostgreSQL 16 (P0)  [US-TEN06-001, 002]
  - Tests first: `test_policy_router.py`, `tests/postgres/test_policy_on_postgres.py` (2 new)
  - Files: `policy_router.py`, `policy_composition.py`, `main.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - passes (50)

- [x] Task 10: Gates, regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: all gates pass; earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3449 passed / 0 skipped / 3 xfailed; PostgreSQL 50; items 181 to 183
