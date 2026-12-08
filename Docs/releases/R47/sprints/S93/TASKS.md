# Tasks R47 / S93 - API keys console (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R47 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S92 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R46 gate (backend 3121 / Vitest 688 / Playwright 138 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: list the keys of one tenant, newest first (`list_for_tenant`) (P0)  [US-TEN05-001]
  - Tests first: `apps/admin_api/routers/keys/test_keys_router.py`
  - Files: `api_key/contract.py`, `api_key/database.py`, `memory_key_repository.py`
  - Acceptance: tests pass; only the tenant's own rows; no hash leaves the service.
  - Completed: 2026-12-08 — proven on PostgreSQL

- [x] Task 3: Console service: list, make and revoke for a tenant Administrator only (`KeyConsoleService`) (P0)  [US-TEN05-001, US-TEN05-002, US-TEN05-003]
  - Tests first: same
  - Files: `libs/api_keys/services/key_console_service.py`, `libs/api_keys/__init__.py`
  - Acceptance: tests pass; a viewer, a platform person and a person with no tenant are refused; scopes limited to enrol and recognise; label checked.
  - Completed: 2026-12-08 — `KeyConsoleService`

- [x] Task 4: Schema: `KeyCreateSchema` (label 1 to 100, 1 to 10 scopes, no other field) (P0)  [US-TEN05-002]
  - Tests first: same
  - Files: `apps/admin_api/schemas/keys/key_create_schema.py`
  - Acceptance: tests pass; an unknown field such as a tenant id is refused.
  - Completed: 2026-12-08 — strict request model

- [x] Task 5: Routes: `GET /admin/v1/keys`, `POST /admin/v1/keys` (201), `POST /admin/v1/keys/{key_id}/revoke` (P0)  [US-TEN05-001, US-TEN05-002, US-TEN05-003]
  - Tests first: same (8 route tests)
  - Files: `apps/admin_api/routers/keys/keys_router.py`
  - Acceptance: tests pass; nothing cached; the whole key only in the create answer; another tenant's key and an unknown key give the same 403; a second revoke is 409.
  - Completed: 2026-12-08 — three routes

- [x] Task 6: Composition: build the key console on the platform pool and share the cache with the sign-in side (P0)  [US-TEN05-003]
  - Tests first: `test_admin_api_main`
  - Files: `keys_composition.py`, `auth_composition.py` (`cache`), `main.py`
  - Acceptance: tests pass; a revoke drops the key from the same cache the device nodes read.
  - Completed: 2026-12-08 — `KeysComposition`

- [x] Task 7: Migration 0019: the platform role may INSERT and UPDATE `api_keys` (no DELETE) (P0)  [US-TEN05-002]
  - Tests first: PostgreSQL gate
  - Files: `migrations/versions/0019_api_keys_console_grants.py`
  - Acceptance: applies and reverses on PostgreSQL 16.
  - Completed: 2026-12-08 — grant and revoke

- [x] Task 8: Whole-stack journey on PostgreSQL 16: make, list, revoke, repeat revoke, platform refused, audit, no raw key stored (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S93; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3129 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 151 to 153
