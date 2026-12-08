# Sub-tasks US-LGN01-011 Named approver approves a reset and the one-time link is sent (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-011 Named approver approves a reset and the one-time link is sent (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S5), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 6 |
| Criteria | 2 (2 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-011-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-011-01 | AC-SEC-LGN-01-10 | Given a reset request, when someone approves it, then only the approver named by rule L-D3 for that user is accepted (same tenant Administrator, Platform Super Administrator, another Super Administrator); any other user, including an Administrator of another tenant, is refused on the server and the refusal is logged. | TC-LGN01-011-S01 (S) | `test_ac_sec_lgn_01_10` in `backend/tests/security/test_sign_in_controls.py`; also: `test_named_approver_ok`, `test_other_tenant_admin_403_and_logged`, `test_support_and_viewer_403`, `test_unknown_request_404` | `ST-LGN01-011-BE-01`, `ST-LGN01-011-BE-03`, `ST-LGN01-011-BE-04`, `ST-LGN01-011-BE-06` (test pack) |
| AC-US-LGN01-011-02 | AC-SEC-LGN-01-11 | Given an approval sent twice (double click or retry), when the second arrives, then it has no second effect and only one link is created. | TC-LGN01-011-S02 (S) | `test_ac_sec_lgn_01_11` in `backend/tests/security/test_sign_in_controls.py`; also: `test_double_send_one_link`, `test_replaced_request_409`, `test_mail_down_503_request_stays_open`, `test_rollback_link_and_state` | `ST-LGN01-011-BE-01`, `ST-LGN01-011-BE-02`, `ST-LGN01-011-BE-05`, `ST-LGN01-011-BE-06` (test pack) |

This story has no non-security criterion, so there are no J, P or E cases; the S case of each criterion is the test.

The test-pack card of this story is `ST-LGN01-011-BE-06`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `TenantScopeService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `IdempotencyGuard` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `UnitOfWork` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-003: `ST-LGN01-003-BE-03`, `ST-LGN01-003-BE-09` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-007: `ST-LGN01-007-BE-03` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-008: `ST-LGN01-008-BE-10` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-010: `ST-LGN01-010-BE-04` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-012: `ST-LGN01-012-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| Unlock and Approve actions of the user lists | EPIC-PLT-04, EPIC-TEN-09 | `ApproverClient` calls C-LGN01-03 and C-LGN01-11 directly (LLD 8.1) |
| E-mail service INT-04 behind `MailSenderPort` (DR-04) | Host e-mail service via EPIC-SEC-01 outside-call client | Local file adapter in tests and development, refused in the production profile |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-011-BE-06` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-011-BE-04` | Unit test of the card; TC-LGN01-011-S01 | already_decided_exception.py |
| 2 | `ST-LGN01-011-BE-02` | Unit test of the card; TC-LGN01-011-S02 | ApproveResetSchema.validate_request_id ... |
| 3 | `ST-LGN01-011-BE-03` | Unit test of the card; TC-LGN01-011-S01 | ResetApprovalService.approve ... |
| 4 | `ST-LGN01-011-BE-05` | Unit test of the card; TC-LGN01-011-S02 | IdempotencyGuard.run_once |
| 5 | `ST-LGN01-011-BE-01` | Unit test of the card; TC-LGN01-011-S01, TC-LGN01-011-S02 | reset_requests_router.approve_reset |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-011-BE-01 reset_requests_router.approve_reset

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/auth/reset_requests_router.py` : Extend (same file) |
| Classes and methods | reset_requests_router: approve_reset |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-011-BE-02 (ApproveResetSchema); ST-LGN01-011-BE-03 (ResetApprovalService); ST-LGN01-011-BE-05 (Reuse IdempotencyGuard (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_reset_requests_router.py` (G7); test cases it helps pass: TC-LGN01-011-S01, TC-LGN01-011-S02; the API or journey cases are in the test-pack card ST-LGN01-011-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-011-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: request_id is a UUID, refused by the shared identifier pipe when malformed; the route is added to the hostile-input sweep and to the company-scope manifest (test_unknown_request_404, test_other_tenant_admin_403_and_logged). Not applicable: rollback, date rule, form. |

### ST-LGN01-011-BE-02 ApproveResetSchema.validate_request_id ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/approve_reset_schema.py` : New |
| Classes and methods | ApproveResetSchema: validate_request_id, validate_idempotency_key |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S5, 'Steps: ResetApprovalService.approve (US-LGN01-011)'):<br>1. Check the identifier format and load the request inside the caller's tenant scope.<br>3. Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-LGN-01-11). |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_approve_reset_schema.py` (G7); test cases it helps pass: TC-LGN01-011-S02; the API or journey cases are in the test-pack card ST-LGN01-011-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: ResetApprovalService.approve (US-LGN01-011)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: validate_request_id uses the shared identifier pipe, UUID format only. Not applicable: rollback, date rule, form. |

### ST-LGN01-011-BE-03 ResetApprovalService.approve ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/accounts/services/reset_approval_service.py` : New<br>**Register DR-07:** EPIC-LGN-01 owns approve and approve_direct and the open-request read; self-approval is refused by the server. LLD (point D5) says approve_direct is not built now. |
| Classes and methods | ResetApprovalService: approve, require_approver, send_link_mail; ResetApprovalService also gets approve_direct (a tenant administrator re-registering a user) and refuses self-approval on the server |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Also (register): ResetApprovalService also gets approve_direct (a tenant administrator re-registering a user) and refuses self-approval on the server.<br>Steps (LLD S5, 'Steps: ResetApprovalService.approve (US-LGN01-011)'), all of them:<br>1. Check the identifier format and load the request inside the caller's tenant scope.<br>2. Check the caller against rule L-D3 for the request's user; refuse and log otherwise (control step for AC-SEC-LGN-01-10).<br>3. Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-LGN-01-11).<br>4. In one unit of work create the link, mark the request approved and store the key.<br>5. After the commit send the e-mail through the shared sender; a mail failure leaves the request open and gives the standard 503.<br>6. Write the audit entry; the approver never sees the link. |
| Depends on | ST-LGN01-011-BE-02 (ApproveResetSchema); ST-LGN01-003-BE-09 (Reuse TenantScopeService (EPIC-SEC-01)); ST-LGN01-010-BE-04 (ResetRequestRepository); ST-LGN01-003-BE-03 (ApproverRulePolicy); ST-LGN01-011-BE-05 (Reuse IdempotencyGuard (EPIC-SEC-01)); ST-LGN01-008-BE-10 (Reuse UnitOfWork (EPIC-SEC-01)); ST-LGN01-007-BE-03 (CredentialLinkService); ST-LGN01-012-BE-01 (InvitationMailService); ST-LGN01-006-BE-01 (AuthAuditService); ST-LGN01-011-BE-04 (already_decided_exception.py); platform: Reuse RolePermissionPolicy and TenantScopeService (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_reset_approval_service.py` (G7); test cases it helps pass: TC-LGN01-011-S01; the API or journey cases are in the test-pack card ST-LGN01-011-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: ResetApprovalService.approve (US-LGN01-011)' |
| OWASP | A01 · AC-SEC-LGN-01-10 · Only the approver named by rule L-D3 may approve a reset; any other user, including an Administrator of another tenant, is refused on the server and the refusal is logged |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-011-S01 of `AC-SEC-LGN-01-10` passes, and `@owasp A01 AC-SEC-LGN-01-10` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: link, request state and idempotency key are one unit of work; test_rollback_link_and_state. Identifiers in the path: request_id is a UUID, refused by the shared identifier pipe. Not applicable: date rule, form. |

### ST-LGN01-011-BE-04 already_decided_exception.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/already_decided_exception.py` : New |
| Classes and methods | AlreadyDecidedException (409 CONFLICT) |
| What to do | Write the exception class named, carrying its HTTP status and reason code. It holds one plain message and no internal detail.<br>Rules from the LLD: 409 CONFLICT (DR-16). |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_already_decided_exception.py` (G7); test cases it helps pass: TC-LGN01-011-S01; the API or journey cases are in the test-pack card ST-LGN01-011-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-011-BE-04 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-011-BE-05 IdempotencyGuard.run_once

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/idempotency_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | IdempotencyGuard: run_once (Idempotency-Key header; same key returns the first result) |
| What to do | Do not rebuild `IdempotencyGuard`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S5, 'Steps: ResetApprovalService.approve (US-LGN01-011)'):<br>3. Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-LGN-01-11).<br>Rules from the LLD: Idempotency-Key header; same key returns the first result. |
| Depends on | ST-LGN01-011-BE-04 (already_decided_exception.py); Reuse IdempotencyGuard (EPIC-SEC-01), or its fake in tests/ until it exists; platform: Reuse IdempotencyGuard (EPIC-SEC-01) |
| Test first | Write first: the call test in `backend/libs/common/services/test_idempotency_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-011-S02; the API or journey cases are in the test-pack card ST-LGN01-011-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: ResetApprovalService.approve (US-LGN01-011)' |
| OWASP | A04 · AC-SEC-LGN-01-11 · An approval sent twice (double click or retry) has no second effect and only one link is made |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-011-S02 of `AC-SEC-LGN-01-11` passes, and `@owasp A04 AC-SEC-LGN-01-11` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-011-BE-06 test_reset_approve_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_reset_approve_api.py` : New |
| Classes and methods | test_named_approver_ok, test_other_tenant_admin_403_and_logged, test_support_and_viewer_403, test_double_send_one_link, test_replaced_request_409, test_unknown_request_404, test_mail_down_503_request_stays_open, test_rollback_link_and_state |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_named_approver_ok`; `test_other_tenant_admin_403_and_logged`; `test_support_and_viewer_403`; `test_double_send_one_link`; `test_replaced_request_409`; `test_unknown_request_404`; `test_mail_down_503_request_stays_open`; `test_rollback_link_and_state`.<br>Security tests: S01 (`test_ac_sec_lgn_01_10`), S02 (`test_ac_sec_lgn_01_11`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_reset_approve_api.py`: TC-LGN01-011-S01, TC-LGN01-011-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, file table row ST-LGN01-011-BE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-011-BE-01` | AC-SEC-LGN-01-10, AC-SEC-LGN-01-11 | TC-LGN01-011-S01, TC-LGN01-011-S02 | `backend/apps/admin_api/routers/auth/reset_requests_router.py` | LLD S5 |
| `ST-LGN01-011-BE-02` | AC-SEC-LGN-01-11 | TC-LGN01-011-S02 | `backend/apps/admin_api/schemas/auth/approve_reset_schema.py` | LLD S5 |
| `ST-LGN01-011-BE-03` | AC-SEC-LGN-01-10 | TC-LGN01-011-S01 | `backend/libs/accounts/services/reset_approval_service.py` | LLD S5 |
| `ST-LGN01-011-BE-04` | AC-SEC-LGN-01-10 | TC-LGN01-011-S01 | `backend/libs/accounts/errors/already_decided_exception.py` | LLD S5 |
| `ST-LGN01-011-BE-05` | AC-SEC-LGN-01-11 | TC-LGN01-011-S02 | `backend/libs/common/services/idempotency_service.py` | LLD S5 |
| `ST-LGN01-011-BE-06` | all | all | `backend/tests/api/test_reset_approve_api.py` | LLD S5 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-LGN01-06: Where the Approve action lives | {blue}C-LGN01-11 and the list reader built here; chain tests call it directly{/blue} | Open |
| 2 | DR-07: approve_direct (tenant administrator re-registering a user) is owned here; the LLD (D5) says not now. No card id is reserved for it. | {blue}Built inside ST-LGN01-011-BE-03; add a reserved id in LLD v0.2 if the card grows past 30 lines per method{/blue} | Open |
| 3 | DR-16: 409 reason code is CONFLICT in Annex D.5; LLD now says 409 CONFLICT. | {blue}Use CONFLICT; keep ALREADY_DECIDED as the exception class name{/blue} | Decided (DR-16) |
| 4 | `ST-LGN01-011-BE-03`: register DR-07 applied; (point D5) says approve_direct is not built now. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
