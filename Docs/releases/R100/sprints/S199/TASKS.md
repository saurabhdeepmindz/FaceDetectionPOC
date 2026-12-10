# Tasks R100 / S199 - Tenant isolation on every table

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R100 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S198 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R99.
  - Completed: 2026-12-10 - baseline = R99 gate (backend 3899, Vitest 1345, Playwright 293, PostgreSQL 92)

- [x] Task 2: PostgreSQL proof that every table with a tenant column has forced row-level security, a policy on the session tenant and a platform-role policy (P0)  [US-PLT01-014]
  - Tests first: `test_every_tenant_table_isolated_on_postgres.py` (`TC-PLT01-014-S60`, `S61`, `S62`)
  - Files: `tests/postgres/test_every_tenant_table_isolated_on_postgres.py`
  - Acceptance: a table added later without isolation fails the gate.
  - Completed: 2026-12-10 - built

- [x] Task 3: The app role reads nothing without a tenant and nothing of another tenant; the one listed exception (`api_keys`) is written down with its reason and keeps only a hash (P0)  [US-PLT01-014]
  - Tests first: same file (`TC-PLT01-014-S63`, `S64`)
  - Files: same file
  - Acceptance: the exception list is exactly one table.
  - Completed: 2026-12-10 - built
