# Sub-tasks US-PLT04-005 Super Administrator: change the role of another platform administrator

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-005 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-005 Super Administrator: change the role of another platform administrator (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to change the role of a colleague, so that their rights match their job. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-005; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-05; uses: none |
| Sub-tasks | 5 cards (005-BE-01, 005-BE-02, 005-BE-03, 005-BE-04, 005-BE-05) |
| Security criteria | 6 of 8 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-005-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-005-01 | AC-PLT-08-09 | Given the last active Super Administrator (locked accounts do not count), when someone tries to change their role to View-only Support, then the change is refused, the role goes back, and the answer says to make another administrator a Super Administrator first (decision P-D8). | `TC-PLT04-005-J01` | `TC-PLT04-005-P01` | - | `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-02 | AC-PLT-08-10 | {blue}Given a Super Administrator, when they change the role of another user and confirm, then the new role applies from that user's next request.{/blue} | `TC-PLT04-005-J02` | `TC-PLT04-005-P02` | - | `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-03 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator, when they call change role directly on the API, then the server refuses with the standard error and writes an audit entry. | - | - | `TC-PLT04-005-S01` | `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-04 | AC-SEC-PLT-08-02 | Given a role change, when it is saved, then the user's very next request gets the new rights and an entry with who, what, when and result is written. | - | - | `TC-PLT04-005-S02` | `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-05 | AC-SEC-PLT-08-03 | Given two Super Administrators who each demote the other at the same moment, when both requests arrive, then at least one active Super Administrator remains and the other request is refused. | - | - | `TC-PLT04-005-S03` | `ST-PLT04-005-BE-02`, `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-06 | AC-SEC-PLT-08-04 | Given a request that sets a role other than the two listed, or that carries a role for a different user than the one named, when it is sent, then it is refused; a user cannot raise their own role. | - | - | `TC-PLT04-005-S04` | `ST-PLT04-005-BE-03`, `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-07 | AC-SEC-PLT-08-10 | Given a role change, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | - | - | `TC-PLT04-005-S05` | `ST-PLT04-005-BE-04` |
| AC-US-PLT04-005-08 | AC-SEC-PLT-08-12 | Given an error inside the role or last-Super-Administrator check, when a change is requested, then it is refused with the standard error, never allowed. | - | - | `TC-PLT04-005-S06` | `ST-PLT04-005-BE-02`, `ST-PLT04-005-BE-04` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/accounts/services/test_platform_user_role_service.py` | |
| P | `backend/tests/api/test_platform_user_role_005_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_role_005_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-04` | `backend/libs/accounts/repositories/user/contract.py` (UserRepository) | `ST-PLT04-005-BE-04` |
| `ST-PLT04-001-BE-05` | `backend/libs/accounts/repositories/user/database.py` (DatabaseUserRepository) | `ST-PLT04-005-BE-04` |
| `ST-PLT04-001-BE-11` | `backend/apps/admin_api/routers/accounts/platform_users_router.py` (platform_users_router) | `ST-PLT04-005-BE-05` |
| `ST-PLT04-006-BE-01` | `backend/libs/accounts/ports/session_revocation_port.py` (SessionRevocationPort) | `ST-PLT04-005-BE-04` |
| `ST-PLT04-007-BE-02` | `backend/libs/audit/services/platform_audit_recorder.py` (PlatformAuditRecorder) | `ST-PLT04-005-BE-04` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse RolePermissionPolicy (EPIC-SEC-01)
- Reuse SessionAuthenticationService (EPIC-SEC-01)
- Reuse UserService role apply rule (EPIC-LGN-01, DR-05; LLD says EPIC-SEC-01)
- Reuse shared validation (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-005-BE-05` | every test case of this story as a placeholder: J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | tests only (`backend/apps/admin_api/routers/accounts/platform_users_router.py` and the files of section 2) |
| 1 | `ST-PLT04-005-BE-01` | supporting test beside the file | last_super_admin_exception.py: LastSuperAdminException |
| 2 | `ST-PLT04-005-BE-02` | S03, S06 | last_super_admin_policy.py: LastSuperAdminPolicy.assert_allowed |
| 3 | `ST-PLT04-005-BE-03` | S04 | platform_user_role_schema.py: PlatformUserRoleSchema.validate_role |
| 4 | `ST-PLT04-005-BE-04` | J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | platform_user_role_service.py: PlatformUserRoleService.change_role, PlatformUserRoleService.remove_user |
| 5 | `ST-PLT04-005-BE-05` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-005-BE-05`. The card order below is the LLD order.

### ST-PLT04-005-BE-01 LastSuperAdminException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/errors/last_super_admin_exception.py` - New (not in the skeleton) |
| Classes and methods | LastSuperAdminException |
| What to do | 1. Create `LastSuperAdminException` in `last_super_admin_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 409 LAST_SUPER_ADMIN, message This change is not allowed.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/errors/test_last_super_admin_exception.py`; it carries story US-PLT04-005 and the criteria of the cards that use it. The card is covered by `ST-PLT04-005-BE-05`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-005-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-005-BE-02 LastSuperAdminPolicy

| Row | Detail |
|---|---|
| Relative size | Small (one short rule file) |
| Files | `backend/libs/accounts/policies/last_super_admin_policy.py` - New (not in the skeleton) |
| Classes and methods | LastSuperAdminPolicy.assert_allowed |
| What to do | 1. Write `LastSuperAdminPolicy.assert_allowed` as a pure rule: input in, decision out, no database and no clock call inside (the clock is passed in).<br>2. Note from the LLD: Fails closed: any error refuses.<br>3. Table-driven unit test: one row per accepted case and per refused case, each refusal naming the reason. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | `TC-PLT04-005-S03`, `TC-PLT04-005-S06` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/policies/test_last_super_admin_policy.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (row ST-PLT04-005-BE-02); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-08-03 · The last-Super-Administrator rule itself (locked accounts do not count); A04 · AC-SEC-PLT-08-12 · An error inside the role or last-Super-Administrator check refuses the change (never allows) |
| Done when | the tests S03, S06 pass; the security test `TC-PLT04-005-S03` of `AC-SEC-PLT-08-03` passes, and `@owasp A01 AC-SEC-PLT-08-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-005-S06` of `AC-SEC-PLT-08-12` passes, and `@owasp A04 AC-SEC-PLT-08-12` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-005-BE-03 PlatformUserRoleSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/accounts/platform_user_role_schema.py` - New (not in the skeleton) |
| Classes and methods | PlatformUserRoleSchema.validate_role |
| What to do | 1. Write `PlatformUserRoleSchema.validate_role` in `platform_user_role_schema.py`. Body holds only role; nothing else is read.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Reuse shared validation (EPIC-SEC-01) |
| Test first | `TC-PLT04-005-S04` (write first from the pack; they fail before the code). Test file: `backend/apps/admin_api/schemas/accounts/test_platform_user_role_schema.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (row ST-PLT04-005-BE-03); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-08-04 · Role limited to the two values; the role body is for the user named in the path; nobody raises their own role |
| Done when | the tests S04 pass; the security test `TC-PLT04-005-S04` of `AC-SEC-PLT-08-04` passes, and `@owasp A01 AC-SEC-PLT-08-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-005-BE-04 PlatformUserRoleService

| Row | Detail |
|---|---|
| Relative size | Large (10 steps, 2 method(s)) |
| Files | `backend/libs/accounts/services/platform_user_role_service.py` - New (not in the skeleton). LLD says the role apply rule is the `UserService` of EPIC-SEC-01; the register wins (DR-05). Test beside: `test_platform_user_role_service.py` |
| Classes and methods | PlatformUserRoleService.change_role, PlatformUserRoleService.remove_user |
| What to do | 1. Write `PlatformUserRoleService.change_role(actor, user_id, role)` and `remove_user(actor, user_id)` in `platform_user_role_service.py`; call the role apply rule through `UserService` of EPIC-LGN-01 (DR-05), never extend it.<br>2. change_role: validate the body (role only, two values, target is not the caller); open one unit of work; lock the active Super Administrator rows; ask `LastSuperAdminPolicy.assert_allowed`; save the role; write the audit entry; commit. The role is read from the store on every request, so the next request has the new rights.<br>3. remove_user: same guard and lock; deactivate (state Deactivated, never delete); end every session and refresh value through `SessionRevocationPort`; audit entry; commit; any failure undoes all.<br>4. Keep the class under 250 lines and each method under 30 (split the lock-and-check into a private helper used by both methods). |
| Depends on | `ST-PLT04-006-BE-01`; `ST-PLT04-001-BE-04`; `ST-PLT04-001-BE-05`; `ST-PLT04-007-BE-02`; `ST-PLT04-005-BE-02`; `ST-PLT04-005-BE-03`; `ST-PLT04-005-BE-01`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse UserService role apply rule (EPIC-LGN-01, DR-05; LLD says EPIC-SEC-01) |
| Test first | `TC-PLT04-005-J01`, `TC-PLT04-005-P01`, `TC-PLT04-005-J02`, `TC-PLT04-005-P02`, `TC-PLT04-005-S01`, `TC-PLT04-005-S02`, `TC-PLT04-005-S03`, `TC-PLT04-005-S04`, `TC-PLT04-005-S05`, `TC-PLT04-005-S06` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/services/test_platform_user_role_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps of `PlatformUserRoleService.change_role` |
| OWASP | A01 · AC-SEC-PLT-08-02 · A role change applies from the very next request; the role is read from the store every time; A07 · AC-SEC-PLT-08-02 · A removed user sessions and refresh values stop working at once; A04 · AC-SEC-PLT-08-03 · Two Super Administrators demoting or removing each other at once: rows locked, one active always remains |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 pass; the security test `TC-PLT04-005-S02` of `AC-SEC-PLT-08-02` passes, and `@owasp A01 AC-SEC-PLT-08-02`, `@owasp A07 AC-SEC-PLT-08-02` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-005-S03` of `AC-SEC-PLT-08-03` passes, and `@owasp A04 AC-SEC-PLT-08-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_change_role_failure_undoes_all`); Late call: a call still on its way when the session ends is refused; test `test_removed_session_refused`; Not applicable here: branch table, date rule, identifiers in the path, credential question (no such call or shape in this file) |

### ST-PLT04-005-BE-05 platform_users_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/accounts/platform_users_router.py` - Same file as ST-PLT04-001-BE-11: this card adds its own method(s) |
| Classes and methods | platform_users_router.change_role (method row) |
| What to do | 1. Add the handler(s) `change_role` to `platform_users_router.py`. PATCH; path user_id, body role only.<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT04-05: PATCH `/admin/v1/platform-users/{user_id}` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 400 VALIDATION_FAILED, 429 RATE_LIMITED, 404 NOT_FOUND, 409 LAST_SUPER_ADMIN, 409 SELF_CHANGE).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework). |
| Depends on | `ST-PLT04-001-BE-11`; `ST-PLT04-005-BE-01`; `ST-PLT04-005-BE-02`; `ST-PLT04-005-BE-03`; `ST-PLT04-005-BE-04` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-005-J01`, `TC-PLT04-005-J02` in `backend/libs/accounts/services/test_platform_user_role_service.py`; P: `TC-PLT04-005-P01`, `TC-PLT04-005-P02` in `backend/tests/api/test_platform_user_role_005_api.py`; S: `TC-PLT04-005-S01`, `TC-PLT04-005-S02`, `TC-PLT04-005-S03`, `TC-PLT04-005-S04`, `TC-PLT04-005-S05`, `TC-PLT04-005-S06` in `backend/tests/security/test_platform_user_role_005_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (row ST-PLT04-005-BE-05); no separate steps table |
| OWASP | A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A09 · AC-SEC-PLT-08-10 · tested here (built in ST-PLT04-007-BE-02): Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen |
| Done when | the tests J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 pass; the security test `TC-PLT04-005-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-005-S05` of `AC-SEC-PLT-08-10` passes, and `@owasp A09 AC-SEC-PLT-08-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT04-005-J01`, `TC-PLT04-005-P01`, `TC-PLT04-005-S01`, `TC-PLT04-005-S03`, `TC-PLT04-005-S04`, `TC-PLT04-005-S05`, `TC-PLT04-005-S06`; Identifiers in the path: `user_id` is a UUID; the shared identifier pipe refuses a bad one before any lookup; route added to the hostile-input sweep and to the company-scope manifest; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-005-BE-01` | - | supporting | `backend/libs/accounts/errors/last_super_admin_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-005-BE-02` | AC-US-PLT04-005-05, AC-US-PLT04-005-08 | S03, S06 | `backend/libs/accounts/policies/last_super_admin_policy.py` | 6.5 Slice E - Change role (US-PLT04-005, back end) |
| `ST-PLT04-005-BE-03` | AC-US-PLT04-005-06 | S04 | `backend/apps/admin_api/schemas/accounts/platform_user_role_schema.py` | 6.5 Slice E - Change role (US-PLT04-005, back end) |
| `ST-PLT04-005-BE-04` | AC-US-PLT04-005-01, AC-US-PLT04-005-02, AC-US-PLT04-005-03, AC-US-PLT04-005-04, AC-US-PLT04-005-05, AC-US-PLT04-005-06, AC-US-PLT04-005-07, AC-US-PLT04-005-08 | J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | `backend/libs/accounts/services/platform_user_role_service.py` | 6.5 Slice E - Change role (US-PLT04-005, back end) |
| `ST-PLT04-005-BE-05` | AC-US-PLT04-005-01, AC-US-PLT04-005-02, AC-US-PLT04-005-03, AC-US-PLT04-005-04, AC-US-PLT04-005-05, AC-US-PLT04-005-06, AC-US-PLT04-005-07, AC-US-PLT04-005-08 | J01, P01, J02, P02, S01, S02, S03, S04, S05, S06 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | 6.5 Slice E - Change role (US-PLT04-005, back end) |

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
| 1 | `ST-PLT04-005-BE-04`: LLD says the role apply rule is the `UserService` of EPIC-SEC-01; the register (DR-05) says EPIC-LGN-01 owns `UserService` (flows and repositories); EPIC-SEC-01 owns the rules; PLT-04 adds small services beside it, not into it. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | TBD-PLT04-03: Role change and remove are not in FR-005.2 (from FRD). | {blue}Stand-in until it exists: Built as suggested; can be switched off in the router include{/blue} | - |
| 3 | TBD-PLT04-10: Own account: may a Super Administrator change themselves (from P-D8 silent). | {blue}Stand-in until it exists: Refuse removing, demoting or unlocking yourself{/blue} | - |
| 4 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
