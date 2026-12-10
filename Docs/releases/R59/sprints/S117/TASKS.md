# Tasks R59 / S117 - Remove an administrator, the action log, second-factor reset (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R59 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S116 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = R58 gate (backend 3470 / Vitest 1130 / Playwright 230 + 2 known + 1 skipped / PostgreSQL 51)

- [x] Task 2: A removed account is kept but unknown to every read and sign-in; the last-active-Super-Administrator count locks the rows (P0)  [US-PLT04-006]
  - Tests first: PostgreSQL test
  - Files: `user/contract.py`, `database.py`, `admin_user/database.py`
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - status `removed`, `count_other_active_super_admins`

- [x] Task 3: Remove: rule L-D3, platform accounts only, never oneself, the last active Super Administrator refused 409, sessions ended, one audit row; all in one unit of work (P0)  [US-PLT04-006]
  - Tests first: `test_users_removal_router.py`
  - Files: `account_remove_service.py`, `last_super_admin_exception.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `AccountRemoveService`

- [x] Task 4: Route `DELETE /admin/v1/users/{id}` (204), no-store (P0)  [US-PLT04-006]
  - Tests first: same
  - Files: `users_router.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - route

- [x] Task 5: Second-factor reset: rule L-D3, sessions end, link mailed, mail failure undoes it; nothing to reset is 409 (P0)  [US-TEN09-005]
  - Tests first: same
  - Files: `account_mfa_reset_service.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `AccountMfaResetService`

- [x] Task 6: Route `POST /admin/v1/users/{id}/reset-mfa`; audit rows `removed` and `mfa_reset` (P0)  [US-TEN09-005, US-PLT04-007]
  - Tests first: same
  - Files: `users_router.py`, `auth_audit_service.py`, `auth_event_enum.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - route and audit events

- [x] Task 7: Action log of platform administrators: read repository, service (period, paging, names shortened) and route `GET /admin/v1/platform-audit` for the Super Administrator (P0)  [US-PLT04-007]
  - Tests first: `test_platform_audit_read_service.py`, `test_platform_audit_router.py`
  - Files: `platform_audit_read/*`, `platform_audit_read_service.py`, `platform_audit_router.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - action log read

- [x] Task 8: View-only Support reads the user list with `read_only: true`; every change by Support is 403 (P0)  [US-PLT04-014]
  - Tests first: `test_users_router.py`
  - Files: `user_list_service.py`, `users_router.py`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - read-only list

- [x] Task 9: Whole-stack tests on PostgreSQL 16: removal, the last-administrator rule, two removals at the same moment, the action log (P0)  [US-PLT04-006, 007]
  - Tests first: `tests/postgres/test_people_on_postgres.py` (5 new)
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 - passes (56)

- [x] Task 10: Gates, regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: all gates pass; earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: backend 3505 passed / 0 skipped / 3 xfailed; PostgreSQL 56; items 187 to 189
