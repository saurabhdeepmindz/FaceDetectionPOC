# Tasks R52 / S103 - Limits and capabilities take effect (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R52 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S102 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R51 gate (backend 3256 / Vitest 963 / Playwright 175 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Migration 0022: tables tenant_features (the capability switches) and allowance_warnings (the 80 per cent flag), each with row-level security; the device role may only read them (P0)  [US-PLT02-007, 008]
  - Tests first: PostgreSQL tests
  - Files: `migrations/versions/0022_tenant_features_and_warnings.py`, `libs/tenants/models`
  - Acceptance: migration runs on PostgreSQL 16; the device role cannot write either table.
  - Completed: 2026-12-08 - 0022

- [x] Task 3: Limit reader: `EffectiveLimitService` and `DatabaseTenantLimits` give a tenant's saved limits, switches and checks used this month, read on every call; a failing or empty read is 503 (P0)  [US-PLT02-004, 005]
  - Tests first: `test_tenant_limit_services.py`, PostgreSQL tests
  - Files: `libs/tenants/services/effective_limit_service.py`, `libs/tenants/repositories/tenant_limits_reader`
  - Acceptance: tests pass; a saved change is read on the next call; never read as "no limit".
  - Completed: 2026-12-08 - `EffectiveLimitService`

- [x] Task 4: Request limit: the device API counts each key against its tenant's saved limit and shows that limit in the headers; over it is 429 with Retry-After; installed with the other real parts (P0)  [US-PLT02-005]
  - Tests first: `test_tenant_limits_on_device_api.py`
  - Files: `rate_limit_dependency.py`, `real_wiring.py`
  - Acceptance: tests pass; another tenant is not slowed; the refusal shows only this key's figures.
  - Completed: 2026-12-08 - tenant limit in the limiter

- [x] Task 5: Monthly allowance: `AllowanceService` refuses a verify or identify with 429 ALLOWANCE_EXCEEDED when the checks used reach the allowance, behind the setting ENFORCE_MONTHLY_ALLOWANCE (off until the owner decides stop or warn only) (P0)  [US-PLT02-006]
  - Tests first: same
  - Files: `allowance_service.py`, `tenant_limits_guard_dependency.py`, `security_settings.py`
  - Acceptance: tests pass; with the setting off nothing is read or refused; one check left still runs.
  - Completed: 2026-12-08 - `AllowanceService`, `AllowanceGuard`

- [x] Task 6: Capability check: `FeatureCheckService` refuses with 403 FEATURE_NOT_ENABLED the standalone live-person route when that switch is off, and any call that carries an infrared picture when infrared is off; the body can never switch a capability on (P0)  [US-PLT02-007]
  - Tests first: same
  - Files: `feature_check_service.py`, `liveness_router.py`, `faces_router.py`
  - Acceptance: tests pass; a change is in force on the next call.
  - Completed: 2026-12-08 - `FeatureCheckService`, `FeatureGuard`

- [x] Task 7: Admin routes: `GET` and `PUT /admin/v1/tenants/{id}/features` (Super Administrator changes, both platform roles read; every real change is audited with the old and new values) and `GET /admin/v1/tenants/{id}/allowance` (P0)  [US-PLT02-001, 003, 004]
  - Tests first: `test_tenant_limits_routes.py`
  - Files: `tenants_router.py`, `tenant_composition.py`, `tenant_features_service.py`, `tenant_allowance_service.py`
  - Acceptance: tests pass; a bad name or value is 400 and nothing is written; an offboarded tenant is 409.
  - Completed: 2026-12-08 - three routes

- [x] Task 8: Warning job: `AllowanceWarningPolicy` (80 per cent in whole numbers) and `AllowanceWarningService` raise the flag once a month per active tenant and write an audit entry with that tenant's own figures; an hourly loop runs beside the admin API (P0)  [US-PLT02-008]
  - Tests first: `test_allowance_warning_service.py`, PostgreSQL tests
  - Files: `allowance_warning_policy.py`, `allowance_warning_service.py`, `main.py`
  - Acceptance: tests pass; a second pass in the month warns nobody; a suspended tenant is not warned.
  - Completed: 2026-12-08 - `AllowanceWarningService`

- [x] Task 9: Whole-stack tests on PostgreSQL 16 with the real store: the device role reads only its own limits, switches and usage; the switch upsert; the device role cannot write; the warning once a month (P0)  [PA-01]
  - Tests first: `tests/postgres/test_tenant_limits_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (41)

- [x] Task 10: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3300 passed / 0 skipped / 3 xfailed; PostgreSQL 41; items 166 to 168
