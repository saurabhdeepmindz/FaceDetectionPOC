# Tasks R99 / S198 - Switch, PostgreSQL proof, deploy and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Wiring, proof and close.

- [x] Task 1: Baseline: run every test of S01 to S197 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S197.
  - Completed: 2026-12-10 - baseline = S197 closing

- [x] Task 2: Setting `TENANT_PURGE_ENABLED` (default off) and the hourly job in the admin API; `.env.example` and the parity test (P0)  [US-PLT01-015]
  - Tests first: the `.env.example` test, `test_tenant_onboarding_migration.py`
  - Files: `security_settings.py`, `tenant_composition.py`, `main.py`, `.env.example`
  - Acceptance: the job runs only when the owner switches it on.
  - Completed: 2026-12-10 - built

- [x] Task 3: PostgreSQL proof: every table with a tenant column is classified; a due tenant loses its records while the tenant row, audit and deletion records stay; other tenants untouched; a second pass finds nothing (P0)  [US-PLT01-015]
  - Tests first: `test_tenant_purge_on_postgres.py` (`TC-PLT01-015-S70`, `S71`, `P70`, `P71`)
  - Files: `tests/postgres/test_tenant_purge_on_postgres.py`
  - Acceptance: a new table with a tenant column fails the test until it is classified.
  - Completed: 2026-12-10 - built

- [x] Task 4: Privacy pack made again; deploy the admin API to Railway (migration 0035 runs; job stays off) (P1)  [US-PLT01-015]
  - Tests first: `test_privacy_proof.py`
  - Files: `PRIVACY-PROOF-PACK.md`
  - Acceptance: the migration is live and nothing is deleted.
  - Completed: 2026-12-10 - done

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R99/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3899, Vitest 1345, Playwright 293, PostgreSQL 92
