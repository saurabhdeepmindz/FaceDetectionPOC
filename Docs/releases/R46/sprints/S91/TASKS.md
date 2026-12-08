# Tasks R46 / S91 - Send an invitation again, cancel it (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R46 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S90 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R45 gate (backend 3113 / Vitest 674 / Playwright 136 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Repository: remove an account that is still only invited, with its links (`delete_invited`) (P0)  [US-TEN09-004]
  - Tests first: `TestInvitation` (cancel)
  - Files: `user/contract.py`, `user/database.py`, `memory_account_stores.py`
  - Acceptance: tests pass; a person who has signed in is never removed; the links go first because they point at the account.
  - Completed: 2026-12-08 — proven on PostgreSQL

- [x] Task 3: Invitation service: send again (new link, earlier link stops, mail, 503 keeps the old link) (P0)  [US-TEN09-003, US-PLT04-003]
  - Tests first: `TestInvitation` (send again)
  - Files: `libs/accounts/services/account_invitation_service.py`
  - Acceptance: tests pass; rule L-D3; a person who has signed in is 409; a tenant Administrator may be sent again by a Super Administrator.
  - Completed: 2026-12-08 — `AccountInvitationService.resend`

- [x] Task 4: Invitation service: cancel (the unused account is removed; not for a tenant Administrator) (P0)  [US-TEN09-004]
  - Tests first: `TestInvitation` (cancel)
  - Files: same
  - Acceptance: tests pass; 409 for a person who has signed in and for a tenant Administrator (the tenant would be left with nobody); audited once.
  - Completed: 2026-12-08 — `AccountInvitationService.cancel`

- [x] Task 5: Audit events: `INVITE_RESENT` and `INVITE_CANCELLED` (P1)  [US-TEN09-003]
  - Tests first: `test_auth_event_enum.py`
  - Files: `auth_event_enum.py`, `auth_audit_service.py`
  - Acceptance: tests pass; ids only, never the link.
  - Completed: 2026-12-08 — two events, two audit methods

- [x] Task 6: Routes: `POST /admin/v1/users/{id}/invitation/resend` and `/cancel` (P0)  [US-TEN09-003]
  - Tests first: `apps/admin_api/routers/users/test_users_router.py`
  - Files: `users_router.py`, `auth_composition.py`
  - Acceptance: tests pass; 401, 403 (audited), 404, 409, 503 as documented; nothing cached.
  - Completed: 2026-12-08 — two routes on the users router

- [x] Task 7: Test kit: audit methods and the invitation call (P1)  [US-TEN09-003]
  - Tests first: none (helpers)
  - Files: `tests/api/reset_app_kit.py`
  - Acceptance: the kit calls both routes.
  - Completed: 2026-12-08 — kit method `invitation`

- [x] Task 8: Whole-stack journey on PostgreSQL 16: send again, mail down, cancel, refusals, audit (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S91; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3121 passed / 0 skipped / 3 xfailed; PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list.
  - Completed: 2026-12-08 — items 148 to 150
