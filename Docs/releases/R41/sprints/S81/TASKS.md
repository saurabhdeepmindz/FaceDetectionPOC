# Tasks R41 / S81 - The approver's list and the tenant list (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. This release was cut by the owner's instruction "go R41 as you recommend": the first user pages. The approver gets a list of open reset requests and a button instead of calling a route by hand; the platform roles get the tenant list.

- [x] Task 1: Baseline: run every test of S01 to S80 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-08 — baseline copied from S80 closing and R40 release gate (backend 3034 / Vitest 464 / Playwright 104 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: list the open reset requests (not older than 7 days, newest first, limited) (P0)  [US-LGN01-011]
  - Tests first: `libs/accounts/repositories/reset_request/test_reset_request_repository.py`
  - Files: `contract.py`, `database.py`, `fakes.py` of the reset request repository
  - Acceptance: tests pass; the in-memory version obeys the same rules; one query with a limit.
  - Completed: 2026-12-08 — `list_pending(not_before, limit)` in the contract, the database repository and the fake; tests added

- [x] Task 3: Reset list service: the open requests the signed-in person may approve (rule L-D3) (P0)  [US-LGN01-011]
  - Tests first: `libs/accounts/services/test_reset_list_service.py`
  - Files: `libs/accounts/services/reset_list_service.py`, `libs/accounts/__init__.py`
  - Acceptance: tests pass; a same-tenant Administrator sees only viewer requests of the tenant; a Platform Super Administrator sees tenant Administrator and platform-user requests; support, viewers and the person themselves see nothing; each item shows no address and no link.
  - Completed: 2026-12-08 — `ResetListService` (scan 300, show 100) cut by `ApproverRulePolicy`

- [x] Task 4: Route: `GET /admin/v1/auth/reset-requests` (session) (P0)  [US-LGN01-011]
  - Tests first: `apps/admin_api/routers/auth/test_reset_requests_router.py` (class `TestListRoute`), `tests/api/reset_app_kit.py`
  - Files: `reset_requests_router.py`
  - Acceptance: tests pass; 401 without a session; the body is `{items: [...]}`; nothing cached by a browser.
  - Completed: 2026-12-08 — route with the signed-in guard; 3 tests

- [x] Task 5: Tenant list service: search, status filter and page (read side of PLT-04) (P0)  [US-PLT01-007]
  - Tests first: `libs/tenants/services/test_tenant_list_service.py`
  - Files: `libs/tenants/services/tenant_list_service.py`, `libs/tenants/__init__.py`
  - Acceptance: tests pass; a bad filter (long or odd search, unknown status, bad offset) is 400; an answer is `(rows, total)`.
  - Completed: 2026-12-08 — `TenantListService` with its checks

- [x] Task 6: Route: `GET /admin/v1/tenants` (platform roles; q, status, offset, limit) (P0)  [US-PLT01-007]
  - Tests first: `apps/admin_api/routers/tenants/test_tenants_router.py` (class `TestListRoute`), `tests/api/tenant_app_kit.py`
  - Files: `tenants_router.py`
  - Acceptance: tests pass; 403 for tenant roles; the page size goes through the request limit service (default 25); the body is `{items, total, offset, limit}`; nothing cached.
  - Completed: 2026-12-08 — `platform_reader` guard with the guard mark; contract aligned to the frontend client (`q`, `offset`); 4 tests

- [x] Task 7: Composition: attach both list routes; keep the console page lists in step (P0)  [US-LGN01-011, US-PLT01-007]
  - Tests first: the route inventory test; `config/test_console_routes.py`
  - Files: `auth_composition.py`, `tenant_composition.py`, `config/console_routes.py`
  - Acceptance: tests pass; `/reset-requests` is a page of the Platform Super Administrator and the Tenant Administrator, not of support or a viewer.
  - Completed: 2026-12-08 — both services built and passed to the routers; `SUPPORT_PAGES` separates support from the super administrator

- [x] Task 8: Whole-stack journey on PostgreSQL 16: the approver's list, the tenant list and their refusals (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — list as the root (sees the request), as the person themselves (empty), tenant list as root, as a tenant administrator (403), bad status (400)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S81, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3059 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `Docs/modules/SEC/lld/EPIC-SEC-01/LLD-CHANGE-LIST-R1-S01.md`, `Docs/runbook/RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list; the runbook tells how to approve from the page.
  - Completed: 2026-12-08 — items 130 to 132; runbook step 8 updated
