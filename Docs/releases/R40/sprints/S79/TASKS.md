# Tasks R40 / S79 - Ask for a reset and approve it (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. This release was cut by the owner's instruction "go R40 as you recommend": the recovery path of the sign-in epic. Until now a person who forgot the password or lost the phone had no way back in (the forgot-password link opened a missing page and no route took a request).

- [x] Task 1: Baseline: run every test of S01 to S78 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-08 — baseline copied from S78 closing (2968 / 437 / 95 / PostgreSQL 36)

- [x] Task 2: Reset kinds and states, and rule L-D3 as a policy (who may decide for whom) (P0)  [US-LGN01-011]
  - Tests first: `libs/accounts/enums/test_reset_request_enum.py`, `libs/accounts/policies/test_approver_rule_policy.py` (every pair of roles, tenant match, never for oneself)
  - Files: `backend/libs/accounts/enums/reset_request_enum.py`, `backend/libs/accounts/policies/approver_rule_policy.py`
  - Acceptance: tests pass; only a same-tenant Administrator (for a viewer) and a Platform Super Administrator (for a tenant Administrator or another platform user) may approve.
  - Completed: 2026-12-08 — ResetKind (with its link purpose), ResetState, ApproverRulePolicy (may_manage, approver_kind_for); 9 tests

- [x] Task 3: Table `reset_requests`, model, repository and migration 0018 (P0)  [US-LGN01-010]
  - Tests first: `libs/accounts/repositories/reset_request/test_reset_request_repository.py` (one conditional update each for replace and approve; the in-memory version obeys the same rules)
  - Files: `backend/libs/accounts/models/reset_request_model.py`, `backend/libs/accounts/repositories/reset_request/`, `backend/migrations/versions/0018_reset_requests.py`
  - Acceptance: tests pass; the migration runs up, down and up on PostgreSQL 16; the table holds no link and no address.
  - Completed: 2026-12-08 — model with check constraints, repository (contract, database, in-memory fake), migration 0018 with grants for the platform role; 5 tests; the PostgreSQL gate runs the migration

- [x] Task 4: Reset request service and body schema: same answer for every username, a newer request replaces the older, limited by source (P0)  [US-LGN01-010]
  - Tests first: `libs/accounts/services/test_reset_request_service.py`, `apps/admin_api/schemas/auth/test_reset_request_schema.py`
  - Files: `backend/libs/accounts/services/reset_request_service.py`, `backend/apps/admin_api/schemas/auth/reset_request_schema.py`
  - Acceptance: tests pass; known and unknown names answer the same; a locked person may ask; an invited one may not; five a minute from one source, then 429; nothing is sent to the person.
  - Completed: 2026-12-08 — ResetRequestService (the audit entry only for a real account) and ResetRequestSchema; 7 + 11 tests

- [x] Task 5: Approval service, its refusals and the audit entry for a refused approval (P0)  [US-LGN01-011]
  - Tests first: `libs/accounts/services/test_reset_approval_service.py`, `libs/accounts/errors/test_reset_errors.py`, the audit service test
  - Files: `backend/libs/accounts/services/reset_approval_service.py`, `backend/libs/accounts/errors/`, `backend/libs/accounts/services/auth_audit_service.py`
  - Acceptance: tests pass; one unit of work (approval, link and mail stand or fall together); a refusal (another tenant, support, viewer, oneself) is 403 and is audited; a decided or older-than-7-days request is 409; an unknown one 404; mail down is 503 with nothing kept.
  - Completed: 2026-12-08 — ResetApprovalService, AlreadyDecidedException (409), ResetRequestNotFoundException (404), `reset_refused` audit event; 9 + 1 + 1 tests

- [x] Task 6: Routes: `POST /admin/v1/auth/reset-requests` (public) and `POST .../{request_id}/approve` (session, Idempotency-Key) (P0)  [US-LGN01-010, US-LGN01-011]
  - Tests first: `apps/admin_api/routers/auth/test_reset_requests_router.py`, `apps/admin_api/schemas/auth/test_approve_reset_schema.py`, `tests/api/reset_app_kit.py`
  - Files: `backend/apps/admin_api/routers/auth/reset_requests_router.py`, `backend/apps/admin_api/schemas/auth/approve_reset_schema.py`
  - Acceptance: tests pass; 202 for every username; 429 past the limit; 401 without a session; 403 for anyone but the named approver; a double send with one key gives one link; 400 for a bad key or id; 503 with mail down; nothing cached by a browser.
  - Completed: 2026-12-08 — router, schema and a kit on memory stores; 12 + 8 tests

- [x] Task 7: Mail of the approved reset and the composition (P0)  [US-LGN01-011, US-LGN01-012]
  - Tests first: the route tests (mail sent to the account address only; mail down undoes the approval); the route inventory test builds the full app
  - Files: `backend/apps/admin_api/composition/mail_composition.py`, `auth_composition.py`, `libs/accounts/__init__.py`
  - Acceptance: tests pass; the link goes only to the address on the account; the mail wording follows the kind (password, app, both); no address or link in any log.
  - Completed: 2026-12-08 — `approved_reset_sender`, `AuthComposition` attaches both routes (the approve route carries the guard mark; the request route was already on the written public list)

- [x] Task 8: Whole-stack recovery journey on PostgreSQL 16 (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`: ask for both, same answer for an unknown name, the person cannot approve their own request, mail down leaves the request open, approve (double send, one link), use the link, the old password and the old app stop, the link cannot be used twice
  - Files: same
  - Acceptance: passes on PostgreSQL 16.
  - Completed: 2026-12-08 — passes (see summary); it found and fixed one defect: an app-reset or combined-reset link was never used up, so it could be opened again after the reset was done (`MfaEnrolmentService.register` now uses it up; 3 unit tests)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S79, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3034 passed / 0 skipped / 3 xfailed; Vitest 437 and Playwright 95 unchanged (no screen changed); PostgreSQL 37

- [x] Task 10: Change list, runbook and release note for the back-end half (P1)  [none]
  - Tests first: none
  - Files: `Docs/modules/SEC/lld/EPIC-SEC-01/LLD-CHANGE-LIST-R1-S01.md`, `Docs/runbook/RUN-LOCAL.md`
  - Acceptance: every change since the LLD is on the list; the runbook tells how to approve by hand and how to try mail locally.
  - Completed: 2026-12-08 — items 126 to 128; runbook step 8
