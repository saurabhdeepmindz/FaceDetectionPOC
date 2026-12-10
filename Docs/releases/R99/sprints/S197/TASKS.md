# Tasks R99 / S197 - Purge function, repository and service

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go ahead with the keep-period purge as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S196 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R98.
  - Completed: 2026-12-10 - baseline = R98 gate (backend 3891, Vitest 1345, Playwright 293, PostgreSQL 86)

- [x] Task 2: Migration 0035: `tenants.purged_at` and the database function `purge_offboarded_tenant` (refuses unless offboarded, keep date passed, not purged; deletes the tenant's records in one transaction; keeps the tenant row, audit trail and deletion records; platform role only) (P0)  [US-PLT01-015]
  - Tests first: `test_tenant_purge_on_postgres.py` (`TC-PLT01-015-S70`, `S72`, `S73`)
  - Files: `0035_tenant_purge.py`, `tenant_model.py`
  - Acceptance: no live, suspended, early or already purged tenant can be touched.
  - Completed: 2026-12-10 - built

- [x] Task 3: `TenantPurgeRepository` (due list, purge) with contract, database and fake; `TenantPurgeService` (purges each due tenant, goes on after a failure, audit `tenant_data_purged` with the row count only) (P0)  [US-PLT01-015]
  - Tests first: `test_tenant_purge_service.py` (8 tests)
  - Files: `libs/tenants/repositories/tenant_purge/*`, `tenant_purge_service.py`
  - Acceptance: one failing tenant does not stop the others; nothing personal in the audit row.
  - Completed: 2026-12-10 - built
