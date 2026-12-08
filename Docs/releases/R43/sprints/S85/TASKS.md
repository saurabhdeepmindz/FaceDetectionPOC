# Tasks R43 / S85 - User list, unlock from it, sessions end on suspend (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R43 as you recommend": the user list with Unlock, and ending the open console sessions when a tenant is suspended or offboarded.

- [x] Task 1: Baseline: run every test of S01 to S84 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R42 gate (backend 3074 / Vitest 594 / Playwright 126 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: list accounts by role and tenant (`list_scope`) (P0)  [US-LGN01-003]
  - Tests first: `libs/accounts/services/test_user_list_service.py` (the in-memory store obeys the same rules)
  - Files: `contract.py`, `database.py` of the user repository, `memory_account_stores.py`
  - Acceptance: tests pass; narrowed by role, by tenant when given, oldest first, limited.
  - Completed: 2026-12-08 — `list_scope` in the contract, the database repository and the in-memory store; proven on PostgreSQL

- [x] Task 3: User list service: the accounts the signed-in person may manage (rule L-D3) (P0)  [US-LGN01-003]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py` (class `TestListUsers`)
  - Files: `libs/accounts/services/user_list_service.py`
  - Acceptance: tests pass; a tenant Administrator sees the viewers of their tenant; a Super Administrator sees tenant Administrators and platform users but not themselves; support and viewers see nobody; no address, no hash.
  - Completed: 2026-12-08 — `UserListService`, cut by the query and again by `ApproverRulePolicy`

- [x] Task 4: Unlock by account id (from the list), same rule, refusals and audit (P0)  [US-LGN01-003]
  - Tests first: `TestUnlockUser`
  - Files: `account_unlock_service.py`, `user_not_found_exception.py`
  - Acceptance: tests pass; 403 audited for anyone not named, 404 for an unknown account, repeating audits once.
  - Completed: 2026-12-08 — `unlock_user` shares one code path with the unlock by request

- [x] Task 5: Routes: `GET /admin/v1/users` and `POST /admin/v1/users/{id}/unlock` (P0)  [US-LGN01-003]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py`
  - Files: `users_router.py`, `auth_composition.py`
  - Acceptance: tests pass; signed-in guard with the guard mark; nothing cached.
  - Completed: 2026-12-08 — new router, 7 route tests

- [x] Task 6: Defect fix: the reset list marked nobody as locked (the lock is the time, the status stays active) (P0)  [US-LGN01-011]
  - Tests first: `libs/accounts/services/test_reset_list_service.py` (class `TestLockedMark`)
  - Files: `reset_list_service.py`
  - Acceptance: a person with a lock time is listed as locked.
  - Completed: 2026-12-08 — found while building the user list; the R41 list tested only the status value

- [x] Task 7: Suspend and offboard end the console sessions of the tenant's accounts (P0)  [US-PLT01-004]
  - Tests first: `apps/admin_api/routers/tenants/test_tenants_router.py`
  - Files: `admin_session` repository, `tenant_lifecycle_service.py`, `tenant_composition.py`
  - Acceptance: tests pass; ended in the same unit of work as the state change, counted in the audit; a reactivation or a refused change ends nothing.
  - Completed: 2026-12-08 — `end_all_for_tenant`; PostgreSQL proves the tenant administrator's session answers 401 after a suspend

- [x] Task 8: Whole-stack journey on PostgreSQL 16: the user list, unlock from it, sessions ended by a suspend (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S85; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3084 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 136 to 138
