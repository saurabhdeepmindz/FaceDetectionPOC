# Tasks R44 / S87 - Sign-in refused for a closed tenant, disable and enable (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R44 as you recommend": refuse sign-in and every request for a suspended or offboarded tenant, and let an administrator disable or enable an account.

- [x] Task 1: Baseline: run every test of S01 to S86 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R43 gate (backend 3084 / Vitest 634 / Playwright 131 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Sign-in step one refuses a right password of a suspended or offboarded tenant, or of a disabled account (P0)  [US-LGN01-001]
  - Tests first: `libs/accounts/services/test_login_flow_service.py` (classes `TestClosedTenant`, `TestDisabledAccount`)
  - Files: `login_flow_service.py`
  - Acceptance: tests pass; the answer is the one of a locked account (attempts left 0, no reason in the body); a wrong password still looks like any wrong password; platform people are not asked.
  - Completed: 2026-12-08 — `closed_reason`; the reason (`tenant_closed`, `account_disabled`) goes to the audit only

- [x] Task 3: Sign-in step two refuses the same people (state changed between the steps) (P0)  [US-LGN01-002]
  - Tests first: `libs/accounts/services/test_code_step_service.py`
  - Files: `code_step_service.py`
  - Acceptance: tests pass; no session is made; one refused entry in the audit.
  - Completed: 2026-12-08 — same check in `CodeStepService`

- [x] Task 4: Every request refuses a person of a closed tenant, even with a live session (P0)  [US-SEC01-001]
  - Tests first: `libs/access/services/test_session_authentication_service.py` (class `TestClosedTenant`)
  - Files: `session_authentication_service.py`
  - Acceptance: tests pass; a platform person is not asked; the same 401 as any unusable account.
  - Completed: 2026-12-08 — optional `tenant_open` check, asked for people of a tenant only

- [x] Task 5: Wire the tenant state into sign-in and session authentication (P0)  [US-PLT01-004]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: `auth_composition.py`
  - Acceptance: an unknown tenant counts as closed; only `active` is open.
  - Completed: 2026-12-08 — `DatabaseTenantStatus` behind one `tenant_open` function

- [x] Task 6: Disable and enable one account (rule L-D3): state `disabled`, sessions end, audited once (P0)  [US-LGN01-003]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py` (class `TestDisableAndEnable`)
  - Files: `account_status_service.py`, `UserRepository.set_status`, `AccountState.DISABLED`, `AuthEvent.DISABLED / ENABLED`, `auth_audit_service.py`
  - Acceptance: tests pass; enabling returns active (or invited when no password was ever set) with a clean failure count; repeating changes and audits nothing.
  - Completed: 2026-12-08 — `AccountStatusService`

- [x] Task 7: Routes: `POST /admin/v1/users/{id}/disable` and `/enable` (P0)  [US-LGN01-003]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py`
  - Files: `users_router.py`, `auth_composition.py`
  - Acceptance: tests pass; 403 audited for anyone not named, 404 for an unknown account, 401 without a session, nothing cached; the list shows the new state.
  - Completed: 2026-12-08 — two routes on the users router

- [x] Task 8: Whole-stack journey on PostgreSQL 16: sign-in refused while suspended, disable ends the session, enable does not bring it back (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S87; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3103 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 140 to 142
