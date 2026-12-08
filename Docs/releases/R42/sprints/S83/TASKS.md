# Tasks R42 / S83 - Unlock, tenant state and limits (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R42 as you recommend" after agreeing the scope: unlock of a locked account, the way back when the only Super Administrator is locked, suspend / reactivate / offboard a tenant, and the Limits page.

- [x] Task 1: Baseline: run every test of S01 to S82 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R41 gate (backend 3059 / Vitest 536 / Playwright 115 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: read and set the two limits of a tenant (P0)  [US-PLT01-004]
  - Tests first: `libs/tenants/repositories/tenant_limits/` (contract, database), the fakes of the onboarding and route tests
  - Files: `contract.py`, `database.py`
  - Acceptance: tests pass; one read, one write; False when the tenant has no limits row.
  - Completed: 2026-12-08 — `get` and `update` added; PostgreSQL gate proves the write

- [x] Task 3: Tenant lifecycle service: detail, change of state (rule: offboarded is final, offboard needs the short code), limits (P0)  [US-PLT01-004]
  - Tests first: `apps/admin_api/routers/tenants/test_tenants_router.py` (class `TestLifecycleRoutes`)
  - Files: `libs/tenants/services/tenant_lifecycle_service.py`
  - Acceptance: tests pass; unknown tenant 404; a step not allowed or an offboarded tenant 409; wrong target, wrong confirmation or a limit out of range 400 and nothing written; one audit entry each, without address.
  - Completed: 2026-12-08 — `TenantLifecycleService` with `TenantStatusPolicy`

- [x] Task 4: Routes: `GET /admin/v1/tenants/{id}`, `POST .../status`, `PUT .../limits` (P0)  [US-PLT01-004]
  - Tests first: same, `tests/api/tenant_app_kit.py`
  - Files: `tenants_router.py`, `tenant_change_schema.py`, `tenant_presenter.py`
  - Acceptance: tests pass; both platform roles read; only the Super Administrator changes (403 for others, checked before the body is read); bodies refuse unknown fields; nothing cached.
  - Completed: 2026-12-08 — three routes with the guard mark; 8 route tests

- [x] Task 5: Unlock by the named approver: service and route `POST /admin/v1/auth/reset-requests/{id}/unlock` (P0)  [US-LGN01-003]
  - Tests first: `apps/admin_api/routers/auth/test_reset_requests_router.py` (class `TestUnlockRoute`)
  - Files: `libs/accounts/services/account_unlock_service.py`, `reset_requests_router.py`
  - Acceptance: tests pass; rule L-D3 on the server; a refusal is 403 and audited; repeating changes nothing and audits once; the unlock does not approve and sends nothing.
  - Completed: 2026-12-08 — `AccountUnlockService`; 4 route tests

- [x] Task 6: Host unlock of a Platform Super Administrator (the way back when the only one is locked, TBD-LGN01-08) (P0)  [US-LGN01-003]
  - Tests first: `libs/accounts/services/test_host_unlock_service.py`
  - Files: `libs/accounts/services/host_unlock_service.py`, `scripts/unlock_super_admin.py`
  - Acceptance: tests pass; only a locked super administrator is unlocked; any other role or an unlocked account is left alone; one audit entry.
  - Completed: 2026-12-08 — `HostUnlockService` and the script; 2 tests; proven on PostgreSQL

- [x] Task 7: Composition: attach the lifecycle service and the unlock service (P0)  [US-PLT01-004, US-LGN01-003]
  - Tests first: the route inventory test builds the full app
  - Files: `tenant_composition.py`, `auth_composition.py`, `libs/tenants/__init__.py`, `libs/accounts/__init__.py`
  - Acceptance: tests pass; the three new tenant routes carry the guard mark.
  - Completed: 2026-12-08 — both built and passed to the routers

- [x] Task 8: Whole-stack journey on PostgreSQL 16: detail, suspend, reactivate, wrong offboard, limits, unlock and host unlock (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (a locked person's session is refused, so a self-unlock is 401)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S83; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3074 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list; the runbook tells how to unlock from the host.
  - Completed: 2026-12-08 — items 133 to 135; runbook step 9
