# Sub-tasks US-PLT04-006 Super Administrator: remove a platform administrator

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-006 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-006 Super Administrator: remove a platform administrator (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to remove a colleague who has left, so that they can no longer sign in and their sessions end at once. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-006; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-06; uses: none |
| Sub-tasks | 3 cards (006-BE-01, 006-BE-02, 006-BE-03) |
| Security criteria | 6 of 8 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-006-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-006-01 | AC-PLT-08-09 | Given the last active Super Administrator (locked accounts do not count), when someone tries to remove them, then the change is refused, and the answer says to make another administrator a Super Administrator first (decision P-D8). | `TC-PLT04-006-J01` | `TC-PLT04-006-P01` | - | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-02 | AC-PLT-08-11 | {blue}Given a Super Administrator, when they remove another user and confirm, then that person can no longer sign in and their open sessions end.{/blue} | `TC-PLT04-006-J02` | `TC-PLT04-006-P02` | - | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-03 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator, when they call remove directly on the API, then the server refuses with the standard error and writes an audit entry. | - | - | `TC-PLT04-006-S01` | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-04 | AC-SEC-PLT-08-02 | Given a removal, when it is saved, then a removed user's sessions and refresh values stop working at once, and an entry with who, what, when and result is written. | - | - | `TC-PLT04-006-S02` | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-05 | AC-SEC-PLT-08-03 | Given two Super Administrators who each remove the other at the same moment, when both requests arrive, then at least one active Super Administrator remains and the other request is refused. | - | - | `TC-PLT04-006-S03` | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-06 | AC-SEC-PLT-08-10 | Given a removal, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | - | - | `TC-PLT04-006-S04` | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-07 | AC-SEC-PLT-08-12 | Given an error inside the last-Super-Administrator check, when a removal is requested, then it is refused with the standard error, never allowed. | - | - | `TC-PLT04-006-S05` | `ST-PLT04-006-BE-03` |
| AC-US-PLT04-006-08 | AC-SEC-PLT-08-13 | {blue}Given a failure part-way through remove, when it happens, then nothing is left half done and the administrator gets a clear result.{/blue} | - | - | `TC-PLT04-006-S06` | `ST-PLT04-006-BE-03` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/accounts/services/test_platform_user_role_service.py` | Suggested name (not in the LLD). |
| P | `backend/tests/api/test_platform_user_role_006_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_role_006_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-04` | `backend/libs/accounts/repositories/user/contract.py` (UserRepository) | `ST-PLT04-006-BE-03` |
| `ST-PLT04-001-BE-05` | `backend/libs/accounts/repositories/user/database.py` (DatabaseUserRepository) | `ST-PLT04-006-BE-03` |
| `ST-PLT04-001-BE-11` | `backend/apps/admin_api/routers/accounts/platform_users_router.py` (platform_users_router) | `ST-PLT04-006-BE-02` |
| `ST-PLT04-005-BE-02` | `backend/libs/accounts/policies/last_super_admin_policy.py` (LastSuperAdminPolicy) | `ST-PLT04-006-BE-03` |
| `ST-PLT04-005-BE-04` | `backend/libs/accounts/services/platform_user_role_service.py` (PlatformUserRoleService) | `ST-PLT04-006-BE-03` |
| `ST-PLT04-007-BE-02` | `backend/libs/audit/services/platform_audit_recorder.py` (PlatformAuditRecorder) | `ST-PLT04-006-BE-03` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse PlatformRoleDependency (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-006-BE-02` | every test case of this story as a placeholder: J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | tests only (`backend/apps/admin_api/routers/accounts/platform_users_router.py` and the files of section 2) |
| 1 | `ST-PLT04-006-BE-01` | supporting test beside the file | session_revocation_port.py: SessionRevocationPort.end_all_for_user |
| 2 | `ST-PLT04-006-BE-03` | J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | platform_user_role_service.py: PlatformUserRoleService.remove_user (method row) |
| 3 | `ST-PLT04-006-BE-02` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-006-BE-02`. The card order below is the LLD order.

### ST-PLT04-006-BE-01 SessionRevocationPort

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/ports/session_revocation_port.py` - New (not in the skeleton) |
| Classes and methods | SessionRevocationPort.end_all_for_user |
| What to do | 1. Write the Protocol `SessionRevocationPort` in `session_revocation_port.py` with the method signatures `end_all_for_user`: names, typed arguments, typed result, no body.<br>2. Note from the LLD: Filled by SessionAuthenticationService of EPIC-SEC-01.<br>3. Services depend on this port, never on the adapter (rule B3). Write the stand-in (fake) for tests so work does not wait for the other epic. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/ports/test_session_revocation_port.py`; it carries story US-PLT04-006 and the criteria of the cards that use it. The card is covered by `ST-PLT04-006-BE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-006-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-006-BE-02 platform_users_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/accounts/platform_users_router.py` - Same file as ST-PLT04-001-BE-11: this card adds its own method(s) |
| Classes and methods | platform_users_router.remove_user (method row) |
| What to do | 1. Add the handler(s) `remove_user` to `platform_users_router.py`. DELETE; 204; deactivates, never deletes.<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT04-06: DELETE `/admin/v1/platform-users/{user_id}` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 400 VALIDATION_FAILED, 429 RATE_LIMITED, 404 NOT_FOUND, 409 LAST_SUPER_ADMIN, 409 SELF_CHANGE).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework). |
| Depends on | `ST-PLT04-001-BE-11`; `ST-PLT04-006-BE-03` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-006-J01`, `TC-PLT04-006-J02` in `backend/libs/accounts/services/test_platform_user_role_service.py`; P: `TC-PLT04-006-P01`, `TC-PLT04-006-P02` in `backend/tests/api/test_platform_user_role_006_api.py`; S: `TC-PLT04-006-S01`, `TC-PLT04-006-S02`, `TC-PLT04-006-S03`, `TC-PLT04-006-S04`, `TC-PLT04-006-S05`, `TC-PLT04-006-S06` in `backend/tests/security/test_platform_user_role_006_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT04-006-BE-02); no separate steps table |
| OWASP | A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A01, A07, A09 · AC-SEC-PLT-08-02 · tested here (built in ST-PLT04-005-BE-04, ST-PLT04-007-BE-02): A role change applies from the very next request; the role is read from the store every time; A04, A01 · AC-SEC-PLT-08-03 · tested here (built in ST-PLT04-005-BE-02, ST-PLT04-005-BE-04): Two Super Administrators demoting or removing each other at once: rows locked, one active always remains; A09 · AC-SEC-PLT-08-10 · tested here (built in ST-PLT04-007-BE-02): Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen; A04 · AC-SEC-PLT-08-12 · tested here (built in ST-PLT04-005-BE-02): An error inside the role or last-Super-Administrator check refuses the change (never allows); A04 · AC-SEC-PLT-08-13 · tested here (built in ST-PLT04-002-BE-07): A failure part-way through add or remove leaves nothing half done (one unit of work) |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 pass; the security test `TC-PLT04-006-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-006-S02` of `AC-SEC-PLT-08-02` passes, and `@owasp A01 AC-SEC-PLT-08-02`, `@owasp A07 AC-SEC-PLT-08-02`, `@owasp A09 AC-SEC-PLT-08-02` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-006-S03` of `AC-SEC-PLT-08-03` passes, and `@owasp A04 AC-SEC-PLT-08-03`, `@owasp A01 AC-SEC-PLT-08-03` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-006-S04` of `AC-SEC-PLT-08-10` passes, and `@owasp A09 AC-SEC-PLT-08-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-006-S05` of `AC-SEC-PLT-08-12` passes, and `@owasp A04 AC-SEC-PLT-08-12` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-006-S06` of `AC-SEC-PLT-08-13` passes, and `@owasp A04 AC-SEC-PLT-08-13` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT04-006-J01`, `TC-PLT04-006-P01`, `TC-PLT04-006-S01`, `TC-PLT04-006-S02`, `TC-PLT04-006-S03`, `TC-PLT04-006-S04`, `TC-PLT04-006-S05`, `TC-PLT04-006-S06`; Identifiers in the path: `user_id` is a UUID; the shared identifier pipe refuses a bad one before any lookup; route added to the hostile-input sweep and to the company-scope manifest; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

### ST-PLT04-006-BE-03 PlatformUserRoleService

| Row | Detail |
|---|---|
| Relative size | Medium (5 steps) |
| Files | `backend/libs/accounts/services/platform_user_role_service.py` - Same file as ST-PLT04-005-BE-04: this card adds its own method(s) |
| Classes and methods | PlatformUserRoleService.remove_user (method row) |
| What to do | 1. Write `PlatformUserRoleService` in `platform_user_role_service.py` with `remove_user`. Deactivate, end sessions and refresh values, audit: one unit of work.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.6 steps of `PlatformUserRoleService.remove_user` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard; target is not the caller (409 SELF_CHANGE). Calls: Reuse PlatformRoleDependency (EPIC-SEC-01). Control: AC-SEC-PLT-08-01.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Lock active Super Administrator rows; policy check, fail closed. Calls: DatabaseUserRepository.lock_active_super_admins, LastSuperAdminPolicy.assert_allowed. Control: AC-SEC-PLT-08-03, 12.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Deactivate the user (not delete). Calls: DatabaseUserRepository.set_status. Control: Audit keeps the name.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: End every session and refresh value of the user. Calls: SessionRevocationPort.end_all_for_user. Control: AC-SEC-PLT-08-02.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Audit entry; commit; any failure undoes all. Calls: PlatformAuditRecorder.record_action. Control: AC-SEC-PLT-08-13. |
| Depends on | `ST-PLT04-006-BE-01`; `ST-PLT04-001-BE-04`; `ST-PLT04-001-BE-05`; `ST-PLT04-007-BE-02`; `ST-PLT04-005-BE-02`; `ST-PLT04-005-BE-04`; Reuse PlatformRoleDependency (EPIC-SEC-01) |
| Test first | `TC-PLT04-006-J01`, `TC-PLT04-006-P01`, `TC-PLT04-006-J02`, `TC-PLT04-006-P02`, `TC-PLT04-006-S01`, `TC-PLT04-006-S02`, `TC-PLT04-006-S03`, `TC-PLT04-006-S04`, `TC-PLT04-006-S05`, `TC-PLT04-006-S06` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/services/test_platform_user_role_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 steps of `PlatformUserRoleService.remove_user` |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_remove_user_failure_undoes_all`); Late call: a call still on its way when the session ends is refused; test `test_removed_session_refused`; Not applicable here: branch table, date rule, identifiers in the path, credential question (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-006-BE-01` | - | supporting | `backend/libs/accounts/ports/session_revocation_port.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-006-BE-02` | AC-US-PLT04-006-01, AC-US-PLT04-006-02, AC-US-PLT04-006-03, AC-US-PLT04-006-04, AC-US-PLT04-006-05, AC-US-PLT04-006-06, AC-US-PLT04-006-07, AC-US-PLT04-006-08 | J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | 6.6 Slice F - Remove (US-PLT04-006, back end) |
| `ST-PLT04-006-BE-03` | AC-US-PLT04-006-01, AC-US-PLT04-006-02, AC-US-PLT04-006-03, AC-US-PLT04-006-04, AC-US-PLT04-006-05, AC-US-PLT04-006-06, AC-US-PLT04-006-07, AC-US-PLT04-006-08 | J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | `backend/libs/accounts/services/platform_user_role_service.py` | 6.6 Slice F - Remove (US-PLT04-006, back end) |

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
| 1 | TBD-PLT04-03: Role change and remove are not in FR-005.2 (from FRD). | {blue}Stand-in until it exists: Built as suggested; can be switched off in the router include{/blue} | - |
| 2 | TBD-PLT04-04: Deactivate instead of delete (from FRD / Annex C). | {blue}Stand-in until it exists: Deactivate{/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
