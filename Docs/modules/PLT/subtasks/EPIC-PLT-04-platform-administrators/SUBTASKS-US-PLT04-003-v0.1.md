# Sub-tasks US-PLT04-003 Super Administrator: send the invitation again

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-003 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-003 Super Administrator: send the invitation again (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to send a new invitation to a person whose invitation was not received, so that they can still join and the old link stops working. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-003; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-03; uses: none |
| Sub-tasks | 3 cards (003-BE-01, 003-BE-02, 003-BE-03) |
| Security criteria | 5 of 6 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-003-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-003-01 | AC-PLT-08-05 | {blue}Given an Invite pending row, when Send again is chosen, then the earlier link is cancelled, the new one-time link is valid for 7 days and the sent date is updated. The 7 days and the cancel rule copy the tenant invitation rule and are not confirmed for platform administrators.{/blue} | `TC-PLT04-003-J01` | `TC-PLT04-003-P01` | - | `ST-PLT04-003-BE-02` |
| AC-US-PLT04-003-02 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator, when they call send again directly on the API, then the server refuses with the standard error and writes an audit entry. | - | - | `TC-PLT04-003-S01` | `ST-PLT04-003-BE-02` |
| AC-US-PLT04-003-03 | AC-SEC-PLT-08-06 | Given Send again pressed twice (double click, retry), when the second arrives, then only the newest link works; repeated resends are limited. | - | - | `TC-PLT04-003-S02` | `ST-PLT04-003-BE-02` |
| AC-US-PLT04-003-04 | AC-SEC-PLT-08-07 | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after its validity, can be used only for the invited account, and nobody, including the Super Administrator, sees the link. | - | - | `TC-PLT04-003-S03` | `ST-PLT04-003-BE-02` |
| AC-US-PLT04-003-05 | AC-SEC-PLT-08-10 | Given a resend, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | - | - | `TC-PLT04-003-S04` | `ST-PLT04-003-BE-02` |
| AC-US-PLT04-003-06 | AC-SEC-PLT-08-11 | Given the invitation e-mail, when it is sent, then it goes only to the stored address, contains no password or secret, and a slow or failing mail service gives the standard answer without internal detail. | - | - | `TC-PLT04-003-S05` | `ST-PLT04-003-BE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/accounts/services/test_platform_user_invitation_service.py` | Suggested name (not in the LLD). |
| P | `backend/tests/api/test_platform_user_invitation_003_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_invitation_003_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-05` | `backend/libs/accounts/repositories/user/database.py` (DatabaseUserRepository) | `ST-PLT04-003-BE-02` |
| `ST-PLT04-001-BE-11` | `backend/apps/admin_api/routers/accounts/platform_users_router.py` (platform_users_router) | `ST-PLT04-003-BE-03` |
| `ST-PLT04-002-BE-01` | `backend/libs/accounts/ports/invitation_issuer_port.py` (InvitationIssuerPort) | `ST-PLT04-003-BE-02` |
| `ST-PLT04-002-BE-07` | `backend/libs/accounts/services/platform_user_invitation_service.py` (PlatformUserInvitationService) | `ST-PLT04-003-BE-02` |
| `ST-PLT04-002-BE-08` | `backend/libs/accounts/services/invitation_mail_service.py` (InvitationMailService) | `ST-PLT04-003-BE-02` |
| `ST-PLT04-007-BE-02` | `backend/libs/audit/services/platform_audit_recorder.py` (PlatformAuditRecorder) | `ST-PLT04-003-BE-02` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse RateLimitService (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-003-BE-03` | every test case of this story as a placeholder: J01, P01, S01, S02, S03, S04, S05 | tests only (`backend/apps/admin_api/routers/accounts/platform_users_router.py` and the files of section 2) |
| 1 | `ST-PLT04-003-BE-01` | supporting test beside the file | not_pending_exception.py: NotPendingException |
| 2 | `ST-PLT04-003-BE-02` | J01, P01, S01, S02, S03, S04, S05 | platform_user_invitation_service.py: PlatformUserInvitationService.resend_invitation (method row) |
| 3 | `ST-PLT04-003-BE-03` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-003-BE-03`. The card order below is the LLD order.

### ST-PLT04-003-BE-01 NotPendingException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/errors/not_pending_exception.py` - New (not in the skeleton) |
| Classes and methods | NotPendingException |
| What to do | 1. Create `NotPendingException` in `not_pending_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 409 NOT_PENDING.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/errors/test_not_pending_exception.py`; it carries story US-PLT04-003 and the criteria of the cards that use it. The card is covered by `ST-PLT04-003-BE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-003-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-003-BE-02 PlatformUserInvitationService

| Row | Detail |
|---|---|
| Relative size | Medium (5 steps) |
| Files | `backend/libs/accounts/services/platform_user_invitation_service.py` - Same file as ST-PLT04-002-BE-07: this card adds its own method(s) |
| Classes and methods | PlatformUserInvitationService.resend_invitation (method row) |
| What to do | 1. Write `PlatformUserInvitationService` in `platform_user_invitation_service.py` with `resend_invitation`. Kept as its own sub-task so the test and the code are tracked per story.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.3 steps of `resend_invitation` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard and UUID check before any lookup. Calls: Reuse PlatformRoleDependency (EPIC-SEC-01). Control: AC-SEC-PLT-08-01.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Read the user; refuse unless Invite pending (409 NOT_PENDING). Calls: DatabaseUserRepository.get. Control: NotPendingException.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Check the resend limit (suggested 3 per hour per user). Calls: Reuse RateLimitService (EPIC-SEC-01). Control: AC-SEC-PLT-08-06.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: One unit of work: cancel the earlier link, issue a new one, audit entry. Calls: InvitationIssuerPort.cancel_open, .issue, PlatformAuditRecorder.record_action. Control: Only the newest link works.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Send to the stored address; undo on failure. Calls: InvitationMailService.send_invitation. Control: AC-SEC-PLT-08-11. |
| Depends on | `ST-PLT04-002-BE-01`; `ST-PLT04-003-BE-01`; `ST-PLT04-001-BE-05`; `ST-PLT04-002-BE-07`; `ST-PLT04-007-BE-02`; `ST-PLT04-002-BE-08`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Port `InvitationIssuerPort` - stand-in: 7 days; fake issuer in tests / invitation_fakes.py; lock released by the repository in tests |
| Test first | `TC-PLT04-003-J01`, `TC-PLT04-003-P01`, `TC-PLT04-003-S01`, `TC-PLT04-003-S02`, `TC-PLT04-003-S03`, `TC-PLT04-003-S04`, `TC-PLT04-003-S05` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/services/test_platform_user_invitation_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps of `resend_invitation` |
| Done when | the tests J01, P01, S01, S02, S03, S04, S05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_resend_invitation_failure_undoes_all`); Not applicable here: branch table, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-003-BE-03 platform_users_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/accounts/platform_users_router.py` - Same file as ST-PLT04-001-BE-11: this card adds its own method(s) |
| Classes and methods | platform_users_router.resend_invitation (method row) |
| What to do | 1. Add the handler(s) `resend_invitation` to `platform_users_router.py`. Path takes user_id as a UUID; no body.<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT04-03: POST `/admin/v1/platform-users/{user_id}/resend-invitation` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 400 VALIDATION_FAILED, 429 RATE_LIMITED, 404 NOT_FOUND, 409 NOT_PENDING, 503 SERVICE_UNAVAILABLE).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework). |
| Depends on | `ST-PLT04-001-BE-11`; `ST-PLT04-003-BE-01`; `ST-PLT04-003-BE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-003-J01` in `backend/libs/accounts/services/test_platform_user_invitation_service.py`; P: `TC-PLT04-003-P01` in `backend/tests/api/test_platform_user_invitation_003_api.py`; S: `TC-PLT04-003-S01`, `TC-PLT04-003-S02`, `TC-PLT04-003-S03`, `TC-PLT04-003-S04`, `TC-PLT04-003-S05` in `backend/tests/security/test_platform_user_invitation_003_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (row ST-PLT04-003-BE-03); no separate steps table |
| OWASP | A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A04 · AC-SEC-PLT-08-06 · tested here (built in ST-PLT04-002-BE-07): A double click or retry of Send invitation makes one user; repeated resends are limited; A07, A02 · AC-SEC-PLT-08-07 · tested here (built in ST-PLT04-001-BE-08, ST-PLT04-002-BE-01): Invitation is one-time, unguessable, expires, works only for the invited account (hash stored); A09 · AC-SEC-PLT-08-10 · tested here (built in ST-PLT04-007-BE-02): Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen; A10, A05 · AC-SEC-PLT-08-11 · tested here (built in ST-PLT04-002-BE-08): The e-mail goes only to the typed address, with timeout and retries that wait longer and stop |
| Done when | the tests J01, P01, S01, S02, S03, S04, S05 pass; the security test `TC-PLT04-003-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-003-S02` of `AC-SEC-PLT-08-06` passes, and `@owasp A04 AC-SEC-PLT-08-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-003-S03` of `AC-SEC-PLT-08-07` passes, and `@owasp A07 AC-SEC-PLT-08-07`, `@owasp A02 AC-SEC-PLT-08-07` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-003-S04` of `AC-SEC-PLT-08-10` passes, and `@owasp A09 AC-SEC-PLT-08-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-003-S05` of `AC-SEC-PLT-08-11` passes, and `@owasp A10 AC-SEC-PLT-08-11`, `@owasp A05 AC-SEC-PLT-08-11` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT04-003-S01`, `TC-PLT04-003-S02`, `TC-PLT04-003-S03`, `TC-PLT04-003-S04`, `TC-PLT04-003-S05`; Identifiers in the path: `user_id` is a UUID; the shared identifier pipe refuses a bad one before any lookup; route added to the hostile-input sweep and to the company-scope manifest; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-003-BE-01` | - | supporting | `backend/libs/accounts/errors/not_pending_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-003-BE-02` | AC-US-PLT04-003-01, AC-US-PLT04-003-02, AC-US-PLT04-003-03, AC-US-PLT04-003-04, AC-US-PLT04-003-05, AC-US-PLT04-003-06 | J01, P01, S01, S02, S03, S04, S05 | `backend/libs/accounts/services/platform_user_invitation_service.py` | 6.3 Slice C - Send again (US-PLT04-003, back end) |
| `ST-PLT04-003-BE-03` | AC-US-PLT04-003-01, AC-US-PLT04-003-02, AC-US-PLT04-003-03, AC-US-PLT04-003-04, AC-US-PLT04-003-05, AC-US-PLT04-003-06 | J01, P01, S01, S02, S03, S04, S05 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | 6.3 Slice C - Send again (US-PLT04-003, back end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT04-07: Invitation validity 7 days and send-again-cancels (not confirmed for platform users) (from T-D8 assumption). | {blue}Stand-in until it exists: 7 days; fake issuer in tests{/blue} | - |
| 2 | TBD-PLT04-09: Annex D has no unlock, resend, reset-second-factor route for platform users (from Annex D.4). | {blue}Stand-in until it exists: Suggested paths in this LLD{/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
