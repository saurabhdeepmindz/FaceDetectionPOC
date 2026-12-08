# Sub-tasks US-PLT04-001 Super Administrator: list platform administrators with role, second factor and state

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-001 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-001 Super Administrator: list platform administrators with role, second factor and state (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator or View-only Support user, I want the list of platform administrators with role, second-factor state and account state, so that I know who has access and who is locked. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-001; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-01; uses: none |
| Sub-tasks | 12 cards (001-BE-01, 001-BE-02, 001-BE-03, 001-BE-04, 001-BE-05, 001-BE-06, 001-BE-07, 001-BE-08, 001-BE-09, 001-BE-10, 001-BE-11, 001-BE-12) |
| Security criteria | 1 of 5 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-001-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-001-01 | AC-PLT-08-01 | Given a Super Administrator, when the page opens, then it lists every platform administrator with name and e-mail, role (Super Administrator or View-only Support), second factor (Registered or Not registered), state (Active, Locked or Invite pending) and the actions for that row. | `TC-PLT04-001-J01` | `TC-PLT04-001-P01` | - | `ST-PLT04-001-BE-09` |
| AC-US-PLT04-001-02 | AC-PLT-08-07 | Given an account that was locked by five wrong sign-in attempts, when the row is read, then the state is Locked and the action is Unlock. | `TC-PLT04-001-J02` | `TC-PLT04-001-P02` | - | `ST-PLT04-001-BE-09` |
| AC-US-PLT04-001-03 | AC-PLT-08-12 | {blue}Given the row of the signed-in person, when the table is read, then it shows 'You' and offers no Remove or Unlock for that row.{/blue} | `TC-PLT04-001-J03` | `TC-PLT04-001-P03` | - | `ST-PLT04-001-BE-09` |
| AC-US-PLT04-001-04 | AC-PLT-08-13 | Given a View-only Support user, when they call the list, then they read it; every other platform user route refuses them (decision P-D7). | `TC-PLT04-001-J04` | `TC-PLT04-001-P04` | - | `ST-PLT04-001-BE-09` |
| AC-US-PLT04-001-05 | AC-SEC-PLT-08-09 | Given the list response, when it is read, then it holds name, e-mail, role and states only: no password hash, no second-factor secret, no link value, no session value; e-mail addresses are masked or left out of logs. | - | - | `TC-PLT04-001-S01` | `ST-PLT04-001-BE-08`, `ST-PLT04-001-BE-09`, `ST-PLT04-001-BE-11` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/accounts/services/test_platform_user_query_service.py` | |
| P | `backend/tests/api/test_platform_user_query_001_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_query_001_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

No sub-task of another story is needed first.

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse AuditService (EPIC-SEC-01)
- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse RolePermissionPolicy (EPIC-SEC-01)
- Reuse presenter and masking rules (EPIC-SEC-01)
- Reuse presenter rule (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-001-BE-11` | every test case of this story as a placeholder: J01, P01, J02, P02, J03, P03, J04, P04, S01 | tests only (`backend/apps/admin_api/routers/accounts/platform_users_router.py` and the files of section 2) |
| 1 | `ST-PLT04-001-BE-01` | supporting test beside the file | platform_role_enum.py: PlatformRole (SUPER_ADMIN, VIEW_ONLY_SUPPORT) |
| 2 | `ST-PLT04-001-BE-02` | supporting test beside the file | platform_user_state_enum.py: PlatformUserState (ACTIVE, LOCKED, INVITE_PENDING, DEACTIVATED) |
| 3 | `ST-PLT04-001-BE-04` | supporting test beside the file | contract.py: UserRepository (Protocol): add methods list_platform, get, find_platform_by_email, lock_ac |
| 4 | `ST-PLT04-001-BE-05` | supporting test beside the file | database.py: DatabaseUserRepository.list_platform, .get, .find_platform_by_email, .lock_active_super_ad |
| 5 | `ST-PLT04-001-BE-06` | supporting test beside the file | platform_user_schema.py: PlatformUserSchema |
| 6 | `ST-PLT04-001-BE-07` | supporting test beside the file | platform_user_list_schema.py: PlatformUserListSchema |
| 7 | `ST-PLT04-001-BE-09` | J01, P01, J02, P02, J03, P03, J04, P04, S01 | platform_user_query_service.py: PlatformUserQueryService.list_users, PlatformUserQueryService._state_of |
| 8 | `ST-PLT04-001-BE-08` | S01 | platform_user_presenter.py: PlatformUserPresenter.present, PlatformUserPresenter.present_list |
| 9 | `ST-PLT04-001-BE-10` | supporting test beside the file | platform_users_dependency.py: get_query_service, get_invitation_service, get_role_service, get_lock_service, require_ide |
| 10 | `ST-PLT04-001-BE-12` | supporting test beside the file | main.py: create_app (include platform_users_router) |
| 11 | `ST-PLT04-001-BE-03` | supporting test beside the file | __init__.py: __all__ (public door) |
| 12 | `ST-PLT04-001-BE-11` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-001-BE-11`. The card order below is the LLD order.

### ST-PLT04-001-BE-01 PlatformRole

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/enums/platform_role_enum.py` - New (not in the skeleton) |
| Classes and methods | PlatformRole (SUPER_ADMIN, VIEW_ONLY_SUPPORT) |
| What to do | 1. Create `platform_role_enum.py` with `PlatformRole`: Values super_admin and view_only_support (10001, 10002).<br>2. Constants only. No logic and no import from another library (rule B3).<br>3. List it in the public door of the library (the `__init__.py` card of this epic). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/enums/test_platform_role_enum.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-001-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-02 PlatformUserState

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/enums/platform_user_state_enum.py` - New (not in the skeleton) |
| Classes and methods | PlatformUserState (ACTIVE, LOCKED, INVITE_PENDING, DEACTIVATED) |
| What to do | 1. Create `platform_user_state_enum.py` with `PlatformUserState`: DEACTIVATED is the removed state (open point 4).<br>2. Constants only. No logic and no import from another library (rule B3).<br>3. List it in the public door of the library (the `__init__.py` card of this epic). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/enums/test_platform_user_state_enum.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-001-BE-02); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-03 __all__

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/__init__.py` - Extend (exists in the skeleton) |
| Classes and methods | __all__ (public door) |
| What to do | 1. Fill `__all__` in `backend/libs/accounts/__init__.py` with the public classes named in the LLD (rule B17). B17: exports the four platform user services, ports and enums.<br>2. Other libraries import only from this file. Add only names that exist when this card is closed. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/test___init__.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-001-BE-03); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-04 UserRepository

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/repositories/user/contract.py` - New (not in the skeleton) |
| Classes and methods | UserRepository (Protocol): add methods list_platform, get, find_platform_by_email, lock_active_super_admins, set_role, set_status |
| What to do | 1. Write the Protocol `UserRepository` with `the methods named in the LLD`: signatures and short doc only.<br>2. Note from the LLD: Platform users have tenant_id empty.<br>3. Services depend on this Protocol (rule B5); the database class is the next card. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/repositories/user/test_contract.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-04); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-05 DatabaseUserRepository

| Row | Detail |
|---|---|
| Relative size | Medium (needs a test database or several parts) |
| Files | `backend/libs/accounts/repositories/user/database.py` - New (not in the skeleton) |
| Classes and methods | DatabaseUserRepository.list_platform, .get, .find_platform_by_email, .lock_active_super_admins, .set_role, .set_status |
| What to do | 1. Implement `DatabaseUserRepository.list_platform, DatabaseUserRepository.get, DatabaseUserRepository.find_platform_by_email, DatabaseUserRepository.lock_active_super_admins, DatabaseUserRepository.set_role, DatabaseUserRepository.set_status` in `database.py`: the only place that touches the database for this table (rule B5).<br>2. Note from the LLD: lock_active_super_admins = SELECT ... FOR UPDATE on active Super Administrator rows.<br>3. Bind every value as a parameter; the tenant or user comes from the caller, never from a request body.<br>4. Write one test per method against the test database (Docker Postgres). |
| Depends on | `ST-PLT04-001-BE-04` |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/repositories/user/test_database.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-05); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-06 PlatformUserSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/accounts/platform_user_schema.py` - New (not in the skeleton) |
| Classes and methods | PlatformUserSchema |
| What to do | 1. Write `PlatformUserSchema` in `platform_user_schema.py`. Reply row: id, name, email, role, second_factor, state, invitation dates, is_self.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/schemas/accounts/test_platform_user_schema.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-06); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-07 PlatformUserListSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/accounts/platform_user_list_schema.py` - New (not in the skeleton) |
| Classes and methods | PlatformUserListSchema |
| What to do | 1. Write `PlatformUserListSchema` in `platform_user_list_schema.py`. users and next_cursor.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/schemas/accounts/test_platform_user_list_schema.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-07); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-08 PlatformUserPresenter

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/presenters/accounts/platform_user_presenter.py` - New (not in the skeleton) |
| Classes and methods | PlatformUserPresenter.present, PlatformUserPresenter.present_list |
| What to do | 1. Write `PlatformUserPresenter.present, PlatformUserPresenter.present_list` in `platform_user_presenter.py`. Whitelist; never a hash, secret, link or session value.<br>2. Whitelist the output fields; every other attribute of the source object is dropped (never a hash, secret, link or session value).<br>3. Test: an object with an extra private field comes out without it. |
| Depends on | Reuse presenter rule (EPIC-SEC-01); Reuse presenter and masking rules (EPIC-SEC-01) |
| Test first | `TC-PLT04-001-S01` (write first from the pack; they fail before the code). Test file: `backend/apps/admin_api/presenters/accounts/test_platform_user_presenter.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-08); no separate steps table |
| OWASP | A02 · AC-SEC-PLT-08-07 · Nobody, including the Super Administrator, sees the link or sets another password; the reply never carries it; A02 · AC-SEC-PLT-08-09 · The list holds name, e-mail, role and states only; e-mail masked in logs |
| Done when | the tests S01 pass; the security test `TC-PLT04-002-S04` of `AC-SEC-PLT-08-07` passes, and `@owasp A02 AC-SEC-PLT-08-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-001-S01` of `AC-SEC-PLT-08-09` passes, and `@owasp A02 AC-SEC-PLT-08-09` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-09 PlatformUserQueryService

| Row | Detail |
|---|---|
| Relative size | Medium (5 steps) |
| Files | `backend/libs/accounts/services/platform_user_query_service.py` - New (not in the skeleton). Test beside: `test_platform_user_query_service.py` |
| Classes and methods | PlatformUserQueryService.list_users, PlatformUserQueryService._state_of |
| What to do | 1. Write `PlatformUserQueryService` in `platform_user_query_service.py` with `list_users, _state_of`. test_platform_user_query_service.py beside.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.1 steps of `platform_users_router.list_users and PlatformUserQueryService.list_users` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard: platform role; Support may read; tenant credentials refused and audited. Calls: Reuse PlatformRoleDependency (EPIC-SEC-01). Control: AC-SEC-PLT-08-01.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Read platform users (tenant empty) in pages of limit, cursor. Calls: DatabaseUserRepository.list_platform.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Work out each state: Locked from the lock rule, Invite pending, Active; second factor flag. Calls: PlatformUserQueryService._state_of. Control: Locked does not count as active.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Mark the caller row is_self. Calls: PlatformUserQueryService.list_users. Control: You row has no actions.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Shape: name, e-mail, role, states, invitation dates only. Calls: PlatformUserPresenter.present_list. Control: AC-SEC-PLT-08-09. |
| Depends on | `ST-PLT04-001-BE-05`; `ST-PLT04-001-BE-08`; `ST-PLT04-001-BE-01`; `ST-PLT04-001-BE-02`; `ST-PLT04-001-BE-04`; Reuse PlatformRoleDependency (EPIC-SEC-01) |
| Test first | `TC-PLT04-001-J01`, `TC-PLT04-001-P01`, `TC-PLT04-001-J02`, `TC-PLT04-001-P02`, `TC-PLT04-001-J03`, `TC-PLT04-001-P03`, `TC-PLT04-001-J04`, `TC-PLT04-001-P04`, `TC-PLT04-001-S01` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/services/test_platform_user_query_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps of `platform_users_router.list_users and PlatformUserQueryService.list_use` |
| Done when | the tests J01, P01, J02, P02, J03, P03, J04, P04, S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_list_users_failure_undoes_all`); Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-10 get_query_service

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/apps/admin_api/dependencies/platform_users_dependency.py` - New (not in the skeleton) |
| Classes and methods | get_query_service, get_invitation_service, get_role_service, get_lock_service, require_idempotency |
| What to do | 1. Write the wiring functions `get_query_service, get_invitation_service, get_role_service, get_lock_service, require_idempotency` in `platform_users_dependency.py`. Wiring only; uses the platform guard, rate limit and repeat protection of EPIC-SEC-01.<br>2. Wiring only: build the service with its repository and ports and hand it to the router. No rule and no query here.<br>3. Use the platform guard, rate limit and repeat protection dependencies from EPIC-SEC-01; do not rebuild them. |
| Depends on | `ST-PLT04-001-BE-09` |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/dependencies/test_platform_users_dependency.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-10); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: wiring only; the answer classes are proved on the router card (same story); Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-11 platform_users_router

| Row | Detail |
|---|---|
| Relative size | Large (6 handlers) |
| Files | `backend/apps/admin_api/routers/accounts/platform_users_router.py` - New (not in the skeleton) |
| Classes and methods | platform_users_router.list_users, .add_user, .resend_invitation, .unlock_user, .change_role, .remove_user |
| What to do | 1. Add the handler(s) `list_users, add_user, resend_invitation, unlock_user, change_role, remove_user` to `platform_users_router.py`. Thin. accounts_router.py (stub) is kept for the sign-in epics.<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT04-01: GET `/admin/v1/platform-users` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 429 RATE_LIMITED).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework).<br>5. Follow the LLD 6.1 steps of `platform_users_router.list_users and PlatformUserQueryService.list_users` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard: platform role; Support may read; tenant credentials refused and audited. Calls: Reuse PlatformRoleDependency (EPIC-SEC-01). Control: AC-SEC-PLT-08-01.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Read platform users (tenant empty) in pages of limit, cursor. Calls: DatabaseUserRepository.list_platform.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Work out each state: Locked from the lock rule, Invite pending, Active; second factor flag. Calls: PlatformUserQueryService._state_of. Control: Locked does not count as active.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Mark the caller row is_self. Calls: PlatformUserQueryService.list_users. Control: You row has no actions.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Shape: name, e-mail, role, states, invitation dates only. Calls: PlatformUserPresenter.present_list. Control: AC-SEC-PLT-08-09. |
| Depends on | `ST-PLT04-001-BE-05`; `ST-PLT04-001-BE-08`; `ST-PLT04-001-BE-09`; `ST-PLT04-001-BE-06`; `ST-PLT04-001-BE-07`; `ST-PLT04-001-BE-10`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-001-J01`, `TC-PLT04-001-J02`, `TC-PLT04-001-J03`, `TC-PLT04-001-J04` in `backend/libs/accounts/services/test_platform_user_query_service.py`; P: `TC-PLT04-001-P01`, `TC-PLT04-001-P02`, `TC-PLT04-001-P03`, `TC-PLT04-001-P04` in `backend/tests/api/test_platform_user_query_001_api.py`; S: `TC-PLT04-001-S01` in `backend/tests/security/test_platform_user_query_001_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps of `platform_users_router.list_users and PlatformUserQueryService.list_use` |
| OWASP | A01 · AC-SEC-PLT-08-01 · Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A09 · AC-SEC-PLT-08-01 · The refusal of the same calls writes an audit entry (route, caller, result) |
| Done when | the tests J01, P01, J02, P02, J03, P03, J04, P04, S01 pass; the security test `TC-PLT04-002-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT04-001-J01`, `TC-PLT04-001-P01`, `TC-PLT04-001-J02`, `TC-PLT04-001-P02`, `TC-PLT04-001-J04`, `TC-PLT04-001-P04`, `TC-PLT04-001-S01`; Identifiers in the path: none (query values only, each checked by the shared validation); route still added to the hostile-input sweep; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

### ST-PLT04-001-BE-12 create_app

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/apps/admin_api/main.py` - Extend (exists in the skeleton) |
| Classes and methods | create_app (include platform_users_router) |
| What to do | 1. Add only the line that includes the router in `main.py`. One include line.<br>2. Test: the application starts and the route (or job) is listed. |
| Depends on | `ST-PLT04-001-BE-11` |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/test_main.py`; it carries story US-PLT04-001 and the criteria of the cards that use it. The card is covered by `ST-PLT04-001-BE-11`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT04-001-BE-12); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-001-BE-01` | - | supporting | `backend/libs/accounts/enums/platform_role_enum.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-001-BE-02` | - | supporting | `backend/libs/accounts/enums/platform_user_state_enum.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-001-BE-03` | - | supporting | `backend/libs/accounts/__init__.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-001-BE-04` | - | supporting | `backend/libs/accounts/repositories/user/contract.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-05` | - | supporting | `backend/libs/accounts/repositories/user/database.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-06` | - | supporting | `backend/apps/admin_api/schemas/accounts/platform_user_schema.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-07` | - | supporting | `backend/apps/admin_api/schemas/accounts/platform_user_list_schema.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-08` | AC-US-PLT04-001-05 | S01 | `backend/apps/admin_api/presenters/accounts/platform_user_presenter.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-09` | AC-US-PLT04-001-01, AC-US-PLT04-001-02, AC-US-PLT04-001-03, AC-US-PLT04-001-04, AC-US-PLT04-001-05 | J01, P01, J02, P02, J03, P03, J04, P04, S01 | `backend/libs/accounts/services/platform_user_query_service.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-10` | - | supporting | `backend/apps/admin_api/dependencies/platform_users_dependency.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-11` | AC-US-PLT04-001-01, AC-US-PLT04-001-02, AC-US-PLT04-001-03, AC-US-PLT04-001-04, AC-US-PLT04-001-05 | J01, P01, J02, P02, J03, P03, J04, P04, S01 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | 6.1 Slice A - List (US-PLT04-001, back end) |
| `ST-PLT04-001-BE-12` | - | supporting | `backend/apps/admin_api/main.py` | 6.1 Slice A - List (US-PLT04-001, back end) |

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
| 1 | DR-07 says EPIC-PLT-04 adds a read contract for open reset requests and an approve control for platform users. The LLD reserves no sub-task for it. | {blue}Raise it at sprint planning: either new ids in LLD v0.2 or move it to EPIC-LGN-01.{/blue} | - |
| 2 | TBD-PLT04-02: Whether Support sees this page and list (from ABC (decision P-D7 vs set index)). | {blue}Stand-in until it exists: Support reads the list, actions refused{/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
