# Tasks R45 / S89 - Invite an account and change a role (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R45 as you recommend": invite a new account and change a role from the user lists.

- [x] Task 1: Baseline: run every test of S01 to S88 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R44 gate (backend 3103 / Vitest 650 / Playwright 133 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Request bodies of the invite and the role change (strict, address and role checked) (P0)  [US-TEN09-002]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py` (`TestInvite`, bad body)
  - Files: `apps/admin_api/schemas/users/user_change_schema.py`
  - Acceptance: tests pass; an unknown field, a number as address, a space in the address or a missing role is refused.
  - Completed: 2026-12-08 — `InviteSchema`, `RoleChangeSchema` on `StrictRequestModel`

- [x] Task 3: Invite service: make the account, issue the one-time link and send it in one unit of work (rule: tenant Administrator invites a Tenant Viewer into their tenant; Super Administrator invites Support or Super Administrator) (P0)  [US-TEN09-002, US-PLT04-002]
  - Tests first: `TestInvite`
  - Files: `libs/accounts/services/account_invite_service.py`
  - Acceptance: tests pass; address lower-cased; a role not allowed is 403 and audited; an address in use is 409; mail that does not go is 503 and no account or link is kept.
  - Completed: 2026-12-08 — `AccountInviteService`

- [x] Task 4: Role service: change a role inside the person's own side, end their sessions, audit old and new role (P0)  [US-PLT04-005, US-TEN09-002]
  - Tests first: `TestRoleChange`
  - Files: `libs/accounts/services/account_role_service.py`
  - Acceptance: tests pass; rule L-D3; a tenant account never becomes a platform account and the other way round; the same role again changes and audits nothing.
  - Completed: 2026-12-08 — `AccountRoleService`

- [x] Task 5: Audit events: `INVITED` and `ROLE_CHANGED`, never the link (P1)  [US-TEN09-002]
  - Tests first: `test_auth_event_enum.py`
  - Files: `auth_event_enum.py`, `auth_audit_service.py`
  - Acceptance: tests pass; the entry holds role names only.
  - Completed: 2026-12-08 — two events, two audit methods

- [x] Task 6: Routes: `POST /admin/v1/users` (201) and `POST /admin/v1/users/{id}/role` (P0)  [US-TEN09-002]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py`
  - Files: `users_router.py`, `auth_composition.py`
  - Acceptance: tests pass; signed-in guard; nothing cached; 401, 403, 404, 409, 503 as documented.
  - Completed: 2026-12-08 — two routes, wired with the mail sender of the mail composition

- [x] Task 7: In-memory store and test kit for the new calls (P1)  [US-TEN09-002]
  - Tests first: none (helpers)
  - Files: `memory_account_stores.py`, `tests/api/reset_app_kit.py`
  - Acceptance: the kit invites, changes roles and undoes a failed invite.
  - Completed: 2026-12-08 — `create` on the in-memory store; kit methods `invite`, `set_role`

- [x] Task 8: Whole-stack journey on PostgreSQL 16: invite, mail, duplicate, mail down keeps nothing, role change, cross-side refusal, audit (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S89; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3113 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 144 to 146
