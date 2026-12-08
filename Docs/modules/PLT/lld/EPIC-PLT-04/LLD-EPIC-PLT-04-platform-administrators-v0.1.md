# LLD EPIC-PLT-04 Platform administrators

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026


## 1. Purpose, scope and status

This LLD turns EPIC-PLT-04 into files, classes, methods and reserved sub-task ids. It covers the screen PLT-08 Platform Administrator Users (IA 01): list, add with a one-time invitation, send again, unlock, change role, remove, the rule that one active Super Administrator always remains, and the record of every platform administrator action.

| Item | Count or value |
|---|---|
| Stories | 16 (BE 7, FE 7, INT 2) |
| Contracts | 7 owned here (C-PLT04-01 to C-PLT04-07); C-PLT04-07 is internal (no screen) |
| Screens and states | 1 screen, 4 HF states (main, add-user, invite-pending, unlock-confirmation) plus a Support variant and the blocked-change message |
| Slices | 10 (6.0 foundation, then 6.1 to 6.9) |
| Reserved sub-tasks | 62 (one per file row) |
| Sources | Epic v0.1, stories v0.1, HLD v0.9 with annexes C, D and G, security baseline v0.1, project structure v0.2 |
| Status | Draft for review. Blue text is Suggested - to confirm. |

The letter J in the test plan means a back-end unit test (written with pytest). Other letters: P API, E end-to-end, C contract, S security, V front-end unit (Vitest), UX one case per screen state.


## 2. Approach in plain words

- Reuse first. Guards, validation, audit writer, rate limit, repeat protection, session ending, the lock rule, the invitation and the e-mail call come from EPIC-SEC-01 and EPIC-LGN-01. This epic adds only the rules of the screen.
- Thin router: guard, schema, one service call. Each change is one unit of work: change, session end where needed, audit entry together or not at all.
- Small services. The structure document names one `user_service.py`, and EPIC-SEC-01 also lists `UserService`. To stay under 250 lines and to avoid a clash, this epic adds four small services next to it (query, invitation, role, lock) and calls the platform one where it exists (open point 1).
- One owner per contract; all seven are owned here.
- The last-Super-Administrator rule runs inside the unit of work after the active Super Administrator rows are locked; any error in the rule refuses the change (fail closed).
- Assume, never block. The lock rule, invitation, e-mail service and the audit read screen are reached through ports with stand-ins (section 8).


## 3. Reuse and change register

| Item | Platform or domain | Action | Where | Note |
|---|---|---|---|---|
| PlatformRoleDependency (Super Administrator for changes, Support may read) | Platform (EPIC-SEC-01) | Reuse | apps/admin_api/dependencies | Wired in platform_users_dependency.py |
| RolePermissionPolicy, SessionAuthenticationService (ends sessions), RateLimitService, repeat protection, shared validation, standard failure body, outside-call client, masking | Platform (EPIC-SEC-01) | Reuse | libs/access, libs/cache, libs/common | No change |
| AuditService | Platform (EPIC-SEC-01) | Reuse | libs/audit/services | Wrapped by PlatformAuditRecorder (epic-specific) |
| AccountLockPolicy (the lock rule and its release) | Domain (EPIC-LGN-01) | Reuse | libs/accounts/policies | Not copied |
| Invitation service, set-password page | Domain (EPIC-LGN-01) | Reuse through InvitationIssuerPort | libs/accounts | Stand-in until built |
| UserRepository and the user model | Domain (EPIC-LGN-01 first) | Extend (six methods) or New | libs/accounts/repositories/user | Platform users: tenant_id empty |
| UserService of EPIC-SEC-01 | Platform | Reuse for the role apply rule; not extended | libs/accounts/services/user_service.py | Four epic services added beside it |
| platform_users_router.py | Domain admin_api | New | routers/accounts | accounts_router.py stub kept |
| platform_audit_router.py and PlatformAuditReadService | Domain | New (internal) | routers/accounts, libs/audit | Needs a decision, open point 2 |
| create_super_admin_command.py | Foundation / EPIC-LGN-01 | Not built here | apps/control_panel/commands | Pre-requisite: first Super Administrator and the recovery route |
| features/users (platform screen) | Domain front end | New components in the existing folder | frontend/src/features/users | Shared with EPIC-TEN-09 |
| PlatformShell, hf tokens port | Platform front end | Reuse | components/layout, tokens | Built once for IA 01 |
| Pill | Platform front end | New if absent | components/ui | Shared with EPIC-PLT-03 |
| admin_users unique e-mail for platform users | Data | New index | migrations | Epic open point 11 |
| admin_invitations table | Data | Owned by EPIC-LGN-01 (not in Annex C) | migrations | Reached through the port; note in open point 6 |


## 4. Architecture


### 4.1 Back end

```mermaid
flowchart LR
  UI[Console PLT-08] --> RT[platform_users_router]
  RT --> G[Platform guard EPIC-SEC-01]
  RT --> Q[PlatformUserQueryService]
  RT --> I[PlatformUserInvitationService]
  RT --> RS[PlatformUserRoleService]
  RT --> LK[PlatformUserLockService]
  I --> INV[InvitationIssuerPort EPIC-LGN-01]
  I --> ML[InvitationMailService] --> OC[Outside-call client EPIC-SEC-01]
  RS --> POL[LastSuperAdminPolicy]
  RS --> SES[SessionRevocationPort EPIC-SEC-01]
  LK --> ALP[AccountLockPolicy EPIC-LGN-01]
  Q --> UR[(UserRepository admin_users)]
  I --> UR
  RS --> UR
  LK --> UR
  I --> AUD[PlatformAuditRecorder]
  RS --> AUD
  LK --> AUD
  AUD --> AS[AuditService EPIC-SEC-01]
  UI2[Audit view not drawn] -.-> RA[platform_audit_router] --> AR[PlatformAuditReadService]
```


### 4.2 Status of a platform user

```mermaid
stateDiagram-v2
  [*] --> InvitePending: add user (one-time link, 7 days)
  InvitePending --> InvitePending: send again (earlier link cancelled)
  InvitePending --> Active: password set and second factor registered (EPIC-LGN-01)
  Active --> Locked: five wrong sign-ins (EPIC-LGN-01)
  Locked --> Active: unlock by another Super Administrator
  Active --> Deactivated: remove
  Locked --> Deactivated: remove
  InvitePending --> Deactivated: remove
  Deactivated --> [*]
```

A Locked user does not count as an active Super Administrator. A Deactivated user keeps the name in older audit entries.


### 4.3 Front end folders

```mermaid
flowchart TB
  A1["app/platform/administration/platformusers/page.tsx"] --> RT[PlatformUsersRoute] --> PG[PlatformUsersPage]
  PG --> TB[PlatformUsersTable] --> RS[RoleSelect]
  PG --> DL[InviteUserDialog, UnlockDialog, ConfirmChangeDialog]
  PG --> HK[usePlatformUsers and action hooks] --> SV[users.service.ts] --> API[lib/api-client.ts]
```


## 5. Data

Tables are in HLD Annex C: admin_users, admin_sessions, admin_audit_log; invitations belong to EPIC-LGN-01. The schema is not repeated.

| Story | Table or record | Read / write | Columns or note |
|---|---|---|---|
| US-PLT04-001 | admin_users | read | tenant empty, name, email, role, status, second-factor flag, invitation dates |
| US-PLT04-002 | admin_users | write | tenant empty, name, email, role, status |
| US-PLT04-002 | admin_invitations | write | hashed one-time value, expiry, user |
| US-PLT04-002 | admin_audit_log | write |  |
| US-PLT04-003 | admin_invitations | write | old value cancelled, new hashed value, expiry |
| US-PLT04-003 | admin_audit_log | write |  |
| US-PLT04-004 | admin_users | write | status, failed-attempt count |
| US-PLT04-004 | admin_audit_log | write |  |
| US-PLT04-005 | admin_users | write | role |
| US-PLT04-005 | admin_audit_log | write |  |
| US-PLT04-006 | admin_users | write | deactivated, not deleted |
| US-PLT04-006 | admin_sessions | write | ended |
| US-PLT04-006 | admin_audit_log | write |  |
| US-PLT04-007 | admin_audit_log | write and read | user, time, action, target, result |
| US-PLT04-015 | admin_users | read |  |
| US-PLT04-015 | admin_invitations | read |  |
| US-PLT04-015 | admin_audit_log | read |  |
| US-PLT04-016 | admin_audit_log | read in the test |  |


## 6. Slices


### 6.0 Foundation (shared, thin)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-001-BE-01 | `backend/libs/accounts/enums/platform_role_enum.py` | New | PlatformRole (SUPER_ADMIN, VIEW_ONLY_SUPPORT) | US-PLT04-001 | - | Values super_admin and view_only_support (10001, 10002). |
| ST-PLT04-001-BE-02 | `backend/libs/accounts/enums/platform_user_state_enum.py` | New | PlatformUserState (ACTIVE, LOCKED, INVITE_PENDING, DEACTIVATED) | US-PLT04-001 | - | DEACTIVATED is the removed state (open point 4). |
| ST-PLT04-007-BE-01 | `backend/libs/audit/enums/platform_audit_action_enum.py` | New (extend audit lib) | PlatformAuditAction (USER_ADDED, INVITATION_RESENT, USER_UNLOCKED, ROLE_CHANGED, USER_REMOVED, REFUSED, ...) | US-PLT04-007 | C-PLT04-07 | This epic names the events; the other platform epics add theirs. |
| ST-PLT04-002-BE-01 | `backend/libs/accounts/ports/invitation_issuer_port.py` | New (port) | InvitationIssuerPort.issue, InvitationIssuerPort.cancel_open | US-PLT04-002 | C-PLT04-02 | Filled by the invitation service of EPIC-LGN-01; stand-in in invitation_fakes.py. |
| ST-PLT04-002-BE-02 | `backend/libs/accounts/ports/invitation_mail_port.py` | New (port) | InvitationMailPort.send_invitation | US-PLT04-002 | C-PLT04-02 | E-mail service INT-04; stand-in FakeInvitationMail. |
| ST-PLT04-006-BE-01 | `backend/libs/accounts/ports/session_revocation_port.py` | New (port) | SessionRevocationPort.end_all_for_user | US-PLT04-006 | C-PLT04-06 | Filled by SessionAuthenticationService of EPIC-SEC-01. |
| ST-PLT04-002-BE-03 | `backend/libs/accounts/errors/email_in_use_exception.py` | New | EmailInUseException | US-PLT04-002 | C-PLT04-02 | 409 EMAIL_IN_USE. |
| ST-PLT04-002-BE-04 | `backend/libs/accounts/errors/mail_unavailable_exception.py` | New | MailUnavailableException | US-PLT04-002 | C-PLT04-02 | 503; unit of work undone. |
| ST-PLT04-003-BE-01 | `backend/libs/accounts/errors/not_pending_exception.py` | New | NotPendingException | US-PLT04-003 | C-PLT04-03 | 409 NOT_PENDING. |
| ST-PLT04-004-BE-01 | `backend/libs/accounts/errors/self_change_exception.py` | New | SelfChangeException | US-PLT04-004 | C-PLT04-04 | 409 SELF_CHANGE. |
| ST-PLT04-005-BE-01 | `backend/libs/accounts/errors/last_super_admin_exception.py` | New | LastSuperAdminException | US-PLT04-005 | C-PLT04-05 | 409 LAST_SUPER_ADMIN, message This change is not allowed. |
| ST-PLT04-001-BE-03 | `backend/libs/accounts/__init__.py` | Extend (exists, empty) | __all__ (public door) | US-PLT04-001 | - | B17: exports the four platform user services, ports and enums. |
| ST-PLT04-008-FE-01 | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css)` | Reuse (IA 01 port, built once; see EPIC-PLT-03 6.0) | design tokens, base styles | US-PLT04-008 | - | If not yet ported, this sub-task does it. |
| ST-PLT04-008-FE-02 | `frontend/src/components/layout/PlatformShell/PlatformShell.tsx` | Reuse | PlatformShell | US-PLT04-008 | - | Frame; not drawn here. |
| ST-PLT04-008-FE-03 | `frontend/src/components/ui/Pill/Pill.tsx` | New if absent | Pill | US-PLT04-008 | - | State labels. Shared with EPIC-PLT-03. |
| ST-PLT04-008-FE-04 | `frontend/src/constants/addressMap.ts` | Extend if present | ROUTES.platformUsers | US-PLT04-008 | - | /administration/platformusers (F18). |

HF fidelity (once for IA 01): stylesheet port and PlatformShell as in EPIC-PLT-03 section 6.0; whichever epic is built first does the port. The pseudo-code header of every front-end file carries `@hf PLT-08`.


### 6.1 Slice A - List (US-PLT04-001, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-001-BE-04 | `backend/libs/accounts/repositories/user/contract.py` | Extend (repository of EPIC-LGN-01; new if not built) | UserRepository (Protocol): add methods list_platform, get, find_platform_by_email, lock_active_super_admins, set_role, set_status | US-PLT04-001 | - | Platform users have tenant_id empty. |
| ST-PLT04-001-BE-05 | `backend/libs/accounts/repositories/user/database.py` | Extend (same) | DatabaseUserRepository.list_platform, .get, .find_platform_by_email, .lock_active_super_admins, .set_role, .set_status | US-PLT04-001 | - | lock_active_super_admins = SELECT ... FOR UPDATE on active Super Administrator rows. |
| ST-PLT04-001-BE-06 | `backend/apps/admin_api/schemas/accounts/platform_user_schema.py` | New | PlatformUserSchema | US-PLT04-001 | C-PLT04-01 | Reply row: id, name, email, role, second_factor, state, invitation dates, is_self. |
| ST-PLT04-001-BE-07 | `backend/apps/admin_api/schemas/accounts/platform_user_list_schema.py` | New | PlatformUserListSchema | US-PLT04-001 | C-PLT04-01 | users and next_cursor. |
| ST-PLT04-001-BE-08 | `backend/apps/admin_api/presenters/accounts/platform_user_presenter.py` | New | PlatformUserPresenter.present, PlatformUserPresenter.present_list | US-PLT04-001 | C-PLT04-01 | Whitelist; never a hash, secret, link or session value. |
| ST-PLT04-001-BE-09 | `backend/libs/accounts/services/platform_user_query_service.py` | New | PlatformUserQueryService.list_users, PlatformUserQueryService._state_of | US-PLT04-001 | C-PLT04-01 | test_platform_user_query_service.py beside. |
| ST-PLT04-001-BE-10 | `backend/apps/admin_api/dependencies/platform_users_dependency.py` | New | get_query_service, get_invitation_service, get_role_service, get_lock_service, require_idempotency | US-PLT04-001 | C-PLT04-01 | Wiring only; uses the platform guard, rate limit and repeat protection of EPIC-SEC-01. |
| ST-PLT04-001-BE-11 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | New (users_router.py named in structure doc) | platform_users_router.list_users, .add_user, .resend_invitation, .unlock_user, .change_role, .remove_user | US-PLT04-001 | C-PLT04-01 to 06 | Thin. accounts_router.py (stub) is kept for the sign-in epics. |
| ST-PLT04-001-BE-12 | `backend/apps/admin_api/main.py` | Extend (skeleton stub) | create_app (include platform_users_router) | US-PLT04-001 | C-PLT04-01 | One include line. |

| Step | What happens (platform_users_router.list_users and PlatformUserQueryService.list_users) | Calls | Control |
|---|---|---|---|
| 1 | Guard: platform role; Support may read; tenant credentials refused and audited | Reuse PlatformRoleDependency (EPIC-SEC-01) | AC-SEC-PLT-08-01 |
| 2 | Read platform users (tenant empty) in pages of limit, cursor | DatabaseUserRepository.list_platform |  |
| 3 | Work out each state: Locked from the lock rule, Invite pending, Active; second factor flag | PlatformUserQueryService._state_of | Locked does not count as active |
| 4 | Mark the caller row is_self | PlatformUserQueryService.list_users | You row has no actions |
| 5 | Shape: name, e-mail, role, states, invitation dates only | PlatformUserPresenter.present_list | AC-SEC-PLT-08-09 |


### 6.2 Slice B - Add and invite (US-PLT04-002, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-002-BE-05 | `backend/apps/admin_api/schemas/accounts/platform_user_create_schema.py` | New (reuses EPIC-SEC-01 shared validation) | PlatformUserCreateSchema.validate_fields | US-PLT04-002 | C-PLT04-02 | name 1 to 100, e-mail at most 254, role one of two. |
| ST-PLT04-002-BE-06 | `backend/migrations/versions/<rev>_platform_user_email_unique.py` | New | upgrade, downgrade | US-PLT04-002 | C-PLT04-02 | Unique index on lower(email) where tenant_id is null (open point 11 of the epic). |
| ST-PLT04-002-BE-07 | `backend/libs/accounts/services/platform_user_invitation_service.py` | New | PlatformUserInvitationService.add_user, PlatformUserInvitationService.resend_invitation | US-PLT04-002 | C-PLT04-02, C-PLT04-03 | test_platform_user_invitation_service.py beside. Each method one unit of work. |
| ST-PLT04-007-BE-02 | `backend/libs/audit/services/platform_audit_recorder.py` | New (wraps AuditService) | PlatformAuditRecorder.record_action | US-PLT04-007 | C-PLT04-07 | who, action, target (masked), result; used by every service of this epic. |
| ST-PLT04-002-BE-08 | `backend/libs/accounts/services/invitation_mail_service.py` | New | InvitationMailService.send_invitation | US-PLT04-002 | C-PLT04-02 | Fills InvitationMailPort through the outside-call client of EPIC-SEC-01 (timeout, back-off, stop). |

| Step | What happens (PlatformUserInvitationService.add_user) | Calls | Control |
|---|---|---|---|
| 1 | Guard: Super Administrator only; Idempotency-Key checked (same key, same result) | Reuse PlatformRoleDependency, repeat protection (EPIC-SEC-01) | AC-SEC-PLT-08-01, 06 |
| 2 | Validate name, e-mail, role | PlatformUserCreateSchema.validate_fields | AC-SEC-PLT-08-05 |
| 3 | Refuse a used e-mail (case ignored; empty tenant counts as one value) | DatabaseUserRepository.find_platform_by_email | EmailInUseException |
| 4 | Open one unit of work: create the user (Invite pending, second factor Not registered) | DatabaseUserRepository (add) | AC-SEC-PLT-08-13 |
| 5 | Issue the one-time invitation, only a hash stored, valid 7 days | InvitationIssuerPort.issue | AC-SEC-PLT-08-07 |
| 6 | Write the audit entry | PlatformAuditRecorder.record_action | AC-SEC-PLT-08-10 |
| 7 | Send the e-mail to the typed address; on failure undo all and answer 503 | InvitationMailService.send_invitation | AC-SEC-PLT-08-11 |
| 8 | Commit and return the user without link or password | PlatformUserPresenter.present | AC-SEC-PLT-08-09 |

```mermaid
sequenceDiagram
  participant U as InviteUserDialog
  participant R as platform_users_router.add_user
  participant S as PlatformUserInvitationService
  participant I as InvitationIssuerPort
  participant A as PlatformAuditRecorder
  participant M as InvitationMailService
  U->>R: POST /admin/v1/platform-users (name, email, role)
  R->>S: add_user(body, actor)
  S->>S: validate, check e-mail unused
  S->>I: issue(user, 7 days)
  S->>A: record_action(USER_ADDED)
  S->>M: send_invitation(typed address)
  alt mail fails
    M-->>S: MailUnavailableException
    S-->>R: undo unit of work, 503
  else sent
    S-->>R: commit, user
    R-->>U: 201 invite_pending
  end
```


### 6.3 Slice C - Send again (US-PLT04-003, back end)

Same files as slice B (`PlatformUserInvitationService.resend_invitation`, router, mail service, audit recorder); no new file. Reserved sub-tasks of this story are in the table below (they point to the same classes).

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-003-BE-02 | `backend/libs/accounts/services/platform_user_invitation_service.py` | Same file as the add_user row | PlatformUserInvitationService.resend_invitation (method row) | US-PLT04-003 | C-PLT04-03 | Kept as its own sub-task so the test and the code are tracked per story. |
| ST-PLT04-003-BE-03 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | Same file as slice A router | platform_users_router.resend_invitation (method row) | US-PLT04-003 | C-PLT04-03 | Path takes user_id as a UUID; no body. |

| Step | What happens (resend_invitation) | Calls | Control |
|---|---|---|---|
| 1 | Guard and UUID check before any lookup | Reuse PlatformRoleDependency (EPIC-SEC-01) | AC-SEC-PLT-08-01 |
| 2 | Read the user; refuse unless Invite pending (409 NOT_PENDING) | DatabaseUserRepository.get | NotPendingException |
| 3 | Check the resend limit (suggested 3 per hour per user) | Reuse RateLimitService (EPIC-SEC-01) | AC-SEC-PLT-08-06 |
| 4 | One unit of work: cancel the earlier link, issue a new one, audit entry | InvitationIssuerPort.cancel_open, .issue, PlatformAuditRecorder.record_action | Only the newest link works |
| 5 | Send to the stored address; undo on failure | InvitationMailService.send_invitation | AC-SEC-PLT-08-11 |


### 6.4 Slice D - Unlock (US-PLT04-004, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-004-BE-02 | `backend/libs/accounts/services/platform_user_lock_service.py` | New | PlatformUserLockService.unlock | US-PLT04-004 | C-PLT04-04 | Calls AccountLockPolicy of EPIC-LGN-01; test_platform_user_lock_service.py beside. |

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-004-BE-03 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | Same file as slice A router | platform_users_router.unlock_user (method row) | US-PLT04-004 | C-PLT04-04 | No body; user_id UUID. |

| Step | What happens (PlatformUserLockService.unlock) | Calls | Control |
|---|---|---|---|
| 1 | Guard (Super Administrator); refuse unlocking yourself (409 SELF_CHANGE) | Reuse PlatformRoleDependency (EPIC-SEC-01) | AC-SEC-PLT-08-01 |
| 2 | Read the target; if not locked answer 200 with no change | DatabaseUserRepository.get | AC-SEC-PLT-08-08 |
| 3 | One unit of work: release the lock (state Active, failed count zero); password and second factor untouched | Reuse AccountLockPolicy (EPIC-LGN-01) | AC-SEC-PLT-08-08 |
| 4 | Audit entry with who and when | PlatformAuditRecorder.record_action | AC-SEC-PLT-08-10 |


### 6.5 Slice E - Change role (US-PLT04-005, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-005-BE-02 | `backend/libs/accounts/policies/last_super_admin_policy.py` | New | LastSuperAdminPolicy.assert_allowed | US-PLT04-005 | C-PLT04-05, C-PLT04-06 | Fails closed: any error refuses. |
| ST-PLT04-005-BE-03 | `backend/apps/admin_api/schemas/accounts/platform_user_role_schema.py` | New | PlatformUserRoleSchema.validate_role | US-PLT04-005 | C-PLT04-05 | Body holds only role; nothing else is read. |
| ST-PLT04-005-BE-04 | `backend/libs/accounts/services/platform_user_role_service.py` | New | PlatformUserRoleService.change_role, PlatformUserRoleService.remove_user | US-PLT04-005 | C-PLT04-05, C-PLT04-06 | test_platform_user_role_service.py beside. |

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-005-BE-05 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | Same file as slice A router | platform_users_router.change_role (method row) | US-PLT04-005 | C-PLT04-05 | PATCH; path user_id, body role only. |

| Step | What happens (PlatformUserRoleService.change_role) | Calls | Control |
|---|---|---|---|
| 1 | Guard; the body holds only role, one of two values; the target is not the caller | PlatformUserRoleSchema.validate_role | AC-SEC-PLT-08-04 |
| 2 | Open a unit of work and lock the active Super Administrator rows | DatabaseUserRepository.lock_active_super_admins | AC-SEC-PLT-08-03 |
| 3 | Ask whether at least one active Super Administrator remains; an error refuses | LastSuperAdminPolicy.assert_allowed | AC-SEC-PLT-08-12 |
| 4 | Save the role; the role is read from the store on every request | DatabaseUserRepository.set_role | AC-SEC-PLT-08-02 |
| 5 | Audit entry with who, what, when, result | PlatformAuditRecorder.record_action | AC-SEC-PLT-08-10 |

```mermaid
sequenceDiagram
  participant A as Super Admin A
  participant B as Super Admin B
  participant S as PlatformUserRoleService
  participant DB as UserRepository
  A->>S: change_role(B, support)
  B->>S: change_role(A, support)
  S->>DB: lock_active_super_admins (A txn)
  Note over S,DB: B txn waits for the lock
  S->>S: LastSuperAdminPolicy: A stays, allowed
  S->>DB: set_role(B), commit
  S->>DB: lock_active_super_admins (B txn, now only A)
  S->>S: policy: demoting A leaves none, refused (409)
```


### 6.6 Slice F - Remove (US-PLT04-006, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-006-BE-02 | `backend/apps/admin_api/routers/accounts/platform_users_router.py` | Same file as slice A router | platform_users_router.remove_user (method row) | US-PLT04-006 | C-PLT04-06 | DELETE; 204; deactivates, never deletes. |
| ST-PLT04-006-BE-03 | `backend/libs/accounts/services/platform_user_role_service.py` | Same file as the change_role row | PlatformUserRoleService.remove_user (method row) | US-PLT04-006 | C-PLT04-06 | Deactivate, end sessions and refresh values, audit: one unit of work. |

| Step | What happens (PlatformUserRoleService.remove_user) | Calls | Control |
|---|---|---|---|
| 1 | Guard; target is not the caller (409 SELF_CHANGE) | Reuse PlatformRoleDependency (EPIC-SEC-01) | AC-SEC-PLT-08-01 |
| 2 | Lock active Super Administrator rows; policy check, fail closed | DatabaseUserRepository.lock_active_super_admins, LastSuperAdminPolicy.assert_allowed | AC-SEC-PLT-08-03, 12 |
| 3 | Deactivate the user (not delete) | DatabaseUserRepository.set_status | Audit keeps the name |
| 4 | End every session and refresh value of the user | SessionRevocationPort.end_all_for_user | AC-SEC-PLT-08-02 |
| 5 | Audit entry; commit; any failure undoes all | PlatformAuditRecorder.record_action | AC-SEC-PLT-08-13 |


### 6.7 Slice G - Audit record and read (US-PLT04-007, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-007-BE-03 | `backend/apps/admin_api/schemas/accounts/platform_audit_query_schema.py` | New | PlatformAuditQuerySchema.validate_filters | US-PLT04-007 | C-PLT04-07 | from, to, limit, cursor. |
| ST-PLT04-007-BE-04 | `backend/apps/admin_api/schemas/accounts/platform_audit_entry_schema.py` | New | PlatformAuditEntrySchema | US-PLT04-007 | C-PLT04-07 | time, user, action, target, result. |
| ST-PLT04-007-BE-05 | `backend/libs/audit/services/platform_audit_read_service.py` | New | PlatformAuditReadService.read_entries | US-PLT04-007 | C-PLT04-07 | Reads admin_audit_log newest first; no change or delete route exists. |
| ST-PLT04-007-BE-06 | `backend/apps/admin_api/routers/accounts/platform_audit_router.py` | New (internal, no screen) | platform_audit_router.read_audit | US-PLT04-007 | C-PLT04-07 | Super Administrator only until ABC decides (TBD-PLT04-01). |

`PlatformAuditRecorder.record_action` (section 6.2) is the one writer all services call; it refuses the action when the entry cannot be written (shared rule). Plain page views are not recorded; sign-ins, changes, exports and refusals are (suggested). The read route is internal until ABC decides who reads the record; it masks e-mail addresses and never offers a change or delete.


### 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-008-FE-05 | `frontend/src/app/(platform)/administration/platformusers/page.tsx` | New (named in structure doc) | page (thin) | US-PLT04-008 | C-PLT04-01 | Renders PlatformUsersRoute. |
| ST-PLT04-008-FE-06 | `frontend/src/features/users/components/PlatformUsersRoute/PlatformUsersRoute.tsx` | New | PlatformUsersRoute | US-PLT04-008 | C-PLT04-01 | Reads cursor from the address (F3). |
| ST-PLT04-008-FE-07 | `frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.tsx` | New (named in structure doc) | PlatformUsersPage | US-PLT04-008 | C-PLT04-01 | Banner, table, action-record line; chooses the Support variant from the session role. |
| ST-PLT04-008-FE-08 | `frontend/src/features/users/components/PlatformUsersTable/PlatformUsersTable.tsx` | New | PlatformUsersTable.render | US-PLT04-008 | C-PLT04-01 | Name and e-mail as text; You row without actions. |
| ST-PLT04-008-FE-09 | `frontend/src/features/users/components/LastSuperAdminBanner/LastSuperAdminBanner.tsx` | New | LastSuperAdminBanner | US-PLT04-008 | C-PLT04-01 | The P-D8 banner. |
| ST-PLT04-008-FE-10 | `frontend/src/features/users/hooks/usePlatformUsers.ts` | New | usePlatformUsers | US-PLT04-008 | C-PLT04-01 | Query; also users.keys.ts (shared with EPIC-TEN-09). |
| ST-PLT04-008-FE-11 | `frontend/src/features/users/services/users.service.ts` | New (EPIC-TEN-09 adds its own functions) | listPlatformUsers, addPlatformUser, resendInvitation, unlockUser, changeRole, removeUser | US-PLT04-008 | C-PLT04-01 to 06 | Only file that calls the api-client for these routes (F8). |
| ST-PLT04-008-FE-12 | `frontend/src/features/users/types/user.types.ts` | New | PlatformUser, PlatformRole, UserState | US-PLT04-008 | C-PLT04-01 |  |
| ST-PLT04-009-FE-01 | `frontend/src/features/users/schemas/userSchema.ts` | New | inviteUserSchema (zod) | US-PLT04-009 | C-PLT04-02 | Comfort check; the server decides. |
| ST-PLT04-009-FE-02 | `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.tsx` | New (named in structure doc) | InviteUserDialog | US-PLT04-009 | C-PLT04-02 | Name, e-mail, role; button disabled while the call runs; one call per double click. |
| ST-PLT04-009-FE-03 | `frontend/src/features/users/components/RoleSelect/RoleSelect.tsx` | New | RoleSelect | US-PLT04-009 | C-PLT04-02, C-PLT04-05 | Two roles only; disabled for Support and for the You row. |
| ST-PLT04-009-FE-04 | `frontend/src/features/users/hooks/useAddPlatformUser.ts` | New | useAddPlatformUser | US-PLT04-009 | C-PLT04-02 | Sends an Idempotency-Key. |
| ST-PLT04-010-FE-01 | `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.tsx` | New | InvitePendingBox | US-PLT04-010 | C-PLT04-03 | Sent date, 7 days, Send again. |
| ST-PLT04-010-FE-02 | `frontend/src/features/users/hooks/useResendInvitation.ts` | New | useResendInvitation | US-PLT04-010 | C-PLT04-03 | One call at a time; 429 shows try again later. |
| ST-PLT04-011-FE-01 | `frontend/src/features/users/components/UnlockDialog/UnlockDialog.tsx` | New | UnlockDialog | US-PLT04-011 | C-PLT04-04 | Text of T-D2; Cancel changes nothing. |
| ST-PLT04-011-FE-02 | `frontend/src/features/users/hooks/useUnlockUser.ts` | New | useUnlockUser | US-PLT04-011 | C-PLT04-04 |  |
| ST-PLT04-012-FE-01 | `frontend/src/features/users/components/ConfirmChangeDialog/ConfirmChangeDialog.tsx` | New | ConfirmChangeDialog | US-PLT04-012 | C-PLT04-05, C-PLT04-06 | Names the person and the new role or the removal (suggested; the HF page shows none). |
| ST-PLT04-012-FE-02 | `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.tsx` | New | BlockedChangeMessage | US-PLT04-012 | C-PLT04-05 | This change is not allowed; role goes back. |
| ST-PLT04-012-FE-03 | `frontend/src/features/users/hooks/useChangeRole.ts` | New | useChangeRole | US-PLT04-012 | C-PLT04-05 |  |
| ST-PLT04-013-FE-01 | `frontend/src/features/users/hooks/useRemoveUser.ts` | New | useRemoveUser | US-PLT04-013 | C-PLT04-06 |  |
| ST-PLT04-014-FE-01 | `frontend/src/features/users/components/SupportNote/SupportNote.tsx` | New | SupportNote | US-PLT04-014 | C-PLT04-01 | View-only Support note; actions hidden, role lists disabled. |

| HF block | Component that draws it | HF state |
|---|---|---|
| Title, subtitle, P-D8 banner, action-record line | PlatformUsersPage, LastSuperAdminBanner | main |
| Table: Name and e-mail, Role, Second factor, State, Actions; You row | PlatformUsersTable, RoleSelect, Pill | main |
| Add platform administrator dialog | InviteUserDialog | add-user |
| Invite pending box with Send again | InvitePendingBox | invite-pending |
| Unlock account dialog | UnlockDialog | unlock-confirmation |
| Role list and the This change is not allowed message | RoleSelect, BlockedChangeMessage | main (blocked-change message) |
| Remove action | PlatformUsersTable, ConfirmChangeDialog | main |
| View-only Support note, hidden actions, disabled role lists | SupportNote | main (Support variant) |

Behaviour: the page shows what the server returns; buttons are a convenience and the server decides. Name and e-mail are plain text. Name and e-mail travel only in the POST body. A 401 sends the page to sign-in. A 409 LAST_SUPER_ADMIN puts the role back and shows the blocked-change message. Double click sends one call (button disabled; Idempotency-Key).


### 6.9 Slice I - Test packs (US-PLT04-015, 016, integration)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT04-015-IN-01 | `backend/tests/e2e/test_platform_invitation_flow.py` | New | TestPlatformInvitationFlow.test_invite_complete_active, .test_unlock_same_password, .test_old_link_fails, .test_link_other_account_fails | US-PLT04-015 | C-PLT04-02, C-PLT04-04 | Test mailbox stand-in; fixed clock. |
| ST-PLT04-015-IN-02 | `frontend/tests/e2e/platform-users.spec.ts` | New | invite, unlock, role change, remove journeys | US-PLT04-015 | C-PLT04-01 to 06 | Playwright. |
| ST-PLT04-016-IN-01 | `backend/tests/security/test_platform_user_routes.py` | New | TestPlatformUserRoutes.test_non_super_admin_refused_and_audited, .test_concurrent_demotion_keeps_one, .test_rule_error_refuses, .test_removed_session_refused, .test_role_input_refused | US-PLT04-016 | C-PLT04-02 to 06 | Role matrix of callers. |

Packs carry no build hours. Story 015 uses the stand-in mail box; the lock rule and sign-in side are accepted in EPIC-LGN-01 and only the hand-off is checked here.


## 7. Contract ownership

| Contract | Route | Owner | Used by stories | Kind |
|---|---|---|---|---|
| C-PLT04-01 | GET `/admin/v1/platform-users` | EPIC-PLT-04 US-PLT04-001 | US-PLT04-001 (owner), US-PLT04-008, US-PLT04-010, US-PLT04-014 | public |
| C-PLT04-02 | POST `/admin/v1/platform-users` | EPIC-PLT-04 US-PLT04-002 | US-PLT04-002 (owner), US-PLT04-009 | public |
| C-PLT04-03 | POST `/admin/v1/platform-users/{user_id}/resend-invitation` | EPIC-PLT-04 US-PLT04-003 | US-PLT04-003 (owner), US-PLT04-010 | public |
| C-PLT04-04 | POST `/admin/v1/platform-users/{user_id}/unlock` | EPIC-PLT-04 US-PLT04-004 | US-PLT04-004 (owner), US-PLT04-011 | public |
| C-PLT04-05 | PATCH `/admin/v1/platform-users/{user_id}` | EPIC-PLT-04 US-PLT04-005 | US-PLT04-005 (owner), US-PLT04-012 | public |
| C-PLT04-06 | DELETE `/admin/v1/platform-users/{user_id}` | EPIC-PLT-04 US-PLT04-006 | US-PLT04-006 (owner), US-PLT04-013 | public |
| C-PLT04-07 | GET `/admin/v1/platform-audit` | EPIC-PLT-04 US-PLT04-007 | US-PLT04-007 (owner) | internal |

Request and reply tables are in the stories and are not repeated. Annex D names the group `/admin/v1/platform-users`; the resend, unlock and audit routes are suggested (open point 3).


## 7a. Security controls (OWASP control table)

Secure coding baseline, one row per control. The code letters are an internal tag. Platform classes are named with their epic; the LLD of EPIC-SEC-01 is written in parallel, so method names of platform classes are not repeated here.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes | US-PLT04-002, C-PLT04-02 | platform_users_router.add_user | ST-PLT04-001-BE-11 | AC-SEC-PLT-08-01 | Reuse PlatformRoleDependency, RolePermissionPolicy (EPIC-SEC-01) |
| A09 | The refusal of the same calls writes an audit entry (route, caller, result) | US-PLT04-004, C-PLT04-04 | platform_users_router.unlock_user | ST-PLT04-001-BE-11 | AC-SEC-PLT-08-01 | Reuse AuditService (EPIC-SEC-01) |
| A01 | A role change applies from the very next request; the role is read from the store every time | US-PLT04-005, C-PLT04-05 | PlatformUserRoleService.change_role | ST-PLT04-005-BE-04 | AC-SEC-PLT-08-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A07 | A removed user sessions and refresh values stop working at once | US-PLT04-006, C-PLT04-06 | PlatformUserRoleService.remove_user | ST-PLT04-005-BE-04 | AC-SEC-PLT-08-02 | Reuse SessionAuthenticationService (EPIC-SEC-01) through SessionRevocationPort |
| A09 | Role change writes who, what, when, result | US-PLT04-005, C-PLT04-05 | PlatformAuditRecorder.record_action | ST-PLT04-007-BE-02 | AC-SEC-PLT-08-02 | Reuse AuditService (EPIC-SEC-01) |
| A04 | Two Super Administrators demoting or removing each other at once: rows locked, one active always remains | US-PLT04-005, 006 | PlatformUserRoleService.change_role | ST-PLT04-005-BE-04 | AC-SEC-PLT-08-03 | New (epic-specific; lock is a repository method) |
| A01 | The last-Super-Administrator rule itself (locked accounts do not count) | US-PLT04-005, 006 | LastSuperAdminPolicy.assert_allowed | ST-PLT04-005-BE-02 | AC-SEC-PLT-08-03 | New (epic-specific) |
| A01 | Role limited to the two values; the role body is for the user named in the path; nobody raises their own role | US-PLT04-005, C-PLT04-05 | PlatformUserRoleSchema.validate_role | ST-PLT04-005-BE-03 | AC-SEC-PLT-08-04 | Reuse shared validation (EPIC-SEC-01) |
| A03 | Name, e-mail and role checked by type, length, format; used e-mail refused; plain text everywhere | US-PLT04-002, C-PLT04-02 | PlatformUserCreateSchema.validate_fields | ST-PLT04-002-BE-05 | AC-SEC-PLT-08-05 | Reuse shared validation (EPIC-SEC-01) |
| A03 | Name and e-mail with markup, quotes or line breaks shown as text in the table | US-PLT04-008 | PlatformUsersTable.render | ST-PLT04-008-FE-08 | AC-SEC-PLT-08-05 | Reuse console output rule (EPIC-SEC-01) |
| A04 | A double click or retry of Send invitation makes one user; repeated resends are limited | US-PLT04-002, 003 | PlatformUserInvitationService.add_user | ST-PLT04-002-BE-07 | AC-SEC-PLT-08-06 | Reuse repeat protection and RateLimitService (EPIC-SEC-01) |
| A07 | Invitation is one-time, unguessable, expires, works only for the invited account (hash stored) | US-PLT04-002, C-PLT04-02 | InvitationIssuerPort.issue | ST-PLT04-002-BE-01 | AC-SEC-PLT-08-07 | Reuse invitation service (EPIC-LGN-01) and Secure token helper (EPIC-SEC-01) |
| A02 | Nobody, including the Super Administrator, sees the link or sets another password; the reply never carries it | US-PLT04-002 | PlatformUserPresenter.present | ST-PLT04-001-BE-08 | AC-SEC-PLT-08-07 | Reuse presenter rule (EPIC-SEC-01) |
| A07 | Unlock leaves password and second factor unchanged, resets the failed count; unlocking a non-locked account has no effect | US-PLT04-004, C-PLT04-04 | PlatformUserLockService.unlock | ST-PLT04-004-BE-02 | AC-SEC-PLT-08-08 | Reuse AccountLockPolicy (EPIC-LGN-01) |
| A09 | The unlock is logged with who and when | US-PLT04-004 | PlatformUserLockService.unlock | ST-PLT04-004-BE-02 | AC-SEC-PLT-08-08 | Reuse AuditService (EPIC-SEC-01) |
| A02 | The list holds name, e-mail, role and states only; e-mail masked in logs | US-PLT04-001, C-PLT04-01 | PlatformUserPresenter.present_list | ST-PLT04-001-BE-08 | AC-SEC-PLT-08-09 | Reuse presenter and masking rules (EPIC-SEC-01) |
| A09 | Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen | US-PLT04-002 to 007 | PlatformAuditRecorder.record_action | ST-PLT04-007-BE-02 | AC-SEC-PLT-08-10 | Reuse AuditService and tamper detection (EPIC-SEC-01); the recorder is New |
| A10 | The e-mail goes only to the typed address, with timeout and retries that wait longer and stop | US-PLT04-002, C-PLT04-02 | InvitationMailService.send_invitation | ST-PLT04-002-BE-08 | AC-SEC-PLT-08-11 | Reuse outside-call client (EPIC-SEC-01) |
| A05 | A slow or failing mail service gives the standard answer (503) without internal detail; the e-mail holds no password or secret | US-PLT04-002, 003 | InvitationMailService.send_invitation | ST-PLT04-002-BE-08 | AC-SEC-PLT-08-11 | Reuse standard failure body (EPIC-SEC-01) |
| A04 | An error inside the role or last-Super-Administrator check refuses the change (never allows) | US-PLT04-005, 006 | LastSuperAdminPolicy.assert_allowed | ST-PLT04-005-BE-02 | AC-SEC-PLT-08-12 | Reuse fail-closed rule AC-SEC-PLT-23 (EPIC-SEC-01) |
| A04 | A failure part-way through add or remove leaves nothing half done (one unit of work) | US-PLT04-002, 006 | PlatformUserInvitationService.add_user | ST-PLT04-002-BE-07 | AC-SEC-PLT-08-13 | Reuse unit-of-work helper (EPIC-SEC-01) |
| A06 | No new library and no change to a default setting beyond EPIC-SEC-01 | - | N/A | - | - | No library is added in this epic |
| A08 | No file upload, no update path; the audit tamper detection is the AuditService of EPIC-SEC-01 | - | N/A | - | - | No upload or update path here; integrity of the audit log belongs to EPIC-SEC-01 |


## 8. Integration and dependencies


### 8.1 What this epic needs from others

| Need | From | Status | Port or interface | Stand-in until it exists | TBD |
|---|---|---|---|---|---|
| Read screen for the platform administrator audit | No epic yet (ABC decision) | INTERNAL-TBD-Future | PlatformAuditReadService.read_entries, C-PLT04-07 (internal) | Route exists, no screen; Super Administrator only | TBD-PLT04-01 |
| Whether Support sees this page and list | ABC (decision P-D7 vs set index) | TBD-Future | platform_users_router.list_users allows Support; one setting support_may_read_list | Support reads the list, actions refused | TBD-PLT04-02 |
| Role change and remove are not in FR-005.2 | FRD | TBD-Future | C-PLT04-05, C-PLT04-06 | Built as suggested; can be switched off in the router include | TBD-PLT04-03 |
| Deactivate instead of delete | FRD / Annex C | TBD-Future | PlatformUserState.DEACTIVATED, DatabaseUserRepository.set_status | Deactivate | TBD-PLT04-04 |
| Invitation validity 7 days and send-again-cancels (not confirmed for platform users) | T-D8 assumption | TBD-Future | InvitationIssuerPort.issue(valid_days), setting invitation_valid_days | 7 days; fake issuer in tests | TBD-PLT04-07 |
| Annex D has no unlock, resend, reset-second-factor route for platform users | Annex D.4 | TBD-Future | C-PLT04-03, C-PLT04-04 | Suggested paths in this LLD | TBD-PLT04-09 |
| Own account: may a Super Administrator change themselves | P-D8 silent | TBD-Future | SelfChangeException (409) | Refuse removing, demoting or unlocking yourself | TBD-PLT04-10 |
| Which actions are recorded (reads?) | FR-005.4 | TBD-Future | PlatformAuditAction enum | Sign-ins, changes, exports and refusals; not page views | TBD-PLT04-14 |
| Lock rule, invitation issue and set-password, approved reset | EPIC-LGN-01 | INTERNAL-CONFIRMED | AccountLockPolicy; InvitationIssuerPort | invitation_fakes.py; lock released by the repository in tests | - |
| Guards, validation, audit writer, session ending, rate limit, outside-call client | EPIC-SEC-01 | INTERNAL-CONFIRMED | Named platform classes (section 3) | Test doubles | - |
| E-mail service INT-04 | Outside | EXTERNAL-CONFIRMED (relay for on-premise not contracted, HLD 7.8) | InvitationMailPort | FakeInvitationMail (test mailbox) | - |


### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-PLT-01, 02, 03 | Their actions recorded under FR-005.4 | PlatformAuditRecorder.record_action and PlatformAuditAction |
| EPIC-LGN-01 | Unlock and invitation hand-off; platform user rows | PlatformUserLockService, InvitationIssuerPort |
| EPIC-TEN-09 | Same screen pattern; shared users feature folder | users.service.ts, users.keys.ts, Pill |


### 8.3 Risks

- No screen reads the platform audit: FR-005.4 cannot be shown to ABC (open point 2).
- The only Super Administrator is locked: nobody can unlock; recovery is the command in EPIC-LGN-01.
- Role change and removal are not in the FRD (scope dispute).
- The workbook allowance (37.7 h for 16 stories) is far too small for this design.


## 9. Build order

| Order | What | Why first | Stories |
|---|---|---|---|
| 1 | Foundation 6.0 and the user repository methods | Everything uses them | 001 |
| 2 | Audit recorder and enum | Every change writes an entry | 007 |
| 3 | List | Page needs it | 001 |
| 4 | Add and invite, then resend | Needs ports and mail service | 002, 003 |
| 5 | Unlock, then role change and remove | Policy and lock first | 004, 005, 006 |
| 6 | PLT-08 page, dialogs, Support variant | Need the routes | 008 to 014 |
| 7 | Test packs | Need everything | 015, 016 |

Sprint allocation comes at sprint planning.


## 10. Test plan summary

| Type | Tool | Count | How counted |
|---|---|---|---|
| J (unit, back end) | pytest, beside the code | 16 | Functional criteria of the 7 BE stories |
| P (API) | pytest, tests/api | 45 | All criteria of the 7 BE stories |
| C (contract) | pytest against docs/openapi | 7 | One per contract owned |
| S (security) | pytest, tests/security | 35 | AC-SEC criteria of the BE stories plus the security pack (story 016); section 7a is the list |
| V (front-end unit) | Vitest, beside the component | 23 | Criteria of the 7 FE stories |
| E (end to end) | Playwright and pytest e2e | 4 | Criteria of the integration story 015 |
| UX per screen state | Playwright, tests/ux | 6 | HF states: HF-PLT-08-platform-administrator-users.html add-user; HF-PLT-08-platform-administrator-users.html invite-pending; HF-PLT-08-platform-administrator-users.html main; HF-PLT-08-platform-administrator-users.html main (View-only Support variant); HF-PLT-08-platform-administrator-users.html main (blocked-change message); HF-PLT-08-platform-administrator-users.html unlock-confirmation |
| WF and IT journeys | Playwright and pytest | 2 | WF W14 (invite, complete, unlock) and IT invitation hand-off with EPIC-LGN-01 (story 015) |

The stories carry acceptance criteria but no separate test lists, so the counts are taken from the criteria (one case per criterion and layer). The dedicated O, N and F suites are named when their skills exist.


## 11. Open points with a suggested answer

| No. | Point | Suggested answer |
|---|---|---|
| 1 | UserService is named in the structure document and in EPIC-SEC-01; this epic needs more than 250 lines of rules. | {blue}Four epic services beside it; SEC-01 UserService stays the owner of the role apply rule.{/blue} |
| 2 | No screen or owner decided for reading the platform audit (Appendix B item 1). | {blue}Read-only audit view for the Super Administrator (and Support), a later screen; the route exists now.{/blue} |
| 3 | Routes for resend and unlock are not in Annex D (item 9). | {blue}Add them as written here.{/blue} |
| 4 | Remove: deactivate instead of delete (item 4). | {blue}Deactivate; audit keeps the name.{/blue} |
| 5 | Own account (item 10). | {blue}Refuse removing, demoting or unlocking yourself (409 SELF_CHANGE).{/blue} |
| 6 | admin_invitations is not in Annex C. | {blue}EPIC-LGN-01 adds it; this epic reaches it only through InvitationIssuerPort.{/blue} |
| 7 | Invitation rule 7 days, send-again-cancels (item 7). | {blue}Same as tenant users (T-D8); setting invitation_valid_days.{/blue} |
| 8 | Resend limit not stated. | {blue}3 resends per hour per user.{/blue} |
| 9 | Unique e-mail with an empty tenant (item 11). | {blue}Unique index on lower(email) where tenant_id is null.{/blue} |
| 10 | Role dropdown changes the role without a confirmation (item 13). | {blue}Ask for confirmation naming the user and the new role (ConfirmChangeDialog).{/blue} |
| 11 | Support seeing this page (item 8). | {blue}Show a read-only list; refuse every change route.{/blue} |
| 12 | Deadlock when the only Super Administrator is locked (item 6). | {blue}Command-line recovery by Deepmindz (EPIC-LGN-01).{/blue} |
| 13 | Id format AC-SEC-PLT-08-nn next to the baseline AC-SEC-PLT-08 (item 16). The shipped check_owasp.py cannot read this four-part id. | {blue}Keep the format and widen the checker pattern (done in a copy for this run).{/blue} |


## 12. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft, pass 1 (LLD document; no pseudo-code yet) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
