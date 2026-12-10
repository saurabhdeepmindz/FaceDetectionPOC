# Tasks R71 / S141 - Remove a tenant Administrator and the keep date

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go ahead with R71 on your recommended defaults".

- [x] Task 1: Baseline: run every test of S01 to S140; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R70.
  - Completed: 2026-12-09 - baseline = R70 gate (backend 3643 / Vitest 1267 / Playwright 275 + 2 known + 1 skipped / PostgreSQL 73)

- [x] Task 2: A Super Administrator removes a tenant Administrator; the last active Administrator of a tenant is kept (409 LAST_TENANT_ADMIN) (P0)  [US-PLT04-017]
  - Tests first: `test_users_removal_router.py` (`TC-PLT04-017-J10`, `J11`, `S10`), `test_people_on_postgres.py` (`TC-PLT04-017-P01`, `P02`)
  - Files: `account_remove_service.py`, `last_tenant_admin_exception.py`, `user/{contract,database}.py`
  - Acceptance: only a Super Administrator; a Viewer stays with the tenant Administrator; two removals at the same moment leave one.
  - Completed: 2026-12-09 - rows locked per tenant; PostgreSQL proof

- [x] Task 3: Offboarding writes the time and the date the usage records are kept until (12 months, suggested) (P0)  [US-PLT01-014]
  - Tests first: `test_tenants_router.py` (`TC-PLT01-014-J10`), `test_tenant_onboarding_on_postgres.py` (`TC-PLT01-014-P01`)
  - Files: `tenant/{contract,database}.py`, `tenant_lifecycle_service.py`, `tenant_presenter.py`
  - Acceptance: the two columns that existed but were never written are set in one write with the status; the detail shows them.
  - Completed: 2026-12-09 - KEEP_MONTHS = 12

- [x] Task 4: Gates of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: all gates pass; no test lost.
  - Completed: 2026-12-09 - closing: backend 3647 passed
