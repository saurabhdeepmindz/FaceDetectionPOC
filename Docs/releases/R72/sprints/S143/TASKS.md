# Tasks R72 / S143 - Keep period per tenant

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go ahead with R72 on your recommended defaults".

- [x] Task 1: Baseline: run every test of S01 to S142; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R71.
  - Completed: 2026-12-09 - baseline = R71 gate (backend 3647 / Vitest 1271 / Playwright 276 + 2 known + 1 skipped / PostgreSQL 76)

- [x] Task 2: Migration 0032: months to keep per tenant (1 to 120, default 12) (P0)  [US-PLT01-014]
  - Tests first: `test_tenant_onboarding_on_postgres.py` (`TC-PLT01-014-P02`)
  - Files: `0032_tenant_keep_months.py`, `tenant_model.py`
  - Acceptance: existing tenants get 12; a value outside the range is refused by the database.
  - Completed: 2026-12-09 - column and check

- [x] Task 3: Route to set the keep period per tenant; offboarding uses it; the date moves when it changes (P0)  [US-PLT01-014]
  - Tests first: `test_tenants_router.py` (`TC-PLT01-014-J12`, `J13`)
  - Files: `tenants_router.py`, `tenant_lifecycle_service.py`, `tenant/{contract,database}.py`, `tenant_change_schema.py`, `tenant_presenter.py`
  - Acceptance: Super Administrator only; 400 outside 1 to 120 or not a whole number; audited; 404 unknown.
  - Completed: 2026-12-09 - PUT /tenants/{id}/keep-period

- [x] Task 4: Gates of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3671 passed
