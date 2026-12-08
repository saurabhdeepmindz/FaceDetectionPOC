# Sub-tasks US-TEN09-001 List the users of the tenant

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-001. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-001 List the users of the tenant (BE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S1 (6.1); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 18 cards (ST-TEN09-001-BE-01 to ST-TEN09-001-BE-18) |
| Contracts | C-TEN09-01; uses none |
| Test cases | 11 (4 security) |
| Test-pack card | ST-TEN09-001-BE-18 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-001.1 | AC-TEN-16-01 | {blue}Given an administrator, when the list is called, then each user of the tenant is returned with name, e-mail, role (Administrator or Viewer) and second-factor state (registered, not registered yet or pending).{/blue} | TC-TEN09-001-J01, TC-TEN09-001-P01 | ST-TEN09-001-BE-02, ST-TEN09-001-BE-05, ST-TEN09-001-BE-06, ST-TEN09-001-BE-07, ST-TEN09-001-BE-13, ST-TEN09-001-BE-15, ST-TEN09-001-BE-16, ST-TEN09-001-BE-01, ST-TEN09-001-BE-17 |
| TEN09-001.2 | AC-TEN-16-08 | Given a signed-in user of tenant A, when the user list is returned, then it holds users of tenant A only. | TC-TEN09-001-J02, TC-TEN09-001-P02 | ST-TEN09-001-BE-02, ST-TEN09-001-BE-13, ST-TEN09-001-BE-15, ST-TEN09-001-BE-16, ST-TEN09-001-BE-01, ST-TEN09-001-BE-06, ST-TEN09-001-BE-17 |
| TEN09-001.3 | AC-TEN-16-09 | Given a user of tenant A who changes the address or an identifier to reach tenant B's page or user, when the request arrives, then nothing of tenant B is returned and the attempt is recorded. | TC-TEN09-001-J03, TC-TEN09-001-P03 | ST-TEN09-001-BE-02, ST-TEN09-001-BE-13, ST-TEN09-001-BE-15, ST-TEN09-001-BE-16, ST-TEN09-001-BE-01, ST-TEN09-001-BE-06, ST-TEN09-001-BE-17 |
| TEN09-001.4 | AC-SEC-TEN-16-01 | Given a signed-in user of tenant A, when they call the list with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-001-S01 | ST-TEN09-001-BE-02, ST-TEN09-001-BE-18 |
| TEN09-001.5 | AC-SEC-TEN-16-03 | {blue}Given a Platform Super Admin or Platform Support user, when they call the list, then the server refuses them; platform users are managed through the platform routes only.{/blue} | TC-TEN09-001-S02 | ST-TEN09-001-BE-02, ST-TEN09-001-BE-18 |
| TEN09-001.6 | AC-SEC-TEN-16-14 | Given any reply or log of the list, when it is read, then it holds no password, no hash, no second-factor secret, no invitation link and no token; names and e-mails go only to users of the same tenant; the reply tells browsers not to store it. | TC-TEN09-001-S03 | ST-TEN09-001-BE-05, ST-TEN09-001-BE-18 |
| TEN09-001.7 | AC-SEC-TEN-16-17 | Given any failure of the list, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN09-001-S04 | ST-TEN09-001-BE-01, ST-TEN09-001-BE-18 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-01 | TC-TEN09-001-C01 | ST-TEN09-001-BE-01, ST-TEN09-001-BE-03, ST-TEN09-001-BE-04, ST-TEN09-001-BE-05, ST-TEN09-001-BE-17 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse SessionAuthenticationService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse RolePermissionPolicy (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse TenantScopeService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse AuthLinkRepository (EPIC-LGN-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port Session revoke (`revoke_user_sessions(user_id)`) | EPIC-SEC-01 / EPIC-LGN-01 | `FakeSessionRevoker` (trigger: Platform session class built) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-001-BE-15 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03 | the test file `backend/libs/accounts/services/test_tenant_user_list_service.py` itself (red) |
| 2 | ST-TEN09-001-BE-16 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03 | the test file `backend/libs/accounts/policies/test_second_factor_state_policy.py` itself (red) |
| 3 | ST-TEN09-001-BE-17 | TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-C01 | the test file `backend/tests/api/accounts/test_tenant_users_list_api.py` itself (red) |
| 4 | ST-TEN09-001-BE-18 | TC-TEN09-001-S01, TC-TEN09-001-S02, TC-TEN09-001-S03, TC-TEN09-001-S04 | the test file `backend/tests/security/accounts/test_tenant_users_read_security.py` itself (red) |
| 5 | ST-TEN09-001-BE-12 | smoke case | `backend/config/accounts.py`: AccountsSettings: invite_ttl_days (7), mail_timeout_seconds, ... |
| 6 | ST-TEN09-001-BE-07 | TC-TEN09-001-J01 | `backend/libs/accounts/policies/second_factor_state_policy.py`: SecondFactorStatePolicy: state_of(user, factor, invitation) returns ... |
| 7 | ST-TEN09-001-BE-08 | smoke case | `backend/libs/accounts/repositories/admin_user/contract.py`: AdminUserRepository (Protocol): list_by_tenant, get_in_tenant, ... |
| 8 | ST-TEN09-001-BE-10 | smoke case | `backend/libs/accounts/repositories/mfa_factor/contract.py`: MfaFactorRepository (Protocol): active_factor_user_ids(tenant_id) ... |
| 9 | ST-TEN09-001-BE-09 | smoke case | `backend/libs/accounts/repositories/admin_user/database.py`: DatabaseAdminUserRepository (parameterised, tenant filter) |
| 10 | ST-TEN09-001-BE-11 | smoke case | `backend/libs/accounts/repositories/mfa_factor/database.py`: DatabaseMfaFactorRepository: active_factor_user_ids |
| 11 | ST-TEN09-001-BE-03 | TC-TEN09-001-C01 | `backend/apps/admin_api/schemas/accounts/user_list_query_schema.py`: UserListQuerySchema: check_limit, check_cursor |
| 12 | ST-TEN09-001-BE-04 | TC-TEN09-001-C01 | `backend/apps/admin_api/schemas/accounts/user_reply_schema.py`: UserItemSchema, UserListReplySchema, InvitationItemSchema |
| 13 | ST-TEN09-001-BE-02 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03, TC-TEN09-001-S01, TC-TEN09-001-S02 | `backend/apps/admin_api/dependencies/tenant_users_scope_dependency.py`: tenant_users_scope_dependency: require_user_reader, require_user_admin |
| 14 | ST-TEN09-001-BE-05 | TC-TEN09-001-J01, TC-TEN09-001-S03, TC-TEN09-001-C01 | `backend/apps/admin_api/presenters/user_presenter.py`: UserPresenter: present_list, present_invitation (no secret, no link, ... |
| 15 | ST-TEN09-001-BE-06 | TC-TEN09-001-J01, TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03 | `backend/libs/accounts/services/tenant_user_list_service.py`: TenantUserListService: list_users |
| 16 | ST-TEN09-001-BE-01 | TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-S04, TC-TEN09-001-C01 | `backend/apps/admin_api/routers/accounts/users_router.py`: users_router: list_users (GET /admin/v1/users) |
| 17 | ST-TEN09-001-BE-14 | smoke case | `backend/apps/admin_api/main.py`: create_app: include users_router and invitation_router (two lines) |
| 18 | ST-TEN09-001-BE-13 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03 | `backend/libs/accounts/__init__.py`: export TenantUserListService, UserInviteService, UserResetService, ... |

## 5. The sub-tasks

### ST-TEN09-001-BE-01 users_router: list_users

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/accounts/users_router.py` (New; New file beside the existing `accounts_router.py` (kept; sign-in unlock of EPIC-LGN-01 may use it)) |
| Classes and methods | `users_router`: `list_users` (GET `/admin/v1/users`). Contract: C-TEN09-01 |
| What to do | 1. Create `backend/apps/admin_api/routers/accounts/users_router.py`.<br>2. Add the route function(s) `users_router`, `list_users` to `backend/apps/admin_api/routers/accounts/users_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. LLD S1, users_router.list_users, step 1: Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and the refusal audited.<br>4. LLD S1, users_router.list_users, step 2: Check `limit` and `cursor`; a tenant or user id in the query is ignored and recorded.<br>5. LLD S1, users_router.list_users, step 3: One service call.<br>6. LLD S1, users_router.list_users, step 4: Present: name or e-mail, role, second-factor state, pending invitation (status, end date); no password, hash, secret, link or token; `Cache-Control: no-store`.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-02 (`require_user_reader`); Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); ST-TEN09-001-BE-03 (`UserListQuerySchema.check_limit`); ST-TEN09-001-BE-06 (`TenantUserListService.list_users`); ST-TEN09-001-BE-05 (`UserPresenter.present_list`); ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-S04, TC-TEN09-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `users_router.list_users` (C-TEN09-01)` |
| OWASP | A05 · AC-SEC-TEN-16-17 · Any failure answers with the standard failure body, no stack, query or path |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-001-S04` of AC-SEC-TEN-16-17 pass, and `@owasp A05 AC-SEC-TEN-16-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-02 tenant_users_scope_dependency: require_user_reader, require_user_admin

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/tenant_users_scope_dependency.py` (New; folder has only .gitkeep) |
| Classes and methods | `tenant_users_scope_dependency`: `require_user_reader`, `require_user_admin` [security]. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/apps/admin_api/dependencies/tenant_users_scope_dependency.py`.<br>2. Add the guard function(s) `tenant_users_scope_dependency`, `require_user_reader`, `require_user_admin`. Read the principal from the session through the platform classes (never from the request), refuse the wrong role or tenant with the standard error, and record the refusal.<br>3. LLD S1, users_router.list_users, step 1: Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and the refusal audited.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03, TC-TEN09-001-S01, TC-TEN09-001-S02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `users_router.list_users` (C-TEN09-01)` |
| OWASP | A01 · AC-SEC-TEN-16-01 · A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded; A01 · AC-SEC-TEN-16-02 · A Viewer calling a write route directly is refused, nothing changes, the refusal is recorded; A01 · AC-SEC-TEN-16-03 · Platform Super Admin and Platform Support are refused on every tenant user route |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-001-S01` of AC-SEC-TEN-16-01, `TC-TEN09-002-S02` of AC-SEC-TEN-16-02 (in US-TEN09-002), `TC-TEN09-001-S02` of AC-SEC-TEN-16-03 pass, and `@owasp A01 AC-SEC-TEN-16-01, AC-SEC-TEN-16-02, AC-SEC-TEN-16-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 no session, 403 wrong role or platform user or other tenant, 429 limit, 5xx standard body; one test per branch, ids TC-TEN09-001-S01, TC-TEN09-001-S02, TC-TEN09-001-S03, TC-TEN09-001-S04. |

### ST-TEN09-001-BE-03 UserListQuerySchema: check_limit, check_cursor

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/accounts/user_list_query_schema.py` (New) |
| Classes and methods | `UserListQuerySchema`: `check_limit`, `check_cursor` [security]. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/apps/admin_api/schemas/accounts/user_list_query_schema.py`.<br>2. Add the schema `UserListQuerySchema`, `check_limit`, `check_cursor`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. LLD S1, users_router.list_users, step 2: Check `limit` and `cursor`; a tenant or user id in the query is ignored and recorded.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `users_router.list_users` (C-TEN09-01)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-04 UserItemSchema, UserListReplySchema, InvitationItemSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/accounts/user_reply_schema.py` (New) |
| Classes and methods | `UserItemSchema`, `UserListReplySchema`, `InvitationItemSchema`. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/apps/admin_api/schemas/accounts/user_reply_schema.py`.<br>2. Add the schema `UserItemSchema`, `UserListReplySchema`, `InvitationItemSchema`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. The LLD gives no separate steps for this file: build what the file row says (`UserItemSchema`, `UserListReplySchema`, `InvitationItemSchema`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-04 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-05 UserPresenter: present_list, present_invitation

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/user_presenter.py` (New) |
| Classes and methods | `UserPresenter`: `present_list`, `present_invitation` (no secret, no link, no-store) [security]. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/apps/admin_api/presenters/user_presenter.py`.<br>2. Add the presenter `UserPresenter`, `present_list`, `present_invitation`. It shapes the reply from the service result and holds no secret, hash, link or token.<br>3. LLD S1, users_router.list_users, step 4: Present: name or e-mail, role, second-factor state, pending invitation (status, end date); no password, hash, secret, link or token; `Cache-Control: no-store`.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-J01, TC-TEN09-001-S03, TC-TEN09-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `users_router.list_users` (C-TEN09-01)` |
| OWASP | A02 · AC-SEC-TEN-16-14 · No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-001-S03` of AC-SEC-TEN-16-14 pass, and `@owasp A02 AC-SEC-TEN-16-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-06 TenantUserListService: list_users

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/tenant_user_list_service.py` (New; Name from project structure 4.3). **Register DR-05:** `UserService` belongs to EPIC-LGN-01; this epic adds its list service beside it, not into it. The new name is Suggested. |
| Classes and methods | `TenantUserListService`: `list_users`. Contract: C-TEN09-01 (LLD says: `UserService`: `list_users`) |
| What to do | 1. Register DR-05: `UserService` belongs to EPIC-LGN-01; this epic adds its list service beside it, not into it. The new name is Suggested.<br>2. Create `backend/libs/accounts/services/tenant_user_list_service.py`.<br>3. Add the service `TenantUserListService`, `list_users`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. LLD S1, users_router.list_users, step 3: One service call.<br>5. LLD S1, TenantUserListService.list_users, step 1: Read the users of the tenant page by page.<br>6. LLD S1, TenantUserListService.list_users, step 2: Read which of them have an active second factor.<br>7. LLD S1, TenantUserListService.list_users, step 3: Read the pending invitation of each (status, end date).<br>8. LLD S1, TenantUserListService.list_users, step 4: {blue}State: pending when a pending invitation exists; registered when an active factor exists; otherwise not registered yet (Suggested; Appendix B point 6).{/blue}<br>9. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-08 (`AdminUserRepository.list_by_tenant`); ST-TEN09-001-BE-10 (`MfaFactorRepository.active_factor_user_ids`); Reuse AuthLinkRepository (EPIC-LGN-01); ST-TEN09-001-BE-07 (`SecondFactorStatePolicy.state_of`); ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-J01, TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `users_router.list_users` (C-TEN09-01)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-07 SecondFactorStatePolicy: state_of returns registered, ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/second_factor_state_policy.py` (New) |
| Classes and methods | `SecondFactorStatePolicy`: `state_of(user, factor, invitation)` returns registered, not_registered_yet, pending. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/libs/accounts/policies/second_factor_state_policy.py`.<br>2. Add the pure rule class `SecondFactorStatePolicy`, `state_of`. No database, no clock call except the shared day helper, no side effect.<br>3. LLD S1, TenantUserListService.list_users, step 1: Read the users of the tenant page by page.<br>4. LLD S1, TenantUserListService.list_users, step 2: Read which of them have an active second factor.<br>5. LLD S1, TenantUserListService.list_users, step 3: Read the pending invitation of each (status, end date).<br>6. LLD S1, TenantUserListService.list_users, step 4: {blue}State: pending when a pending invitation exists; registered when an active factor exists; otherwise not registered yet (Suggested; Appendix B point 6).{/blue}<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse AuthLinkRepository (EPIC-LGN-01); ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-J01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `TenantUserListService.list_users` and `SecondFactorStatePolicy.state_of`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-08 AdminUserRepository : list_by_tenant, get_in_tenant, create_pending, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/repositories/admin_user/contract.py` (New; Table `admin_users` from EPIC-LGN-01 (migration 0002); this epic adds the tenant-user methods) |
| Classes and methods | `AdminUserRepository` (Protocol): `list_by_tenant`, `get_in_tenant`, `create_pending`, `delete_pending`. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/libs/accounts/repositories/admin_user/contract.py`.<br>2. Add the repository contract `AdminUserRepository`, `list_by_tenant`, `get_in_tenant`, `create_pending`, `delete_pending` (Protocol): names and signatures only; the tenant comes from the caller.<br>3. LLD S1, TenantUserListService.list_users, step 1: Read the users of the tenant page by page.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-001-BE-18; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `TenantUserListService.list_users` and `SecondFactorStatePolicy.state_of`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-09 DatabaseAdminUserRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/admin_user/database.py` (New) |
| Classes and methods | `DatabaseAdminUserRepository` (parameterised, tenant filter). Contract: C-TEN09-01 |
| What to do | 1. Create `backend/libs/accounts/repositories/admin_user/database.py`.<br>2. Add the database repository `DatabaseAdminUserRepository`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>3. The LLD gives no separate steps for this file: build what the file row says (`DatabaseAdminUserRepository` (parameterised, tenant filter)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-001-BE-18; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-09 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-10 MfaFactorRepository : active_factor_user_ids

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/repositories/mfa_factor/contract.py` (New; Table `mfa_factors`; folder owned by EPIC-LGN-01, read method added here) |
| Classes and methods | `MfaFactorRepository` (Protocol): `active_factor_user_ids(tenant_id)` (read). Contract: C-TEN09-01 |
| What to do | 1. Create `backend/libs/accounts/repositories/mfa_factor/contract.py`.<br>2. Add the repository contract `MfaFactorRepository`, `active_factor_user_ids` (Protocol): names and signatures only; the tenant comes from the caller.<br>3. LLD S1, TenantUserListService.list_users, step 2: Read which of them have an active second factor.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-001-BE-18; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `TenantUserListService.list_users` and `SecondFactorStatePolicy.state_of`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-11 DatabaseMfaFactorRepository: active_factor_user_ids

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/mfa_factor/database.py` (New) |
| Classes and methods | `DatabaseMfaFactorRepository`: `active_factor_user_ids`. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/libs/accounts/repositories/mfa_factor/database.py`.<br>2. Add the database repository `DatabaseMfaFactorRepository`, `active_factor_user_ids`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>3. LLD S1, TenantUserListService.list_users, step 2: Read which of them have an active second factor.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-10 (`MfaFactorRepository.active_factor_user_ids`); ST-TEN09-001-BE-18 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-001-BE-18; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `TenantUserListService.list_users` and `SecondFactorStatePolicy.state_of`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-12 AccountsSettings: invite_ttl_days , mail_timeout_seconds, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/accounts.py` (New; `config/` has only .gitkeep) |
| Classes and methods | `AccountsSettings`: `invite_ttl_days` (7), `mail_timeout_seconds`, `invite_per_minute`, `reset_per_minute`, `redeem_per_minute`. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/config/accounts.py`.<br>2. Add the settings `AccountsSettings`, `invite_ttl_days`, `mail_timeout_seconds`, `invite_per_minute`, `reset_per_minute`, `redeem_per_minute` with the stated defaults, read from the environment; no secret in code.<br>3. The LLD gives no separate steps for this file: build what the file row says (`AccountsSettings`: `invite_ttl_days` (7), `mail_timeout_seconds`, `invite_per_minute`, `reset_per_minute`, `redeem_per_minute`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-001-BE-18; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-12 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-13 export TenantUserListService, UserInviteService, UserResetService, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/__init__.py` (Extend (exists, skeleton)) |
| Classes and methods | export `TenantUserListService`, `UserInviteService`, `UserResetService`, `InvitationService`, `InvitationRedeemService`, ports (public door, B17). Contract: C-TEN09-01 |
| What to do | 1. Extend `backend/libs/accounts/__init__.py`.<br>2. Extend the public door: add the exports the LLD names (B17) and nothing else.<br>3. LLD S1, users_router.list_users, step 3: One service call.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-06 (`TenantUserListService.list_users`); ST-TEN09-001-BE-18 (tests written first) |
| Test first | From the test pack ST-TEN09-001-BE-18: TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `users_router.list_users` (C-TEN09-01)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-14 create_app: include users_router and invitation_router

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` (Extend (exists, skeleton). `create_app` raises NotImplementedError today) |
| Classes and methods | `create_app`: include `users_router` and `invitation_router` (two lines). Contract: C-TEN09-01 |
| What to do | 1. Extend `backend/apps/admin_api/main.py`.<br>2. Extend `create_app`: add the include or register lines the LLD names. Order matters where paths overlap.<br>3. The LLD gives no separate steps for this file: build what the file row says (`create_app`: include `users_router` and `invitation_router` (two lines)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-18 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-001-BE-18; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-14 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-15 test_tenant_user_list_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_tenant_user_list_service.py` (New). **Register DR-05:** Test file follows the renamed list service (see ST-TEN09-001-BE-06). |
| Classes and methods | `TestTenantUserListService` (tenant only, three states, pending row). Contract: C-TEN09-01 (LLD says: `TestUserService` (tenant only, three states, pending row)) |
| What to do | 1. Register DR-05: Test file follows the renamed list service (see ST-TEN09-001-BE-06).<br>2. Create `backend/libs/accounts/services/test_tenant_user_list_service.py` (New) before any code card is started.<br>3. Write these cases, red first: tenant only, three states, pending row.<br>4. Name each case with its id: TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03.<br>5. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>6. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03. Pack card: ST-TEN09-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-15 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-16 test_second_factor_state_policy.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/test_second_factor_state_policy.py` (New) |
| Classes and methods | `TestSecondFactorStatePolicy`. Contract: C-TEN09-01 |
| What to do | 1. Create `backend/libs/accounts/policies/test_second_factor_state_policy.py` (New) before any code card is started.<br>2. Write these cases, red first: `TestSecondFactorStatePolicy`.<br>3. Name each case with its id: TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03. Pack card: ST-TEN09-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-16 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-17 test_tenant_users_list_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/accounts/test_tenant_users_list_api.py` (New) |
| Classes and methods | `TestTenantUsersListApi` (P: list, no-store, empty tenant). Contract: C-TEN09-01 |
| What to do | 1. Create `backend/tests/api/accounts/test_tenant_users_list_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: list, no-store, empty tenant.<br>3. Name each case with its id: TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-C01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-C01. Pack card: ST-TEN09-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-17 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-001-BE-18 test_tenant_users_read_security.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/accounts/test_tenant_users_read_security.py` (New) |
| Classes and methods | `TestTenantUsersReadSecurity` (S: tenant swap, platform user, no secrets, failure body). Contract: C-TEN09-01 |
| What to do | 1. Create `backend/tests/security/accounts/test_tenant_users_read_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: tenant swap, platform user, no secrets, failure body.<br>3. Name each case with its id: TC-TEN09-001-S01, TC-TEN09-001-S02, TC-TEN09-001-S03, TC-TEN09-001-S04.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-001-S01, TC-TEN09-001-S02, TC-TEN09-001-S03, TC-TEN09-001-S04. Pack card: ST-TEN09-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN09-001-BE-18 |
| OWASP | A01 · AC-SEC-TEN-16-01 · proves the control built in ST-TEN09-001-BE-02: A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded; A01 · AC-SEC-TEN-16-03 · proves the control built in ST-TEN09-001-BE-02: Platform Super Admin and Platform Support are refused on every tenant user route; A02 · AC-SEC-TEN-16-14 · proves the control built in ST-TEN09-001-BE-05: No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list; A05 · AC-SEC-TEN-16-17 · proves the control built in ST-TEN09-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-001-J01, TC-TEN09-001-P01, TC-TEN09-001-J02, TC-TEN09-001-P02, TC-TEN09-001-J03, TC-TEN09-001-P03, TC-TEN09-001-S01, TC-TEN09-001-S02, TC-TEN09-001-S03, TC-TEN09-001-S04, TC-TEN09-001-C01); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-001-BE-01 | TEN09-001.1, TEN09-001.2, TEN09-001.3, TEN09-001.7, C-TEN09-01 | TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-S04, TC-TEN09-001-C01 | `backend/apps/admin_api/routers/accounts/users_router.py` | S1 (6.1) |
| ST-TEN09-001-BE-02 | TEN09-001.1, TEN09-001.2, TEN09-001.3, TEN09-001.4, TEN09-001.5 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03, TC-TEN09-001-S01, TC-TEN09-001-S02 | `backend/apps/admin_api/dependencies/tenant_users_scope_dependency.py` | S1 (6.1) |
| ST-TEN09-001-BE-03 | C-TEN09-01 | TC-TEN09-001-C01 | `backend/apps/admin_api/schemas/accounts/user_list_query_schema.py` | S1 (6.1) |
| ST-TEN09-001-BE-04 | C-TEN09-01 | TC-TEN09-001-C01 | `backend/apps/admin_api/schemas/accounts/user_reply_schema.py` | S1 (6.1) |
| ST-TEN09-001-BE-05 | TEN09-001.1, TEN09-001.6, C-TEN09-01 | TC-TEN09-001-J01, TC-TEN09-001-S03, TC-TEN09-001-C01 | `backend/apps/admin_api/presenters/user_presenter.py` | S1 (6.1) |
| ST-TEN09-001-BE-06 | TEN09-001.1, TEN09-001.2, TEN09-001.3 | TC-TEN09-001-J01, TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03 | `backend/libs/accounts/services/tenant_user_list_service.py` | S1 (6.1) |
| ST-TEN09-001-BE-07 | TEN09-001.1 | TC-TEN09-001-J01 | `backend/libs/accounts/policies/second_factor_state_policy.py` | S1 (6.1) |
| ST-TEN09-001-BE-08 | - | - | `backend/libs/accounts/repositories/admin_user/contract.py` | S1 (6.1) |
| ST-TEN09-001-BE-09 | - | - | `backend/libs/accounts/repositories/admin_user/database.py` | S1 (6.1) |
| ST-TEN09-001-BE-10 | - | - | `backend/libs/accounts/repositories/mfa_factor/contract.py` | S1 (6.1) |
| ST-TEN09-001-BE-11 | - | - | `backend/libs/accounts/repositories/mfa_factor/database.py` | S1 (6.1) |
| ST-TEN09-001-BE-12 | - | - | `backend/config/accounts.py` | S1 (6.1) |
| ST-TEN09-001-BE-13 | TEN09-001.1, TEN09-001.2, TEN09-001.3 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03 | `backend/libs/accounts/__init__.py` | S1 (6.1) |
| ST-TEN09-001-BE-14 | - | - | `backend/apps/admin_api/main.py` | S1 (6.1) |
| ST-TEN09-001-BE-15 | TEN09-001.1, TEN09-001.2, TEN09-001.3 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03 | `backend/libs/accounts/services/test_tenant_user_list_service.py` | S1 (6.1) |
| ST-TEN09-001-BE-16 | TEN09-001.1, TEN09-001.2, TEN09-001.3 | TC-TEN09-001-J01, TC-TEN09-001-J02, TC-TEN09-001-J03 | `backend/libs/accounts/policies/test_second_factor_state_policy.py` | S1 (6.1) |
| ST-TEN09-001-BE-17 | TEN09-001.1, TEN09-001.2, TEN09-001.3, C-TEN09-01 | TC-TEN09-001-P01, TC-TEN09-001-P02, TC-TEN09-001-P03, TC-TEN09-001-C01 | `backend/tests/api/accounts/test_tenant_users_list_api.py` | S1 (6.1) |
| ST-TEN09-001-BE-18 | TEN09-001.4, TEN09-001.5, TEN09-001.6, TEN09-001.7 | TC-TEN09-001-S01, TC-TEN09-001-S02, TC-TEN09-001-S03, TC-TEN09-001-S04 | `backend/tests/security/accounts/test_tenant_users_read_security.py` | S1 (6.1) |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists; until then build from the LLD steps named on the card, and copy the pseudo-code into the file when it arrives.
- Test first: write the cases of the test-pack card as red tests, then build.
- Update the LLD with the code in the same change; `@status` goes pseudo -> elaborated -> built.
- Where the decision register differs from the LLD, the register wins; the card says which DR.
- No password, hash, token, link or secret in any log or reply; the secure coding baseline applies to every card.
- Reuse the platform class named on the card; never rebuild it.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Appendix B point 6: the three second-factor states are not defined | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. | Open |
| 2 | Appendix B point 1: Viewer rights on this page | Point 1: Viewer may read the list by the API; the menu hides this page; Viewer sees `ReadOnlyNotice` and no write control if the page is reached. | Open |
| 3 | ST-TEN09-001-BE-06: The register gives no name for the list service (LLD says `UserService` in `user_service.py`). | Use `TenantUserListService` until the LGN-01 LLD v0.2 fixes `UserService`. | Open |
| 4 | Register DR-05 over the LLD: ST-TEN09-001-BE-06: LLD says `backend/libs/accounts/services/user_service.py`, the register gives `backend/libs/accounts/services/tenant_user_list_service.py` | {blue}`UserService` belongs to EPIC-LGN-01; this epic adds its list service beside it, not into it. The new name is Suggested.{/blue} | Decided by register DR-05 |
| 5 | Register DR-05 over the LLD: ST-TEN09-001-BE-15: LLD says `backend/libs/accounts/services/test_user_service.py`, the register gives `backend/libs/accounts/services/test_tenant_user_list_service.py` | {blue}Test file follows the renamed list service (see ST-TEN09-001-BE-06).{/blue} | Decided by register DR-05 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-001 (18 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
