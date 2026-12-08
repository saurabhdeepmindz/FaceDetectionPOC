# LLD EPIC-TEN-09 Tenant users and roles

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the stories, the HLD or the structure document.{/blue}


## 1. Purpose, scope, status

Low-Level Design of **EPIC-TEN-09 Tenant users and roles** (module M002, Tenant Admin console). One screen, **TEN-16 Tenant Users and Roles**: the Tenant Administrator sees the users of the tenant, invites a colleague with a role (one-time link, 7 days), sends the invitation again, cancels it and approves a second-factor re-registration. Two roles: Administrator and Viewer. The first sign-in from the link and the reset itself belong to EPIC-LGN-01.

| Item | Count or value |
|---|---|
| User stories | 14 (6 back end, 3 integration, 5 front end) |
| Contracts | 6 (C-TEN09-01 to 06), all owned here; C-TEN09-06 (redeem) is consumed by the sign-in screen of EPIC-LGN-01 |
| Screens and states | 1 screen (TEN-16), 4 HF states (main, invite dialog, invite pending, re-register dialog) |
| Slices | 13 (S1 to S6 back end, S7 to S9 integration, S10 to S13 front end) over a thin foundation (6.0) |
| File rows / classes / sub-tasks | 102 file rows / about 146 named classes and functions / 102 reserved sub-tasks (ST-TEN09-nnn-BE\|FE\|IN-nn) |
| OWASP control table (7a) | 18 criteria `AC-SEC-TEN-16-01` to `-18` in 18 control rows; A08 is N/A with a reason |
| Test cases taken from the stories | 124 (J 21, P 14, E 15, C 13, S 61); plus 4 UX cases from this LLD |
| Sources and versions | Epic v0.1, stories v0.1, HLD v0.9 (Annex C, D, G), secure coding baseline v0.1, project structure v0.2, HF mock-up of 5 Dec 2026 |
| Status | Draft v0.1 for review. Pass 1 only: the LLD document; pseudo-code files follow after acceptance. |

Not in scope (epic section 16): removing a user, changing a role, single sign-on, platform administrators (EPIC-PLT-04), the sign-in screens (EPIC-LGN-01).


## 2. Approach in plain words

- **Reuse first.** `libs/accounts` and `routers/accounts/accounts_router.py` exist as empty skeletons and are extended. `MfaService`, sign-in and the identity tables are EPIC-LGN-01's; this epic calls them through their door and never rewrites them.
- **Thin controllers.** Six routes, each: guard, schema, one service call, presenter. The invite flow is split into `UserInviteService`, `InvitationService`, `InvitationMailService` so no class passes 250 lines or a method 30 lines.
- **One owner per contract.** Each of C-TEN09-01 to 06 has one owner story; the front end only calls them.
- **The invitation is a small state machine** (pending, used, cancelled, replaced, expired). A policy class says which moves are allowed; no code sets a status by hand.
- **All-or-nothing writes.** Invite, resend, cancel and reset each run in one transaction with the audit entry; if the e-mail fails, everything rolls back.
- **Assume, never block.** The step ticket for the sign-in screen (EPIC-LGN-01), the e-mail service and the platform guards are reached through ports with stand-ins (section 8).


## 3. Reuse and change register

State today is read with `ls` on 5 Dec 2026 in `source-code`.

| Item | Platform or domain | State today (seen) | Action | Note |
|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/accounts_router.py` | Domain | Exists, skeleton (`prefix="/accounts"`) | Keep | Used by EPIC-LGN-01 (unlock); the tenant user routes go in the new `users_router.py` |
| `backend/libs/accounts/__init__.py` | Domain | Exists, empty `__all__` | Extend | Public door |
| `backend/apps/admin_api/main.py` | Platform | Exists, `create_app` raises NotImplementedError | Extend | Two `include_router` lines |
| `frontend/src/features/users/index.ts` and folders | Domain | Exists, `export {}`, subfolders with .gitkeep | Extend | Delete the .gitkeep files (G5) |
| `MfaService`, sign-in, `admin_users`, `mfa_factors`, `admin_sessions` and their repositories | Domain (EPIC-LGN-01) | Not in the repo | Reuse (EPIC-LGN-01) | Tenant-user methods added to `admin_user` and `mfa_factor` repositories here; stand-ins `FakeMfaService` |
| `auth_links` of EPIC-LGN-01 (one-time links) | Domain (EPIC-LGN-01) | Designed in US-LGN01-007; not in the repo | Replace? see Open point D-1 | This epic keeps its own `invitations` table as the epic states; the two link stores may be merged |
| `invitations` table, model, repository | Domain | Not in the repo; not in Annex C | New | Migration 0009 (Suggested) |
| Guards, tenant scope, audit, rate limit, idempotency, unit of work, secure token helper, outside-call client, header middleware, standard error | Platform (EPIC-SEC-01) | Not in the repo | Reuse | Named in 7a and 8.1; never redesigned |
| `ConfirmWithReason`, `ReadOnlyNotice`, `RequestErrorNotice`, `Modal`, console shell, ui kit | Platform (console) | Not in the repo | Reuse | 6.0 and Open point D-4 |
| `EmailSenderPort` | Platform-like | Not in the repo | New port here (epic 9c); shared with EPIC-LGN-01 US-LGN01-012 | Open point D-1 |
| User, invitation, redeem, reset services; policies; schemas; presenter; routers; FE components | Domain | Not in the repo | New | S1 to S13 |


## 4. Architecture


### 4.1 Back end

```mermaid
flowchart LR
  B[Console browser] --> API[admin_api: users_router]
  PUB[Sign-in screen] --> INV[admin_api: invitation_router redeem]
  API --> DEP[dependencies: scope, action limit]
  API --> SCH[schemas: InviteUserSchema, UserListQuerySchema]
  API --> SVC[libs/accounts: UserService, UserInviteService, UserResetService]
  INV --> RED[InvitationRedeemService]
  SVC --> INS[InvitationService + InvitationStatusPolicy]
  SVC --> MAIL[InvitationMailService]
  MAIL --> PORT[EmailSenderPort]
  PORT -.-> SES[E-mail service INT-04]
  SVC --> MFA[MfaService of EPIC-LGN-01]
  RED --> TK[StepTicketPort]
  TK -.-> LGN[Sign-in screen of EPIC-LGN-01]
  INS --> REP[repositories: invitation, admin_user, mfa_factor]
  REP --> PG[(PostgreSQL 16, row-level security)]
  SVC --> AUD[UserAuditService -> AuditService]
```

Imports (B3): `apps/admin_api` imports `libs/accounts`, `libs/audit`, `libs/cache`, `libs/common`, `libs/access`; `libs/accounts` imports `libs/common`, `libs/audit`, `libs/database`; nothing imports upward. The IST clock for the 7 days is `IstDayService` of `libs/common` (shared with EPIC-TEN-08 and EPIC-PLT-03).


### 4.2 Status

The invitation lifecycle is drawn in S2 (6.2). The second-factor state shown in the list is derived, not stored: pending (invitation pending), registered (active factor), not registered yet (otherwise).


### 4.3 Front end folders

```text
frontend/src/
  app/(tenant)/users/tenantusers/page.tsx
  constants/addressMap.ts                  ROUTES.tenantUsers
  components/console/ReadOnlyNotice, RequestErrorNotice, ConfirmWithReason (shared)
  features/users/
    components/TenantUsersPage, UserTable, UserRowActions, RolesNote,
               InviteUserDialog, PendingInvitationBanner, ReRegisterSecondFactorDialog
    hooks/useTenantUsers, useInviteUser, useResendInvitation, useCancelInvitation,
          useResetSecondFactor, users.keys
    services/tenantUsers.service.ts   schemas/inviteUserSchema.ts, tenantUsersReplySchema.ts
    types/tenantUsers.types.ts        utils/idempotencyKey.ts      index.ts
```


## 5. Data

Data model: HLD Annex C (C.2 keys, C.3 row-level security). Tables used: `admin_users`, `mfa_factors`, `admin_sessions`, `admin_audit_log` (existing in the design, EPIC-LGN-01 and EPIC-SEC-01). **One new table: `invitations`** (not in Annex C; Appendix B point 2), created by migration `0009_invitations` (S2).

| Column of `invitations` (Suggested) | Type and rule |
|---|---|
| invitation_id | primary key |
| tenant_id | text, row-level security `tenant_isolation` like the other tenant tables |
| user_id | reference to `admin_users` (the pending user) |
| token_hash | unique; hash of the random link value; the link itself is never stored |
| status | pending, used, cancelled, replaced, expired (moves by `InvitationStatusPolicy` only) |
| expires_at, send_count, created_by, created_at, used_at | timestamps by the IST clock rule; count of sends |

{blue}Also needed (Suggested): `admin_users.status` (pending, active) if revision 0002 has none; the redeem lookup by `token_hash` has no tenant yet, so one narrow database function returns the single invitation row for a hash (Open point D-3).{/blue}

| Story | Tables and access (from the story) |
|---|---|
| US-TEN09-001 | admin_users (tenant users, role) read only; mfa_factors (registered or not) read only; invitation table (status, expiry) read only (table not yet in Annex C, Appendix B point 2); admin_audit_log (refusals) append only |
| US-TEN09-002 | admin_users (new pending user of the tenant, role); invitation table (status, expiry, hash of the link, send count); {blue}not in Annex C yet, Appendix B point 2; admin_audit_log (invite entry, refusals) append only |
| US-TEN09-003 | invitation table (status, expiry, hash, send count); admin_audit_log append only |
| US-TEN09-004 | invitation table (status); admin_users (pending user removed); admin_audit_log append only |
| US-TEN09-005 | mfa_factors (factor invalidated); admin_sessions (sessions of the user ended); admin_audit_log append only |
| US-TEN09-006 | invitation table (status used; hash compared); admin_users (role fixed from the invitation) |
| US-TEN09-007 | None of its own; the invitation transaction of US-TEN09-002 and 003 is rolled back on failure. |
| US-TEN09-008 | admin_users, mfa_factors, admin_sessions, invitation table (read by the checks) |
| US-TEN09-009 | Test data of two tenants; admin_audit_log read |
| US-TEN09-010 | None written by this screen; the data is read or changed only through C-TEN09-01 (tables are described in the owner story). |
| US-TEN09-011 | None written by this screen; the data is read or changed only through C-TEN09-02 (tables are described in the owner story). |
| US-TEN09-012 | None written by this screen; the data is read or changed only through C-TEN09-01, C-TEN09-03, C-TEN09-04 (tables are described in the owner story). |
| US-TEN09-013 | None written by this screen; the data is read or changed only through C-TEN09-05 (tables are described in the owner story). |
| US-TEN09-014 | None written by this screen; the data is read or changed only through C-TEN09-01 (tables are described in the owner story). |


## 6. Slices


### 6.0 Thin shared foundation (listed once)

Shared frame and ported stylesheet for every Tenant Admin screen. Not built by this epic (Open point D-4).

| Foundation piece | Where | State today | Used here for |
|---|---|---|---|
| Ported stylesheet `hf-tokens.css`, `hf-ui.css` (`.page-head`, `.card`, `.tbl`, `.alert`, `.btn`, `.modal`, `.field`, `.pill`) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target `frontend/tokens/` and Tailwind classes (F11) | `tokens/`, `styles/` exist, empty | Every HF block of TEN-16 |
| `TenantShell`, `SideMenu` (Viewer menu hides this page), `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/`, `app/(tenant)/layout.tsx` | Not in the repo | Frame; menu entry Users |
| `Button`, `Input`, `Select`, `Modal`, `Card`, `Table`, `Alert`, `Pill`, `PageHeader` | `frontend/src/components/ui/` | Not in the repo | Dialogs, table, banner, status text |
| `ConfirmWithReason`, `EmptyState` | `frontend/src/components/console/` (EPIC-SEC-01) | Not in the repo | Re-register dialog |
| `api-client.ts`, `errors.ts`; session store (role, tenant) | `frontend/src/lib/`, `frontend/src/store/` | Not in the repo | All calls; role for buttons |


### 6.1 S1 List the tenant users (back end) - Users of the tenant with role and second-factor state

Read only. The router checks the guards, takes the page shape, makes one service call and returns names and e-mails of the caller's tenant only.

**Stories:** US-TEN09-001

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/users_router.py` | New. New file beside the existing `accounts_router.py` (kept; sign-in unlock of EPIC-LGN-01 may use it) | `users_router`: `list_users` (GET `/admin/v1/users`) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-01 |
| `backend/apps/admin_api/dependencies/tenant_users_scope_dependency.py` | New. folder has only .gitkeep | `tenant_users_scope_dependency`: `require_user_reader`, `require_user_admin` [security] | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-02 |
| `backend/apps/admin_api/schemas/accounts/user_list_query_schema.py` | New | `UserListQuerySchema`: `check_limit`, `check_cursor` [security] | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-03 |
| `backend/apps/admin_api/schemas/accounts/user_reply_schema.py` | New | `UserItemSchema`, `UserListReplySchema`, `InvitationItemSchema` | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-04 |
| `backend/apps/admin_api/presenters/user_presenter.py` | New | `UserPresenter`: `present_list`, `present_invitation` (no secret, no link, no-store) [security] | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-05 |
| `backend/libs/accounts/services/user_service.py` | New. Name from project structure 4.3 | `UserService`: `list_users` | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-06 |
| `backend/libs/accounts/policies/second_factor_state_policy.py` | New | `SecondFactorStatePolicy`: `state_of(user, factor, invitation)` returns registered, not_registered_yet, pending | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-07 |
| `backend/libs/accounts/repositories/admin_user/contract.py` | New. Table `admin_users` from EPIC-LGN-01 (migration 0002); this epic adds the tenant-user methods | `AdminUserRepository` (Protocol): `list_by_tenant`, `get_in_tenant`, `create_pending`, `delete_pending` | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-08 |
| `backend/libs/accounts/repositories/admin_user/database.py` | New | `DatabaseAdminUserRepository` (parameterised, tenant filter) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-09 |
| `backend/libs/accounts/repositories/mfa_factor/contract.py` | New. Table `mfa_factors`; folder owned by EPIC-LGN-01, read method added here | `MfaFactorRepository` (Protocol): `active_factor_user_ids(tenant_id)` (read) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-10 |
| `backend/libs/accounts/repositories/mfa_factor/database.py` | New | `DatabaseMfaFactorRepository`: `active_factor_user_ids` | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-11 |
| `backend/config/accounts.py` | New. `config/` has only .gitkeep | `AccountsSettings`: `invite_ttl_days` (7), `mail_timeout_seconds`, `invite_per_minute`, `reset_per_minute`, `redeem_per_minute` | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-12 |
| `backend/libs/accounts/__init__.py` | Extend (exists, skeleton) | export `UserService`, `UserInviteService`, `UserResetService`, `InvitationService`, `InvitationRedeemService`, ports (public door, B17) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-13 |
| `backend/apps/admin_api/main.py` | Extend (exists, skeleton). `create_app` raises NotImplementedError today | `create_app`: include `users_router` and `invitation_router` (two lines) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-14 |
| `backend/libs/accounts/services/test_user_service.py` | New | `TestUserService` (tenant only, three states, pending row) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-15 |
| `backend/libs/accounts/policies/test_second_factor_state_policy.py` | New | `TestSecondFactorStatePolicy` | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-16 |
| `backend/tests/api/accounts/test_tenant_users_list_api.py` | New | `TestTenantUsersListApi` (P: list, no-store, empty tenant) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-17 |
| `backend/tests/security/accounts/test_tenant_users_read_security.py` | New | `TestTenantUsersReadSecurity` (S: tenant swap, platform user, no secrets, failure body) | US-TEN09-001 | C-TEN09-01 | ST-TEN09-001-BE-18 |

**Steps: `users_router.list_users` (C-TEN09-01)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and the refusal audited. | `require_user_reader`, `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`, `TenantScopeService.tenant_for` |
| 2 | Check `limit` and `cursor`; a tenant or user id in the query is ignored and recorded. | `UserListQuerySchema.check_limit` |
| 3 | One service call. | `UserService.list_users` |
| 4 | Present: name or e-mail, role, second-factor state, pending invitation (status, end date); no password, hash, secret, link or token; `Cache-Control: no-store`. | `UserPresenter.present_list` |

**Steps: `UserService.list_users` and `SecondFactorStatePolicy.state_of`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Read the users of the tenant page by page. | `AdminUserRepository.list_by_tenant` |
| 2 | Read which of them have an active second factor. | `MfaFactorRepository.active_factor_user_ids` |
| 3 | Read the pending invitation of each (status, end date). | `InvitationRepository.pending_for_users` |
| 4 | {blue}State: pending when a pending invitation exists; registered when an active factor exists; otherwise not registered yet (Suggested; Appendix B point 6).{/blue} | `SecondFactorStatePolicy.state_of` |


### 6.2 S2 Invite a colleague (back end) - Pending user, one-time link, e-mail, audit, all in one transaction

The key flow. One transaction creates the pending user and the invitation; the e-mail leaves inside the time-out; any failure leaves nothing behind.

**Stories:** US-TEN09-002

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/users_router.py` | New. Same file as S1 | `users_router`: `invite_user` (POST `/admin/v1/users`, header `Idempotency-Key`); same file as S1 | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-01 |
| `backend/apps/admin_api/dependencies/user_action_limit_dependency.py` | New | `user_action_limit_dependency`: `limit_user_actions(action)` for invite, resend, reset [security] | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-02 |
| `backend/apps/admin_api/schemas/accounts/invite_user_schema.py` | New | `InviteUserSchema`: `check_email`, `check_role` [security] | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-03 |
| `backend/apps/admin_api/schemas/accounts/invitation_reply_schema.py` | New | `InvitationReplySchema` (pending state with the end date) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-04 |
| `backend/libs/accounts/policies/email_address_policy.py` | New | `EmailAddressPolicy`: `normalise` (trim, lower case, 254 limit, no line breaks, no markup) [security] | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-05 |
| `backend/libs/accounts/policies/role_ceiling_policy.py` | New | `RoleCeilingPolicy`: `allows_grant(inviter_role, target_role)` [security] | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-06 |
| `backend/libs/accounts/services/user_invite_service.py` | New | `UserInviteService`: `invite`, `_create_pending_user` | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-07 |
| `backend/libs/accounts/services/invitation_service.py` | New | `InvitationService`: `create_invitation`, `replace_invitation`, `cancel`, `expires_at` [security] | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-08 |
| `backend/libs/accounts/policies/invitation_status_policy.py` | New | `InvitationStatusPolicy`: `can_move(from_status, to_status)` (pending to used, cancelled, replaced, expired) [security] | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-09 |
| `backend/libs/accounts/services/user_audit_service.py` | New | `UserAuditService`: `record_event(actor, action, user_id, result)` (wraps `AuditService.record`) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-10 |
| `backend/libs/accounts/repositories/invitation/contract.py` | New | `InvitationRepository` (Protocol): `add`, `get_pending_for_user`, `pending_for_users`, `mark`, `find_by_hash` | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-11 |
| `backend/libs/accounts/repositories/invitation/database.py` | New | `DatabaseInvitationRepository` | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-12 |
| `backend/libs/accounts/models/invitation_model.py` | New. Table not in Annex C (Appendix B point 2) | `InvitationModel` (invitation_id, tenant_id, user_id, token_hash, status, expires_at, send_count, created_by, created_at, used_at) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-13 |
| `backend/migrations/versions/0009_invitations.py` | New. `versions/` has only .gitkeep; Suggested number after 0008 seed (Annex C.7) | Alembic revision: table `invitations`, row-level security policy, unique `token_hash`, index `(tenant_id, user_id)`; adds `admin_users.status` if the 0002 revision lacks it | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-14 |
| `backend/libs/accounts/errors/duplicate_user_exception.py` | New | `DuplicateUserException` (field `email`; INVALID_REQUEST) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-15 |
| `backend/libs/accounts/ports/accounts_fakes.py` | New. Location to confirm with `check_structure.py` (Open point D-5) | `RecordingEmailSender`, `FakeStepTicket`, `FakeMfaService`, `FakeSessionRevoker` (test stand-ins) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-16 |
| `backend/libs/accounts/services/test_user_invite_service.py` | New | `TestUserInviteService` (one invitation, rollback, same reply for another tenant's e-mail) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-17 |
| `backend/libs/accounts/services/test_invitation_service.py` | New | `TestInvitationService` (random link, only the hash stored, seven days, clock test) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-18 |
| `backend/libs/accounts/policies/test_invitation_status_policy.py` | New | `TestInvitationStatusPolicy`, `TestRoleCeilingPolicy`, `TestEmailAddressPolicy` | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-19 |
| `backend/tests/api/accounts/test_tenant_users_invite_api.py` | New | `TestTenantUsersInviteApi` (P: 201, field messages, duplicate, mail failure) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-20 |
| `backend/tests/security/accounts/test_tenant_users_invite_security.py` | New | `TestTenantUsersInviteSecurity` (S: role, ceiling, link storage, same reply, rate, hostile input, repeat, audit) | US-TEN09-002 | C-TEN09-02 | ST-TEN09-002-BE-21 |

**Steps: `UserInviteService.invite` (30 lines at most; helpers split out)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards: Administrator of the tenant only; Viewer, platform users refused; rate limit per user; tenant from the session. | `require_user_admin`, `limit_user_actions`, `RolePermissionPolicy.allows`, `RateLimitService.hit` |
| 2 | Validate e-mail and role; role must be Administrator or Viewer and not above the inviter's own. | `InviteUserSchema.check_email`, `EmailAddressPolicy.normalise`, `RoleCeilingPolicy.allows_grant` |
| 3 | Claim the `Idempotency-Key`; a replay returns the first result and sends nothing again. | `IdempotencyService.claim` (EPIC-SEC-01) |
| 4 | Open one transaction. | `UnitOfWork.run` (EPIC-SEC-01) |
| 5 | Create the pending user in the inviter's tenant; an e-mail already a user of this tenant is refused naming `email`; an e-mail with an account in another tenant is treated like a new one. | `UserInviteService._create_pending_user`, `AdminUserRepository.create_pending`, `DuplicateUserException` |
| 6 | Create the invitation: random token, only its hash stored, ends in 7 days, send count 1. | `InvitationService.create_invitation`, `SecureTokenService.new_token`, `SecureTokenService.hash_token` |
| 7 | Write the audit entry (who, invite, which user, when, result). | `UserAuditService.record_event` |
| 8 | Send the e-mail inside the time-out; on failure roll back everything and answer that it was not sent. | `InvitationMailService.send` |
| 9 | Commit and return the pending state with the end date; the link is never in the reply or a log. | `UserPresenter.present_invitation` |

**Steps: `InvitationService` and `InvitationStatusPolicy`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Token: at least 32 random bytes from the secure source; the stored value is its hash; the link is built once and handed to the mail service only. | `InvitationService.create_invitation`, `SecureTokenService.new_token` |
| 2 | A status change is allowed only along: pending to used, cancelled, replaced or expired; nothing leaves a final status. | `InvitationStatusPolicy.can_move` |
| 3 | `expires_at` is now plus `invite_ttl_days` (7) by the one IST clock. | `InvitationService.expires_at`, `IstDayService.today` |

**Sequence: invite a colleague (C-TEN09-02)**

```mermaid
sequenceDiagram
  autonumber
  participant D as InviteUserDialog
  participant R as users_router.invite_user
  participant G as require_user_admin
  participant S as UserInviteService
  participant I as InvitationService
  participant M as InvitationMailService
  participant E as EmailSenderPort
  participant AU as UserAuditService
  D->>R: POST /admin/v1/users {email, role} + Idempotency-Key
  R->>G: guards and rate limit
  alt Viewer, platform user or above the rate
    G-->>D: 403 or 429 standard error (audited)
  end
  R->>S: invite(tenant_id, inviter, email, role, key)
  S->>S: transaction opens (UnitOfWork)
  S->>I: create_invitation(user)
  I-->>S: link (memory only) and hash stored
  S->>AU: record_event(invite)
  S->>M: send(link, email)
  M->>E: send(message) with time-out
  alt mail service slow or down
    E-->>M: failure
    M-->>S: not sent
    S->>S: roll back (no user, no invitation, no audit)
    S-->>D: not sent, no internal detail
  end
  S->>S: commit
  S-->>D: 201 pending, ends in 7 days
```

**Status: an invitation**

```mermaid
stateDiagram-v2
  [*] --> Pending: invite (send count 1)
  Pending --> Pending: send again (earlier link replaced, new end date)
  Pending --> Used: link redeemed once
  Pending --> Cancelled: Cancel invitation
  Pending --> Replaced: a newer link was sent
  Pending --> Expired: 7 days passed
  Used --> [*]
  Cancelled --> [*]
  Replaced --> [*]
  Expired --> [*]
```


### 6.3 S3 Send an invitation again (back end) - New link, earlier link stops

Same services as S2. A resend is one transaction: mark the earlier link replaced, create the new link, send it.

**Stories:** US-TEN09-003

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/users_router.py` | New. Same file as S1 | `users_router`: `resend_invitation` (POST `/admin/v1/users/{id}/invitation/resend`); same file as S1 | US-TEN09-003 | C-TEN09-03 | ST-TEN09-003-BE-01 |
| `backend/libs/accounts/services/invitation_service.py` | New. Same file as S2 | `InvitationService.replace_invitation` (same file as S2) | US-TEN09-003 | C-TEN09-03 | ST-TEN09-003-BE-02 |
| `backend/tests/api/accounts/test_tenant_users_resend_api.py` | New | `TestTenantUsersResendApi` (P: new link, earlier link refused) | US-TEN09-003 | C-TEN09-03 | ST-TEN09-003-BE-03 |
| `backend/tests/security/accounts/test_tenant_users_resend_security.py` | New | `TestTenantUsersResendSecurity` (S: tenant swap, Viewer, platform user, old link, rate, repeat, audit, no link in reply) | US-TEN09-003 | C-TEN09-03 | ST-TEN09-003-BE-04 |
| `backend/libs/accounts/services/test_invitation_replace.py` | New | `TestInvitationReplace` (J: send count, replaced status, final status cannot return) | US-TEN09-003 | C-TEN09-03 | ST-TEN09-003-BE-05 |

**Steps: `users_router.resend_invitation` (C-TEN09-03)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards and rate limit as S2; load the user and its invitation by id inside the tenant (another tenant's id answers like an unknown id). | `require_user_admin`, `limit_user_actions`, `AdminUserRepository.get_in_tenant` |
| 2 | Refuse unless the invitation is pending. | `InvitationStatusPolicy.can_move` |
| 3 | Claim the `Idempotency-Key`; one transaction: earlier link replaced, new random link, hash and end date stored, send count plus one, audit entry. | `IdempotencyService.claim`, `InvitationService.replace_invitation`, `UserAuditService.record_event` |
| 4 | Send the e-mail; on failure roll back so the earlier link still works. | `InvitationMailService.send` |


### 6.4 S4 Cancel an invitation (back end) - Link stops, pending row goes

Smallest write. Repeat gives the same result.

**Stories:** US-TEN09-004

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/users_router.py` | New. Same file as S1 | `users_router`: `cancel_invitation` (DELETE `/admin/v1/users/{id}/invitation`); same file as S1 | US-TEN09-004 | C-TEN09-04 | ST-TEN09-004-BE-01 |
| `backend/libs/accounts/services/invitation_service.py` | New. Same file as S2 | `InvitationService.cancel` (same file as S2) | US-TEN09-004 | C-TEN09-04 | ST-TEN09-004-BE-02 |
| `backend/tests/api/accounts/test_tenant_users_cancel_api.py` | New | `TestTenantUsersCancelApi` (P: pending row gone, link refused) | US-TEN09-004 | C-TEN09-04 | ST-TEN09-004-BE-03 |
| `backend/tests/security/accounts/test_tenant_users_cancel_security.py` | New | `TestTenantUsersCancelSecurity` (S: tenant swap, Viewer, platform user, repeat, audit) | US-TEN09-004 | C-TEN09-04 | ST-TEN09-004-BE-04 |

**Steps: `users_router.cancel_invitation` (C-TEN09-04)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards and rate limit; load the user and its invitation inside the tenant. | `require_user_admin`, `AdminUserRepository.get_in_tenant` |
| 2 | Pending: one transaction marks the invitation cancelled, removes the pending user, writes the audit entry. Already cancelled: same result, nothing changes. Used or expired: refused. | `InvitationService.cancel`, `AdminUserRepository.delete_pending`, `UserAuditService.record_event` |


### 6.5 S5 Approve a second-factor re-registration (back end) - Old factor and sessions stop at once

The reset itself (invalidate the factor) is EPIC-LGN-01 (`MfaService`). This slice is the tenant administrator's call and its rules.

**Stories:** US-TEN09-005

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/accounts/users_router.py` | New. Same file as S1 | `users_router`: `reset_mfa` (POST `/admin/v1/users/{id}/reset-mfa`); same file as S1 | US-TEN09-005 | C-TEN09-05 | ST-TEN09-005-BE-01 |
| `backend/libs/accounts/services/user_reset_service.py` | New | `UserResetService`: `reset_second_factor` [security] | US-TEN09-005 | C-TEN09-05 | ST-TEN09-005-BE-02 |
| `backend/libs/accounts/services/mfa_service.py` | Reuse (EPIC-LGN-01), not in repo. Designed in EPIC-LGN-01 (US-LGN01-009); not in the repo yet; stand-in `FakeMfaService` | `MfaService`: `reset_factor(user_id)` (EPIC-LGN-01; reused, not built here) | US-TEN09-005 | C-TEN09-05 | ST-TEN09-005-BE-03 |
| `backend/libs/accounts/services/test_user_reset_service.py` | New | `TestUserResetService` (J: same tenant only, rollback keeps the old factor) | US-TEN09-005 | C-TEN09-05 | ST-TEN09-005-BE-04 |
| `backend/tests/api/accounts/test_tenant_users_reset_api.py` | New | `TestTenantUsersResetApi` (P: old factor stops, state not registered yet) | US-TEN09-005 | C-TEN09-05 | ST-TEN09-005-BE-05 |
| `backend/tests/security/accounts/test_tenant_users_reset_security.py` | New | `TestTenantUsersResetSecurity` (S: Viewer, other tenant, platform user, old code and old session refused, rate, no secret, audit, failure body) | US-TEN09-005 | C-TEN09-05 | ST-TEN09-005-BE-06 |

**Steps: `UserResetService.reset_second_factor` (C-TEN09-05)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards: role Administrator, tenant of the caller equals the tenant of the user; Viewer, other tenant and platform users refused. {blue}Own account: refused unless ABC decides otherwise (Appendix B point 4).{/blue} | `require_user_admin`, `AdminUserRepository.get_in_tenant`, `RolePermissionPolicy.allows` |
| 2 | Open one transaction. | `UnitOfWork.run` |
| 3 | Invalidate the current factor (the user sets it up again at the next sign-in). | `MfaService.reset_factor` |
| 4 | End every session of the user. | `SessionAuthenticationService.revoke_user_sessions` (EPIC-SEC-01, assumed name) |
| 5 | Write the audit entry; commit. On any failure the old factor stays and nothing changes. | `UserAuditService.record_event` |
| 6 | Return the user with `second_factor` = `not_registered_yet`; no secret, hash or token in the reply or log. | `UserPresenter.present_list` |


### 6.6 S6 Use an invitation link once (back end) - Public call: check the one-time token and hand over a step ticket

A public route (no session). It takes only the token, is rate limited by caller address and answers with one message for every bad link.

**Stories:** US-TEN09-006

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/auth/invitation_router.py` | New. Folder `routers/auth/` not in the repo (EPIC-LGN-01 creates `auth_router.py` there) | `invitation_router`: `redeem_invitation` (POST `/admin/v1/auth/invitation/redeem`) [security] | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-01 |
| `backend/apps/admin_api/schemas/accounts/redeem_invitation_schema.py` | New | `RedeemInvitationSchema`: `check_token` (length, characters) [security] | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-02 |
| `backend/apps/admin_api/dependencies/redeem_limit_dependency.py` | New | `redeem_limit_dependency`: `limit_redeem_by_address` [security] | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-03 |
| `backend/libs/accounts/services/invitation_redeem_service.py` | New | `InvitationRedeemService`: `redeem`, `_refuse_one_message` [security] | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-04 |
| `backend/libs/accounts/ports/step_ticket_port.py` | New | `StepTicketPort`: `issue(user_id, purpose)` (TBD-Future EPIC-LGN-01) | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-05 |
| `backend/libs/accounts/services/signed_step_ticket_service.py` | New | `SignedStepTicketService`: `issue` (single-use signed ticket in Redis; stand-in until LGN-01 fixes the ticket) | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-06 |
| `backend/libs/accounts/errors/invalid_link_exception.py` | New | `InvalidLinkException` (code INVALID_LINK, one message) | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-07 |
| `backend/libs/accounts/services/test_invitation_redeem_service.py` | New | `TestInvitationRedeemService` (J: second use, day 7 clock test, cancelled, replaced, guessed token) | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-08 |
| `backend/tests/api/accounts/test_invitation_redeem_api.py` | New | `TestInvitationRedeemApi` (P: ticket, one message) | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-09 |
| `backend/tests/security/accounts/test_invitation_redeem_security.py` | New | `TestInvitationRedeemSecurity` (S: single use, same message, hash compare, never logged) | US-TEN09-006 | C-TEN09-06 | ST-TEN09-006-BE-10 |

**Steps: `InvitationRedeemService.redeem` (C-TEN09-06)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Rate limit by caller address; check the token shape. | `limit_redeem_by_address`, `RedeemInvitationSchema.check_token` |
| 2 | Hash the token and find the invitation by hash. {blue}The lookup has no tenant yet: it uses one narrow database function that returns only the invitation row for a given hash (Open point D-3).{/blue} | `SecureTokenService.hash_token`, `InvitationRepository.find_by_hash` |
| 3 | Refuse with the one message unless the invitation is pending, within 7 days, not replaced and not cancelled; the message never says which case applies. | `InvitationStatusPolicy.can_move`, `InvalidLinkException` |
| 4 | One transaction: mark used, issue the single-use step ticket, write the audit entry. | `InvitationService.mark_used`, `StepTicketPort.issue`, `UserAuditService.record_event` |
| 5 | Return the role and the ticket; the token is in no log and no reply. | - |


### 6.7 S7 Invitation e-mail through the e-mail service (integration) - Port, time-out, handled failure

The e-mail service is INT-04 (Amazon SES in the cloud-hosted service; the on-premise relay is the customer's).

**Stories:** US-TEN09-007

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/accounts/ports/email_sender_port.py` | New. Port also needed by EPIC-LGN-01 US-LGN01-012: one file; the first LLD to be built creates it | `EmailSenderPort`: `send(message)` with time-out (adapter: the shared outside-call client of EPIC-SEC-01) [security] | US-TEN09-007 | C-TEN09-02, C-TEN09-03 | ST-TEN09-007-IN-01 |
| `backend/libs/accounts/services/invitation_mail_service.py` | New | `InvitationMailService`: `send(invitation, link, email)`, `_clean_text` [security] | US-TEN09-007 | C-TEN09-02, C-TEN09-03 | ST-TEN09-007-IN-02 |
| `backend/libs/accounts/errors/mail_send_failed_exception.py` | New | `MailSendFailedException` (no provider detail) | US-TEN09-007 | C-TEN09-02, C-TEN09-03 | ST-TEN09-007-IN-03 |
| `backend/libs/accounts/services/test_invitation_mail_service.py` | New | `TestInvitationMailService` (J: line breaks removed, time-out, failure rolls back) | US-TEN09-007 | C-TEN09-02 | ST-TEN09-007-IN-04 |
| `backend/tests/api/accounts/test_invitation_mail_api.py` | New | `TestInvitationMailApi` (P, S: mail trap, link not in any log, slow service) | US-TEN09-007 | C-TEN09-02 | ST-TEN09-007-IN-05 |

**Steps: `InvitationMailService.send`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Build the message from the account address held by the service (never a typed address other than the one just validated), with the link and no password or secret. | `InvitationMailService.send` |
| 2 | Remove line-break characters from every user text before it enters a header. | `InvitationMailService._clean_text` |
| 3 | Call the e-mail service through the port with the time-out; growing retry and breaker belong to the shared client. | `EmailSenderPort.send`, outside-call client (EPIC-SEC-01) |
| 4 | Return sent or failed without provider detail; on failure the caller rolls back. | `MailSendFailedException` |


### 6.8 S8 First sign-in from the invitation and effect of the reset (integration) - Hand-off to the sign-in screen of EPIC-LGN-01

Tests only. The sign-in screen states (set password from the invitation, register the authenticator) belong to EPIC-LGN-01; the story ids there are TBD-Future.

**Stories:** US-TEN09-008

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/accounts/test_invitation_to_first_signin_api.py` | New | `TestInvitationToFirstSignIn` (P, S: invite, read link from the mail stub, redeem, set password, register, list shows Registered; second use refused) | US-TEN09-008 | C-TEN09-02, C-TEN09-05, C-TEN09-06 | ST-TEN09-008-IN-01 |
| `frontend/tests/e2e/tenant-users/invitation-and-reset-journey.spec.ts` | New | Playwright: invite, sign-in screen, list shows Registered; approve reset, old code refused, set up again | US-TEN09-008 | C-TEN09-02, C-TEN09-05, C-TEN09-06 | ST-TEN09-008-IN-02 |

**Steps: Journey test (US-TEN09-008)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Invite a colleague; read the link from the e-mail stub. | `RecordingEmailSender` |
| 2 | Redeem the link and complete password and second factor through the sign-in screen. | `InvitationRedeemService.redeem`, EPIC-LGN-01 screens |
| 3 | Read the user list; assert Registered and the chosen role; redeem again and assert the one message. | `UserService.list_users` |
| 4 | Approve the reset; assert the old code and the old session are refused and the user sets up again. | `UserResetService.reset_second_factor` |


### 6.9 S9 Users and roles test pack (integration) - Tenant isolation, role matrix, build checks

The role matrix over every route of this epic, and the dependency audit.

**Stories:** US-TEN09-009

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/security/accounts/test_tenant_users_role_matrix.py` | New | `TestTenantUsersRoleMatrix`, `TestTenantUsersDependencyAudit` (two tenants, Administrator, Viewer, Super Admin, Support; every route) | US-TEN09-009 | C-TEN09-01 to C-TEN09-06 | ST-TEN09-009-IN-01 |
| `frontend/tests/e2e/tenant-users/viewer-menu.spec.ts` | New | Playwright: Viewer sees four pages and this page is hidden | US-TEN09-009 | C-TEN09-01 | ST-TEN09-009-IN-02 |

**Steps: Role matrix (US-TEN09-009)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Create two tenants with an Administrator and a Viewer each; add a Super Admin and a Support user. | Test helpers (EPIC-SEC-01), `backend/tests/data/seed_test_data.py` (exists) |
| 2 | Call list, invite, resend, cancel and reset with the other tenant's identifiers; assert nothing returned or changed and an audit entry each time. | `TestTenantUsersRoleMatrix` |
| 3 | Try every write route as Viewer, as Super Admin and as Support; try a role above one's own. | `TestTenantUsersRoleMatrix` |
| 4 | Run the dependency audit; this epic adds no library. | `TestTenantUsersDependencyAudit`, Pipeline gates (EPIC-SEC-01) |


### 6.10 S10 Tenant Users page: table, roles note, Viewer and refusals (front end) - TEN-16 main view

Page `TenantUsersPage` drawn from `HF-TEN-16-tenant-users-and-roles.html`. Data only through a hook and a service (F8).

**Stories:** US-TEN09-010, US-TEN09-014

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(tenant)/users/tenantusers/page.tsx` | New. `src/app` has only .gitkeep | `page.tsx`: thin, renders `TenantUsersPage` | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-01 |
| `frontend/src/constants/addressMap.ts` | New. File created by the first screen epic | `ROUTES.tenantUsers = '/users/tenantusers'` (one entry) | US-TEN09-010 | - | ST-TEN09-010-FE-02 |
| `frontend/src/features/users/components/TenantUsersPage/` | New. `components/` has only .gitkeep (delete it) | `TenantUsersPage`: loads the list, chooses the state, shows the Invite button for an Administrator | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-03 |
| `frontend/src/features/users/components/UserTable/` | New | `UserTable`: User (name, e-mail as text), Role, Second factor, Actions | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-04 |
| `frontend/src/features/users/components/RolesNote/` | New | `RolesNote`: fixed text of T-D9 | US-TEN09-014 | C-TEN09-01 | ST-TEN09-014-FE-01 |
| `frontend/src/features/users/services/tenantUsers.service.ts` | New. Named apart from the platform users service of EPIC-PLT-04 (F17) | `getTenantUsers`, `inviteUser`, `resendInvitation`, `cancelInvitation`, `resetSecondFactor` | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-05 |
| `frontend/src/features/users/hooks/useTenantUsers.ts` | New | `useTenantUsers` (TanStack Query), keys in `users.keys.ts` | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-06 |
| `frontend/src/features/users/hooks/users.keys.ts` | New | `usersKeys` | US-TEN09-010 | - | ST-TEN09-010-FE-07 |
| `frontend/src/features/users/schemas/tenantUsersReplySchema.ts` | New | `tenantUsersReplySchema` (zod) | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-08 |
| `frontend/src/features/users/types/tenantUsers.types.ts` | New | `TenantUser`, `SecondFactorState`, `PendingInvitation` | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-09 |
| `frontend/src/components/console/ReadOnlyNotice/` | Reuse (shared console piece; New if built here first). Shared console piece, built once by the first epic that needs it | `ReadOnlyNotice` (shared; see EPIC-TEN-08 S5) | US-TEN09-014 | C-TEN09-01 | ST-TEN09-014-FE-02 |
| `frontend/src/components/console/RequestErrorNotice/` | Reuse (shared console piece; New if built here first). Shared console piece | `RequestErrorNotice` (shared) | US-TEN09-014 | C-TEN09-01 | ST-TEN09-014-FE-03 |
| `frontend/src/features/users/index.ts` | Extend (exists, skeleton) | export `TenantUsersPage` (public door, F7) | US-TEN09-010 | - | ST-TEN09-010-FE-10 |
| `frontend/tests/e2e/tenant-users/user-table.spec.ts` | New | Playwright: table of the tenant only, states, text not markup, plain error | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-11 |
| `frontend/tests/e2e/tenant-users/roles-and-viewer.spec.ts` | New | Playwright: roles note, Viewer notice and hidden buttons, refusal messages | US-TEN09-014 | C-TEN09-01 | ST-TEN09-014-FE-04 |
| `frontend/tests/ux/tenant-users.ux.spec.ts` | New | Playwright and axe: one case per HF state (main, invite dialog, invite pending, re-register dialog) | US-TEN09-010 | C-TEN09-01 | ST-TEN09-010-FE-12 |

**Steps: `TenantUsersPage` (stories US-TEN09-010, 014)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Call the hook; parse the reply with the zod schema. | `useTenantUsers`, `tenantUsersReplySchema` |
| 2 | Draw the table: name with e-mail under it (as text, never markup), role, second-factor state as text. | `UserTable` |
| 3 | Role from the session store: Administrator sees `Invite user` and the row actions; Viewer sees `ReadOnlyNotice` and none of them. | `TenantUsersPage`, `ReadOnlyNotice` |
| 4 | Show the roles note. | `RolesNote` |
| 5 | 403 from a platform user or a Viewer write: plain message, nothing changes; 401: go to sign-in; other failures: plain message and request id. | `RequestErrorNotice` |

**HF screen, states and the component that draws each block** (`HF-TEN-16-tenant-users-and-roles.html`; pictures `images/TEN-16-tenant-users-and-roles_main.png`, `_invite-user.png`, `_invite-pending.png`, `_re-register-second-factor.png`)

| HF block | State | Component | Story |
|---|---|---|---|
| Page head: Tenant Users and Roles, Who can use the console | main | `PageHeader` (shared layout piece) | US-TEN09-010 |
| Button Invite user | main | `TenantUsersPage` using `ui/Button` | US-TEN09-010 |
| Table User, Role, Second factor, Actions | main, invite pending | `UserTable` in `ui/Card`, `ui/Table` | US-TEN09-010 |
| Roles card: Roles; Administrator changes settings... | main | `RolesNote` | US-TEN09-014 |
| Read only alert (Viewer) | main | `ReadOnlyNotice` | US-TEN09-014 |


### 6.11 S11 Invite a colleague dialog (front end) - TEN-16 state invite dialog

A react-hook-form dialog with a zod schema (F10).

**Stories:** US-TEN09-011

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/users/components/InviteUserDialog/` | New | `InviteUserDialog`: `onSubmit`, field messages, button off while one call runs | US-TEN09-011 | C-TEN09-02 | ST-TEN09-011-FE-01 |
| `frontend/src/features/users/schemas/inviteUserSchema.ts` | New | `inviteUserSchema` (e-mail up to 254, role Administrator or Viewer, Viewer preselected) | US-TEN09-011 | C-TEN09-02 | ST-TEN09-011-FE-02 |
| `frontend/src/features/users/hooks/useInviteUser.ts` | New | `useInviteUser` (mutation; error, `retryAfter`) | US-TEN09-011 | C-TEN09-02 | ST-TEN09-011-FE-03 |
| `frontend/src/features/users/utils/idempotencyKey.ts` | New. `utils/` allowed by F6; not in the repo | `newIdempotencyKey` (one key per opened dialog) | US-TEN09-011 | C-TEN09-02 | ST-TEN09-011-FE-04 |
| `frontend/tests/e2e/tenant-users/invite-dialog.spec.ts` | New | Playwright: valid, invalid, role list, same message for another tenant, limit, hostile text, twice pressed, mail failure | US-TEN09-011 | C-TEN09-02 | ST-TEN09-011-FE-05 |

**Steps: `InviteUserDialog.onSubmit`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Check the e-mail and role with the schema; show the message beside the field; send nothing when it fails. | `inviteUserSchema` |
| 2 | Press: the button goes off at once and one call is sent with the same `Idempotency-Key`. | `useInviteUser`, `newIdempotencyKey` |
| 3 | 201: close, show the pending banner naming the e-mail (the name is not asked; the e-mail is shown until a name exists). | `PendingInvitationBanner` |
| 4 | 400 naming a field: show it; the typed text is shown as text only. 429: standard message with the wait time, button off until it ends. Mail failure: not sent, no internal detail, try again allowed. | `RequestErrorNotice` |

| HF block | State | Component | Story |
|---|---|---|---|
| Dialog title Invite a colleague; E-mail * with the 7-day hint; Role * with Administrator and Viewer and the Viewer hint; Cancel and Send invitation | invite dialog | `InviteUserDialog` in `ui/Modal`, `ui/Input`, `ui/Select` | US-TEN09-011 |


### 6.12 S12 Pending invitation: banner, Send again, Cancel invitation (front end) - TEN-16 state invite pending

Banner above the table, actions on the pending row.

**Stories:** US-TEN09-012

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/users/components/PendingInvitationBanner/` | New | `PendingInvitationBanner`: text, end date, Send again, Cancel invitation | US-TEN09-012 | C-TEN09-01, C-TEN09-03, C-TEN09-04 | ST-TEN09-012-FE-01 |
| `frontend/src/features/users/components/UserRowActions/` | New | `UserRowActions`: Re-register second factor, Send again, Cancel invitation per row | US-TEN09-012 | C-TEN09-03, C-TEN09-04 | ST-TEN09-012-FE-02 |
| `frontend/src/features/users/hooks/useResendInvitation.ts` | New | `useResendInvitation` | US-TEN09-012 | C-TEN09-03 | ST-TEN09-012-FE-03 |
| `frontend/src/features/users/hooks/useCancelInvitation.ts` | New | `useCancelInvitation` | US-TEN09-012 | C-TEN09-04 | ST-TEN09-012-FE-04 |
| `frontend/tests/e2e/tenant-users/pending-invitation.spec.ts` | New | Playwright: banner, send again, cancel, buttons off while running, limit message | US-TEN09-012 | C-TEN09-01, C-TEN09-03, C-TEN09-04 | ST-TEN09-012-FE-05 |

**Steps: `PendingInvitationBanner` and `UserRowActions`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Show the banner when the list has a pending invitation: sent to the name or e-mail, valid 7 days with the end date, each send cancels the earlier link. | `PendingInvitationBanner` |
| 2 | Send again: button off while the call runs; on success say a new link was sent and the earlier link stops; 429 shows the wait time. | `useResendInvitation` |
| 3 | Cancel invitation: button off while the call runs; on success the pending row and the banner go. | `useCancelInvitation` |

| HF block | State | Component | Story |
|---|---|---|---|
| Heading One invitation is waiting; banner Invitation sent to... | invite pending | `PendingInvitationBanner` in `ui/Alert` | US-TEN09-012 |
| Pending row with Pending and Send again, Cancel invitation | invite pending | `UserRowActions` inside `UserTable` | US-TEN09-012 |


### 6.13 S13 Re-register the second factor dialog (front end) - TEN-16 state re-register dialog

Uses the shared confirm-with-reason piece.

**Stories:** US-TEN09-013

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/users/components/ReRegisterSecondFactorDialog/` | New. Uses `ConfirmWithReason` of EPIC-SEC-01 (not in the repo yet) | `ReRegisterSecondFactorDialog`: names the user, `onApprove`, plain refusal message | US-TEN09-013 | C-TEN09-05 | ST-TEN09-013-FE-01 |
| `frontend/src/features/users/hooks/useResetSecondFactor.ts` | New | `useResetSecondFactor` | US-TEN09-013 | C-TEN09-05 | ST-TEN09-013-FE-02 |
| `frontend/tests/e2e/tenant-users/re-register-dialog.spec.ts` | New | Playwright: approve, refusal message, limit message | US-TEN09-013 | C-TEN09-05 | ST-TEN09-013-FE-03 |

**Steps: `ReRegisterSecondFactorDialog.onApprove`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Open from the row action; the dialog names the user. {blue}Neutral wording instead of His (reported).{/blue} | `UserRowActions` |
| 2 | Approve reset: one call; success says the authenticator stops working at once and the user sets it up again at the next sign-in. | `useResetSecondFactor`, `ConfirmWithReason` |
| 3 | 403 (Viewer, other tenant, platform user): plain message, table unchanged. 429: standard message with the wait time. | `RequestErrorNotice` |

| HF block | State | Component | Story |
|---|---|---|---|
| Dialog Re-register the second factor for <name>? with Cancel and Approve reset | re-register dialog | `ReRegisterSecondFactorDialog` in `ui/Modal` | US-TEN09-013 |


## 7. Contract ownership

| Contract | Method and path | Owner (story or epic) | Used by (stories) | Note |
|---|---|---|---|---|
| C-TEN09-01 | GET `/admin/v1/users` | US-TEN09-001 | US-TEN09-010, US-TEN09-012, US-TEN09-014 | Path from Annex D.4; a Viewer may read the list by the API (Appendix B point 1). |
| C-TEN09-02 | POST `/admin/v1/users` | US-TEN09-002 | US-TEN09-011 | Path from Annex D.4; header `Idempotency-Key`. |
| C-TEN09-03 | POST `/admin/v1/users/{id}/invitation/resend` | US-TEN09-003 | US-TEN09-012 | Path Suggested (Annex D.4 has no resend; Appendix B point 2). |
| C-TEN09-04 | DELETE `/admin/v1/users/{id}/invitation` | US-TEN09-004 | US-TEN09-012 | Path Suggested (Annex D.4 has no cancel; Appendix B point 2). |
| C-TEN09-05 | POST `/admin/v1/users/{id}/reset-mfa` | US-TEN09-005 | US-TEN09-013 | Path from Annex D.4; the reset itself is FR-006.4 of EPIC-LGN-01. |
| C-TEN09-06 | POST `/admin/v1/auth/invitation/redeem` | US-TEN09-006 | - | Public call; path Suggested; consumer: sign-in screen of EPIC-LGN-01. Overlaps C-LGN01-06 (links check): Open point D-1. |

Every contract has one owner. No contract of this epic is reference-only. The reset logic behind C-TEN09-05 is EPIC-LGN-01's `MfaService`; the route is owned here.


### 7a. OWASP control table

Secure coding baseline rows. Codes A01 to A10 are an internal tag, not a claim of compliance. Platform controls are reused by name (EPIC-SEC-01). {blue}CR-baseline{/blue} applies to all rows (Appendix B point 9). The public route C-TEN09-06 must be on the written public list of EPIC-SEC-01 (route inventory test, AC-SEC-PLT-01): Open point D-2.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded | US-TEN09-001 to 005, 009 | tenant_users_scope_dependency.require_user_admin | ST-TEN09-001-BE-02 | AC-SEC-TEN-16-01 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | A Viewer calling a write route directly is refused, nothing changes, the refusal is recorded | US-TEN09-002 to 004, 009, 014 | tenant_users_scope_dependency.require_user_admin | ST-TEN09-001-BE-02 | AC-SEC-TEN-16-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Platform Super Admin and Platform Support are refused on every tenant user route | US-TEN09-001 to 004, 009, 014 | tenant_users_scope_dependency.require_user_reader | ST-TEN09-001-BE-02 | AC-SEC-TEN-16-03 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Only Administrator or Viewer of the inviter's own tenant can be set as role; a platform role or other value is refused | US-TEN09-002 | InviteUserSchema.check_role | ST-TEN09-002-BE-03 | AC-SEC-TEN-16-04 | New (epic-specific role list); schema rule is Reuse request schemas (EPIC-SEC-01) |
| A01 | No one raises their own role or invites a role above their own | US-TEN09-002, 009 | RoleCeilingPolicy.allows_grant | ST-TEN09-002-BE-06 | AC-SEC-TEN-16-05 | New (epic-specific policy) |
| A01 | Only an Administrator of the same tenant can approve a second-factor reset | US-TEN09-005, 013 | UserResetService.reset_second_factor | ST-TEN09-005-BE-02 | AC-SEC-TEN-16-06 | New (epic-specific rule on top of RolePermissionPolicy) |
| A02 | No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list | US-TEN09-001 to 003, 005 | UserPresenter.present_list | ST-TEN09-001-BE-05 | AC-SEC-TEN-16-14 | Reuse Presenters and Logging filter (EPIC-SEC-01) |
| A03 | E-mail checked for format, 254 characters, line breaks, markup and hostile text; role from the list; shown back as text | US-TEN09-002, 010, 011 | InviteUserSchema.check_email | ST-TEN09-002-BE-03 | AC-SEC-TEN-16-12 | Reuse request schemas (EPIC-SEC-01); New schema |
| A04 | Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing | US-TEN09-002, 003, 004, 011, 012 | UserInviteService.invite | ST-TEN09-002-BE-07 | AC-SEC-TEN-16-13 | Reuse IdempotencyService and UnitOfWork (EPIC-SEC-01); New orchestration |
| A05 | Any failure answers with the standard failure body, no stack, query or path | US-TEN09-001, 002, 005, 010 | users_router.list_users | ST-TEN09-001-BE-01 | AC-SEC-TEN-16-17 | Reuse Base exception and exception handler (EPIC-SEC-01) |
| A06 | Dependency audit stops the build on a critical or high finding with a fix; no new library | US-TEN09-009 | TestTenantUsersDependencyAudit.test_audit_blocks_critical | ST-TEN09-009-IN-01 | AC-SEC-TEN-16-18 | Reuse Pipeline gates (EPIC-SEC-01) |
| A07 | An invitation link is used once; refused after use, after 7 days, after cancel or after a newer link, with one message | US-TEN09-003, 006, 008 | InvitationRedeemService.redeem | ST-TEN09-006-BE-04 | AC-SEC-TEN-16-07 | New (epic-specific); token rules Reuse Secure token helper (EPIC-SEC-01) |
| A07 | The link is random and long, only its hash is stored, compared by hash, written to no log | US-TEN09-002, 006 | InvitationService.create_invitation | ST-TEN09-002-BE-08 | AC-SEC-TEN-16-08 | Reuse Secure token helper (EPIC-SEC-01) |
| A07 | After a reset the old authenticator code and old sessions are refused at once | US-TEN09-005, 008 | UserResetService.reset_second_factor | ST-TEN09-005-BE-02 | AC-SEC-TEN-16-09 | Reuse MfaService (EPIC-LGN-01) and SessionAuthenticationService (EPIC-SEC-01) |
| A07 | An e-mail with an account in another tenant gets the same reply as a new e-mail | US-TEN09-002, 011 | UserInviteService.invite | ST-TEN09-002-BE-07 | AC-SEC-TEN-16-10 | New (epic-specific) |
| A07 | Repeated invitations, resends, resets and redeems are limited with the wait time | US-TEN09-002, 003, 005, 012, 013 | user_action_limit_dependency.limit_user_actions | ST-TEN09-002-BE-02 | AC-SEC-TEN-16-11 | Reuse RateLimitService (EPIC-SEC-01) |
| A08 | N/A | - | N/A | - | - | No upload and no update or object accepted from the caller; the link is a random token compared by hash (A07), no serialised data is read |
| A09 | Invite, resend, cancel, reset and each refusal are audited: who, what, which user, when, result | US-TEN09-002 to 005 | UserAuditService.record_event | ST-TEN09-002-BE-10 | AC-SEC-TEN-16-15 | Reuse AuditService (EPIC-SEC-01); New wrapper |
| A10 | The e-mail call times out, the Administrator is told it was not sent, no half invitation remains, no provider detail | US-TEN09-002, 007, 011 | InvitationMailService.send | ST-TEN09-007-IN-02 | AC-SEC-TEN-16-16 | Reuse Outside-call client (EPIC-SEC-01); New port |


## 8. Integration and Dependencies


### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Identity tables, `MfaService`, session revoke | EPIC-LGN-01 | INTERNAL-CONFIRMED | S1, S5 | Repositories and `MfaService.reset_factor` through the `libs.accounts` door | `FakeMfaService`, `FakeSessionRevoker` |
| Sign-in screen: set password from the invitation, register the app | EPIC-LGN-01 | INTERNAL-TBD-Future | S6, S8 | `StepTicketPort.issue`, then the LGN-01 screens | `SignedStepTicketService` (signed single-use ticket) |
| E-mail service INT-04 | HLD 5.3 (X4); Amazon SES (cloud) | EXTERNAL-CONFIRMED | S2, S3, S7 | `EmailSenderPort` and the shared outside-call client | `RecordingEmailSender` (test); on-premise relay is the customer's |
| First administrator invited | EPIC-PLT-01 (FR-001) | INTERNAL-CONFIRMED | S2 | Same `InvitationService` (called by PLT-01) | - |
| Role effect on other screens | EPIC-TEN-01, 07, 08, 10 | INTERNAL-CONFIRMED | S10 | Role list defined here (two roles) | - |
| Single sign-on | None yet (Q-IAM-01) | INTERNAL-TBD-Future | - | None in Phase 1 | None |
| Guards, scope, audit, limits, idempotency, token helper, standard error | EPIC-SEC-01 | INTERNAL-CONFIRMED | S1 to S9 | Platform classes below | Test principals and fakes |
| Console shell and ui kit | Shell work (D-4) | INTERNAL-CONFIRMED | S10 to S13 | 6.0 components | Bare elements with the ported class names |

The LLD of EPIC-SEC-01 is written in parallel. Until it exists, this LLD cites the platform classes by the names of `EPIC-SEC-01-security-baseline/epic.json` section 9c. {blue}The method names in the second column are assumed (Suggested) and are confirmed or renamed when the platform LLD lands; no platform control is redesigned here.{/blue}

| Platform class | Assumed method | Used here for | Source |
|---|---|---|---|
| SessionAuthenticationService | `authenticate(request) -> Principal` (user id, role, tenant id; platform users have no tenant) | Valid session, 15-minute idle end; refuse when the check itself fails (AC-SEC-PLT-23) | EPIC-SEC-01 US-SEC01-001, 015 |
| TenantScopeService | `tenant_for(principal) -> tenant id` | The only source of the tenant filter; request identifiers are ignored (AC-SEC-PLT-02) | EPIC-SEC-01 US-SEC01-002 |
| RolePermissionPolicy | `allows(principal, action) -> bool` | Role rules for 10001, 10002, 20001, 20002; applied again on every direct call (AC-SEC-PLT-03) | EPIC-SEC-01 US-SEC01-001, 003 |
| RateLimitService | `hit(key, rule)` raises the rate-limit exception with the wait time | Per user or caller limits, 429 with Retry-After (AC-SEC-PLT-21) | EPIC-SEC-01 US-SEC01-011 |
| AuditService | `record(entry)` (who, what, target, when, result) | Append-only audit of actions and refusals (AC-SEC-PLT-45, 47) | EPIC-SEC-01 US-SEC01-018 |
| Base exception and exception handler | `handle(exc) -> standard failure body` | One failure body, no stack, query or path (AC-SEC-PLT-23, 28) | EPIC-SEC-01 US-SEC01-026 |
| Header, CORS and no-store middleware | applies headers to every reply | No-store on sensitive routes, header set (AC-SEC-PLT-10, 25) | EPIC-SEC-01 US-SEC01-021 |
| Request schemas rule and repositories rule | parameterised queries only, tenant filter plus row-level security | AC-SEC-PLT-12, 13, 16 | EPIC-SEC-01 US-SEC01-005, 006 |
| Pipeline gates | dependency audit, secrets scan, lock-file install | AC-SEC-PLT-31 to 35 | EPIC-SEC-01 US-SEC01-023 |
| IdempotencyService, UnitOfWork (repeat-protection helpers) | `claim(key)`, `run(fn)` | One effect on repeat; undo on failure (AC-SEC-PLT-20, 24) | EPIC-SEC-01 US-SEC01-010 |
| SecureTokenService (secure token helper) | `new_token()`, `hash_token(token)` | Random link, stored hash (AC-SEC-PLT-11, 37) | EPIC-SEC-01 US-SEC01-013 |
| Outside-call client | `call(fn, timeout)` with retry and breaker | E-mail service (AC-SEC-PLT-52, 53) | EPIC-SEC-01 US-SEC01-027 |


### 8.2 Ports and stand-ins

| Port (named interface) | Methods | Needed from | Stand-in | Resolution trigger |
|---|---|---|---|---|
| `StepTicketPort` | `issue(user_id, purpose) -> ticket` | EPIC-LGN-01 (sign-in screen) | `SignedStepTicketService` | The LGN-01 story set fixes the ticket |
| `EmailSenderPort` | `send(message)` | E-mail service INT-04 | `RecordingEmailSender` (tests); the real adapter is the shared outside-call client | Provider chosen by the host; on-premise relay named by ABC |
| `MfaService.reset_factor` (door of `libs.accounts`) | `reset_factor(user_id)` | EPIC-LGN-01 (FR-006.4) | `FakeMfaService` | LGN-01 reset story built |
| Session revoke | `revoke_user_sessions(user_id)` | EPIC-SEC-01 / EPIC-LGN-01 | `FakeSessionRevoker` | Platform session class built |

| TBD or point (as in the stories) | Stories (no.) | Resolution in this LLD |
|---|---|---|
| Appendix B point 6: the three second-factor states are not defined | TEN09-001 | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. |
| Appendix B point 1: Viewer rights on this page | TEN09-001 | Point 1: Viewer may read the list by the API; the menu hides this page; Viewer sees `ReadOnlyNotice` and no write control if the page is reached. |
| Appendix B point 2: invitation rules and table not in Annex C/D | TEN09-002 | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. |
| Appendix B point 5: e-mail as sign-in name and the cross-tenant e-mail rule | TEN09-002 | Point 5: The invited person is identified by the validated e-mail; the shown name is the e-mail until a name exists; the cross-tenant e-mail rule keeps the same reply. |
| Appendix B point 7: on-premise mail relay | TEN09-002 | Point 7: Port `EmailSenderPort`; invitations cannot be sent in an on-premise install until ABC names the relay. |
| Appendix B point 2: resend call not in Annex D.4 (path suggested) | TEN09-003 | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. |
| Appendix B point 2: cancel call not in Annex D.4 (path suggested) | TEN09-004 | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. |
| Appendix B point 4: self-approval and a tenant with one administrator | TEN09-005 | Point 4: Self-approval refused by default and a tenant with one administrator needs a platform path (Suggested); an Open point, not a blocker. |
| Appendix B point 6: Re-register for a user who has not registered yet | TEN09-005 | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. |
| TBD-Future EPIC-LGN-01: story of the reset itself (FR-006.4) | TEN09-005 | Journey tests (S8) use the LGN-01 screens by their route; story ids filled in when the LGN-01 story set is final. |
| TBD-Future EPIC-LGN-01: shape of the step ticket handed to the sign-in screen | TEN09-006 | Port `StepTicketPort`, stand-in `SignedStepTicketService`, replaced when the LGN-01 stories fix the ticket. |
| Appendix B point 2: redeem call not in Annex D | TEN09-006 | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. |
| Appendix B point 7: on-premise mail relay is the customer's and not contracted | TEN09-007 | Point 7: Port `EmailSenderPort`; invitations cannot be sent in an on-premise install until ABC names the relay. |
| TBD-Future EPIC-LGN-01: stories of the sign-in screen state Set password from the invitation and of the reset (FR-006.1, FR-006.4) | TEN09-008 | Journey tests (S8) use the LGN-01 screens by their route; story ids filled in when the LGN-01 story set is final. |
| Appendix B point 6: second-factor states; the source of the shown name when only an e-mail is invited | TEN09-010 | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. |
| Appendix B point 5: the e-mail as sign-in name; the source of the name shown in the pending banner | TEN09-011 | Point 5: The invited person is identified by the validated e-mail; the shown name is the e-mail until a name exists; the cross-tenant e-mail rule keeps the same reply. |
| Appendix B point 2: resend and cancel calls not in Annex D (paths suggested) | TEN09-012 | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. |
| Appendix B point 4: own reset and the single-administrator tenant | TEN09-013 | Point 4: Self-approval refused by default and a tenant with one administrator needs a platform path (Suggested); an Open point, not a blocker. |
| Appendix B point 6: the action is offered on a user who has not registered yet | TEN09-013 | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. |
| Appendix B point 1: Viewer rights and the read-only notice on a page hidden from the Viewer (the HF notice also mentions export) | TEN09-014 | Point 1: Viewer may read the list by the API; the menu hides this page; Viewer sees `ReadOnlyNotice` and no write control if the page is reached. |


### 8.3 What other epics need from this epic

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-LGN-01 Administrator sign-in and recovery | Redeem call and the invitation to start the first sign-in; the Approve reset action on TEN-16 | C-TEN09-06 (S6), C-TEN09-05 (S5) |
| EPIC-PLT-01 Tenant onboarding | Create and invite the first administrator | `InvitationService.create_invitation` (S2) |
| EPIC-TEN-01, 07, 08, 10 | The role list: Administrator and Viewer | Role rules of S10, `RoleCeilingPolicy` |


### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| Two one-time link stores (this epic and `auth_links` of EPIC-LGN-01) | Two places to keep in step | Open point D-1 |
| Public redeem route is a new unauthenticated door | Guessing attempts | Rate limit by address, one message, 32 random bytes, hash compare |
| Only administrator loses the authenticator | Nobody of the tenant can approve | Appendix B point 4: platform path |
| On-premise mail relay not contracted | No invitations on premise | Appendix B point 7 |


## 9. Build order

| Step | What | Needs | Stories | Stand-in used |
|---|---|---|---|---|
| 1 | `AccountsSettings`, policies (`EmailAddressPolicy`, `RoleCeilingPolicy`, `InvitationStatusPolicy`, `SecondFactorStatePolicy`), exceptions, fakes | Nothing | US-TEN09-001, 002 | - |
| 2 | Migration 0009, `InvitationModel`, `InvitationRepository`, `AdminUserRepository` and `MfaFactorRepository` read and write methods | Step 1; identity tables (LGN-01) | US-TEN09-001, 002 | Fake repositories |
| 3 | `UserService`, list route, presenter, scope dependency | Step 2 | US-TEN09-001 | Test principals |
| 4 | `InvitationService`, `InvitationMailService`, `EmailSenderPort`, `UserInviteService`, invite route | Steps 2, 3 | US-TEN09-002, 007 | `RecordingEmailSender` |
| 5 | Resend and cancel | Step 4 | US-TEN09-003, 004 | - |
| 6 | `UserResetService`, reset route | Step 3; `MfaService` of LGN-01 | US-TEN09-005 | `FakeMfaService`, `FakeSessionRevoker` |
| 7 | `InvitationRedeemService`, redeem route, `StepTicketPort` | Step 4 | US-TEN09-006 | `SignedStepTicketService` |
| 8 | Front end: route, service, schemas, hooks, `TenantUsersPage`, `UserTable`, `RolesNote` | Steps 3 and 6 contracts, shell | US-TEN09-010, 014 | Mock server |
| 9 | `InviteUserDialog`, `PendingInvitationBanner`, `UserRowActions`, `ReRegisterSecondFactorDialog` | Steps 4 to 6, step 8 | US-TEN09-011, 012, 013 | - |
| 10 | Journey, role matrix, dependency audit | All | US-TEN09-008, 009 | LGN-01 screens or their mocks |


## 10. Test plan summary

Test letters follow the stories' test plans: **J** unit (pytest for the back end, Vitest for the front end; the letter J is kept from the skill, where it stood for Jest), **P** API (pytest), **E** end to end (Playwright), **C** contract (pytest and Playwright), **S** security (pytest API or Playwright, one per `AC-SEC` criterion), **UX** one case per screen and state (Playwright, `tests/ux`, added by this LLD from the HF states).

Counts are taken from the stories' test plans (`STORIES-TEN-09-tenant-users-and-roles.html`): **124 cases** (J 21, P 14, E 15, C 13, S 61). Tools: pytest (back end), Vitest and Playwright (front end). Result folders as in the stories.

| Story | Type | J | P | E | C | S | All |
|---|---|---|---|---|---|---|---|
| US-TEN09-001 | BE | 3 | 3 | 0 | 1 | 4 | 11 |
| US-TEN09-002 | BE | 3 | 3 | 0 | 1 | 14 | 21 |
| US-TEN09-003 | BE | 1 | 1 | 0 | 1 | 8 | 11 |
| US-TEN09-004 | BE | 1 | 1 | 0 | 1 | 5 | 8 |
| US-TEN09-005 | BE | 1 | 1 | 0 | 1 | 7 | 10 |
| US-TEN09-006 | BE | 1 | 1 | 0 | 1 | 2 | 5 |
| US-TEN09-007 | INT | 0 | 1 | 1 | 0 | 1 | 3 |
| US-TEN09-008 | INT | 0 | 2 | 2 | 0 | 2 | 6 |
| US-TEN09-009 | INT | 0 | 1 | 1 | 0 | 5 | 7 |
| US-TEN09-010 | FE | 3 | 0 | 3 | 1 | 2 | 9 |
| US-TEN09-011 | FE | 3 | 0 | 3 | 1 | 5 | 12 |
| US-TEN09-012 | FE | 2 | 0 | 2 | 3 | 2 | 9 |
| US-TEN09-013 | FE | 1 | 0 | 1 | 1 | 2 | 5 |
| US-TEN09-014 | FE | 2 | 0 | 2 | 1 | 2 | 7 |
| Total |  | 21 | 14 | 15 | 13 | 61 | 124 |

**Security (S).** One S case per `AC-SEC-TEN-16` criterion of every story that carries it (61 cases in the stories), grouped by the code of 7a. The dedicated OWASP, negative-case and performance suites (O, N, F) are listed here by name once their skills exist.

**UX per screen and state** (added by this LLD; Playwright with axe, `frontend/tests/ux/tenant-users.ux.spec.ts`):

| Case | Screen and state | Check |
|---|---|---|
| UX-TEN16-01 | TEN-16 main | Title, table columns, Invite user button, roles card; Viewer variant hides buttons and shows the notice |
| UX-TEN16-02 | TEN-16 invite dialog | Fields, hints, role list with Viewer preselected, field messages, focus and keyboard |
| UX-TEN16-03 | TEN-16 invite pending | Banner text and end date, Pending row, Send again and Cancel invitation |
| UX-TEN16-04 | TEN-16 re-register dialog | Names the user, neutral wording, Cancel and Approve reset |

**Journeys.** WF: W3 step 2 (first sign-in from the invitation) and the reset journey of W3, owned by EPIC-LGN-01; this epic provides the invite and approve steps. IT: invitation to first sign-in and reset effect (US-TEN09-008: 2 E, 2 P, 2 S); role matrix (US-TEN09-009: 1 E, 1 P, 5 S).


## 11. Open points with a suggested answer

Appendix B points of the epic (AB-1 to AB-10) and design questions met while writing (D-1 to D-5). {blue}Blue = Suggested, to confirm.{/blue}

| # | Open point | Suggested answer | Owner |
|---|---|---|---|
| AB-1 | Viewer rights; HLD role table has no Viewer; read-only notice on a hidden page mentions export | {blue}Confirm T-D9; add Viewer to FR-006 and the HLD; remove the notice from hidden pages; keep two roles.{/blue} | ABC / product owner |
| AB-2 | Invitation rules (7 days, resend cancels earlier link) come from T-D8; Annex D.4 has no resend or cancel; Annex C has no invitation table | {blue}Add the rules to FR-006.2, the two calls to Annex D and the table to Annex C (this LLD gives the columns).{/blue} | Deepmindz architect |
| AB-3 | Remove user and change role are missing details | {blue}Allow both later; forbid removing or demoting the last administrator; end sessions on removal.{/blue} | ABC / product owner |
| AB-4 | Self-approval of a reset; a tenant with one administrator; no recovery codes (L-D4) | {blue}Forbid self-approval; state a platform-administrator path for a single-administrator tenant.{/blue} | ABC / product owner |
| AB-5 | Username versus e-mail; same e-mail in two tenants | {blue}The e-mail is the sign-in name within a tenant; decide the cross-tenant rule; keep one reply for every e-mail.{/blue} | Deepmindz architect |
| AB-6 | Three second-factor states not defined | {blue}Define pending, registered, not registered yet as in 6.1; hide Re-register for not registered yet.{/blue} | Product owner |
| AB-7 | On-premise mail relay is the customer's | {blue}Ask ABC for the relay if on-premise is chosen.{/blue} | ABC |
| AB-8 | Password policy and single sign-on open (Q-IAM-01, Q-IAM-02) | {blue}Keep the baseline values (12 characters, no reuse of the last 5) until answered.{/blue} | ABC |
| AB-9 | Secure coding baseline treated as change request (Q-018) | {blue}Keep; list as CR-baseline on a later invoice.{/blue} | Project owner |
| AB-10 | TLS 1.3 against TLS 1.2 or higher; backup codes in HLD 11 against L-D4 | {blue}Align wording.{/blue} | Deepmindz |
| D-1 | Two link stores: this epic's `invitations` and EPIC-LGN-01 `auth_links`; C-TEN09-06 redeem overlaps C-LGN01-06 (links check); `EmailSenderPort` is wanted by both | {blue}One link table `auth_links` with purpose `invitation`; this epic keeps the invitation row (status, send count) and calls the LGN-01 link service; one redeem route; one e-mail port file. Decide when the LGN-01 LLD lands.{/blue} | Deepmindz architect |
| D-2 | The redeem route is public; EPIC-SEC-01 allows only five public routes | {blue}Add `POST /admin/v1/auth/invitation/redeem` (or the merged LGN-01 call) to the written public list.{/blue} | Deepmindz architect |
| D-3 | Redeem lookup has no tenant, but row-level security needs one | {blue}One narrow security-definer function returning only the row for a given `token_hash`; no other cross-tenant read.{/blue} | Deepmindz architect |
| D-4 | Who builds the console shell, ui kit, `ConfirmWithReason`, `ReadOnlyNotice`, `RequestErrorNotice` | {blue}One shell sub-task before the first screen epic; the first epic that needs a shared piece builds it.{/blue} | Deepmindz |
| D-5 | Test fakes location (`libs/accounts/ports/accounts_fakes.py`) | {blue}Confirm with `check_structure.py`; move under `tests/` if needed.{/blue} | Deepmindz |


## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First LLD (pass 1) for EPIC-TEN-09: 13 slices, 7a OWASP control table, ports and stand-ins, build order, test plan, open points. | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
