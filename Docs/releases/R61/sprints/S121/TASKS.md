# Tasks R61 / S121 - A written reason for every tenant status change (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R61 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S120 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R60 gate (backend 3535 / Vitest 1155 / Playwright 246 + 2 known + 1 skipped / PostgreSQL 58)

- [x] Task 2: Status request carries a `reason`; the schema accepts it as text (P0)  [US-PLT01-008]
  - Tests first: `test_tenants_router.py`
  - Files: `tenant_change_schema.py`, `tenants_router.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `StatusChangeSchema.reason`

- [x] Task 3: Service: suspend, reactivate and offboard need a reason of 3 to 300 characters (trimmed); a missing, short, long or non-text reason is 400 and nothing is written (P0)  [US-PLT01-008, 009]
  - Tests first: same (`TC-PLT01-008-J01`)
  - Files: `tenant_lifecycle_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `REASON_LENGTH`

- [x] Task 4: The reason is kept in the audit entry of the status change (P0)  [US-PLT01-008]
  - Tests first: same, and `test_recovery_on_postgres.py`
  - Files: `tenant_lifecycle_service.py`
  - Acceptance: the audit row holds the reason on PostgreSQL.
  - Completed: 2026-12-08 - audit `details.reason`

- [x] Task 5: Earlier status tests send a reason (P0)  [US-PLT01-008]
  - Tests first: `test_tenants_router.py`, `test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - updated

- [x] Task 6: Gates, regression and close of the sprint; change list and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`
  - Acceptance: all gates pass; earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3536 passed / 0 skipped / 3 xfailed; PostgreSQL 58; items 193 to 195
