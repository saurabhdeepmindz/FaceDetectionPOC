# Sub-tasks US-TEN09-002 Invite a colleague with a role

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-002. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-002 Invite a colleague with a role (BE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S2 (6.2); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 21 cards (ST-TEN09-002-BE-01 to ST-TEN09-002-BE-21) |
| Contracts | C-TEN09-02; uses none |
| Test cases | 21 (14 security) |
| Test-pack card | ST-TEN09-002-BE-21 |
| Register overrides on cards | 6 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-002.1 | AC-TEN-16-02 | {blue}Given a valid e-mail and a role, when the Administrator sends the invitation, then an invitation is sent by e-mail with a one-time link valid for 7 days and the reply gives the pending state with the end date.{/blue} | TC-TEN09-002-J01, TC-TEN09-002-P01 | ST-TEN09-002-BE-02, ST-TEN09-002-BE-03, ST-TEN09-002-BE-04, ST-TEN09-002-BE-07, ST-TEN09-002-BE-09, ST-TEN09-002-BE-17, ST-TEN09-002-BE-18, ST-TEN09-002-BE-19, ST-TEN09-002-BE-01, ST-TEN09-002-BE-08, ST-TEN09-002-BE-20 |
| TEN09-002.2 | AC-TEN-16-03 | {blue}Given an e-mail that is empty or not an e-mail address, or a role that is missing, when it is sent to the server, then the server refuses it with a message naming the field and nothing is sent.{/blue} | TC-TEN09-002-J02, TC-TEN09-002-P02 | ST-TEN09-002-BE-07, ST-TEN09-002-BE-09, ST-TEN09-002-BE-17, ST-TEN09-002-BE-18, ST-TEN09-002-BE-19, ST-TEN09-002-BE-01, ST-TEN09-002-BE-20 |
| TEN09-002.3 | AC-TEN-16-04 | {blue}Given the role value, when it is checked, then only Administrator and Viewer are accepted.{/blue} | TC-TEN09-002-J03, TC-TEN09-002-P03 | ST-TEN09-002-BE-02, ST-TEN09-002-BE-03, ST-TEN09-002-BE-05, ST-TEN09-002-BE-06, ST-TEN09-002-BE-09, ST-TEN09-002-BE-17, ST-TEN09-002-BE-18, ST-TEN09-002-BE-19, ST-TEN09-002-BE-01, ST-TEN09-002-BE-07, ST-TEN09-002-BE-08, ST-TEN09-002-BE-20 |
| TEN09-002.4 | AC-SEC-TEN-16-01 | Given a signed-in user of tenant A, when they call the invitation with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-002-S01 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-21 |
| TEN09-002.5 | AC-SEC-TEN-16-02 | {blue}Given a Viewer, when they call the invitation directly on the API (buttons hidden or not), then the server refuses it, nothing changes and the refusal is recorded.{/blue} | TC-TEN09-002-S02 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-21 |
| TEN09-002.6 | AC-SEC-TEN-16-03 | {blue}Given a Platform Super Admin or Platform Support user, when they call the invitation, then the server refuses them; platform users are managed through the platform routes only.{/blue} | TC-TEN09-002-S03 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-21 |
| TEN09-002.7 | AC-SEC-TEN-16-04 | Given an invitation, when the role is set, then only Administrator or Viewer of the inviter's own tenant can be set; a platform role, another tenant or any other value is refused by the server. | TC-TEN09-002-S04 | ST-TEN09-002-BE-03, ST-TEN09-002-BE-21 |
| TEN09-002.8 | AC-SEC-TEN-16-05 | {blue}Given a user of the tenant, when they try to raise their own role or send an invitation with a role higher than their own, then the server refuses it.{/blue} | TC-TEN09-002-S05 | ST-TEN09-002-BE-06, ST-TEN09-002-BE-21 |
| TEN09-002.9 | AC-SEC-TEN-16-08 | {blue}Given an invitation link is produced, when it is stored, then it cannot be guessed (random and long), the stored form is a hash and not the link itself, and the link is written to no log and no reply.{/blue} | TC-TEN09-002-S06 | ST-TEN09-002-BE-08, ST-TEN09-002-BE-21 |
| TEN09-002.10 | AC-SEC-TEN-16-10 | {blue}Given an e-mail address that already has an account in another tenant, when an invitation is sent, then the reply to the Administrator is the same as for a new address and does not reveal whether the account exists elsewhere.{/blue} | TC-TEN09-002-S07 | ST-TEN09-002-BE-07, ST-TEN09-002-BE-21 |
| TEN09-002.11 | AC-SEC-TEN-16-11 | {blue}Given repeated invitations above the stated rate, when they are sent, then they are limited with the standard error and the wait time.{/blue} | TC-TEN09-002-S08 | ST-TEN09-002-BE-02, ST-TEN09-002-BE-21 |
| TEN09-002.12 | AC-SEC-TEN-16-12 | Given an e-mail with wrong format, over 254 characters, line-break characters, markup or hostile strings, or a role not on the list, when it is sent to the server, then it is refused with the standard error naming the field, nothing is saved and no e-mail leaves. | TC-TEN09-002-S09 | ST-TEN09-002-BE-03, ST-TEN09-002-BE-21 |
| TEN09-002.13 | AC-SEC-TEN-16-13 | {blue}Given Send invitation replayed or pressed twice, when the second request arrives, then only one invitation is valid and one e-mail is sent. If any step fails, no user row, invitation row or audit entry of this call remains (rollback test).{/blue} | TC-TEN09-002-S10 | ST-TEN09-002-BE-07, ST-TEN09-002-BE-21 |
| TEN09-002.14 | AC-SEC-TEN-16-14 | Given any reply or log of the invitation, when it is read, then it holds no password, no hash, no second-factor secret, no invitation link and no token. | TC-TEN09-002-S11 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-21 |
| TEN09-002.15 | AC-SEC-TEN-16-15 | Given an invitation or a refused access, when it happens, then an audit entry records who, what, which user, when and result, and it cannot be changed by tenant users. | TC-TEN09-002-S12 | ST-TEN09-002-BE-10, ST-TEN09-002-BE-21 |
| TEN09-002.16 | AC-SEC-TEN-16-16 | {blue}Given the e-mail service is slow or failing, when an invitation is sent, then the call times out, the Administrator is told it was not sent, no half invitation remains and no internal detail is returned.{/blue} | TC-TEN09-002-S13 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-21 |
| TEN09-002.17 | AC-SEC-TEN-16-17 | Given any failure of the invitation route, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN09-002-S14 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-21 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-02 | TC-TEN09-002-C02 | ST-TEN09-002-BE-01, ST-TEN09-002-BE-03, ST-TEN09-002-BE-04, ST-TEN09-002-BE-20 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse RolePermissionPolicy (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse RateLimitService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse IdempotencyService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse UnitOfWork (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse SecureTokenService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse IstDayService (libs/common) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port Session revoke (`revoke_user_sessions(user_id)`) | EPIC-SEC-01 / EPIC-LGN-01 | `FakeSessionRevoker` (trigger: Platform session class built) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-002-BE-17 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | the test file `backend/libs/accounts/services/test_user_invite_service.py` itself (red) |
| 2 | ST-TEN09-002-BE-18 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | the test file `backend/libs/accounts/services/test_invitation_service.py` itself (red) |
| 3 | ST-TEN09-002-BE-19 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | the test file `backend/libs/accounts/policies/test_invitation_status_policy.py` itself (red) |
| 4 | ST-TEN09-002-BE-20 | TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-C02 | the test file `backend/tests/api/accounts/test_tenant_users_invite_api.py` itself (red) |
| 5 | ST-TEN09-002-BE-21 | TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S04, TC-TEN09-002-S05, TC-TEN09-002-S06, TC-TEN09-002-S07, TC-TEN09-002-S08, TC-TEN09-002-S09, TC-TEN09-002-S10, TC-TEN09-002-S11, TC-TEN09-002-S12, TC-TEN09-002-S13, TC-TEN09-002-S14 | the test file `backend/tests/security/accounts/test_tenant_users_invite_security.py` itself (red) |
| 6 | ST-TEN09-002-BE-14 | smoke case | `backend/migrations/versions/0005_auth_links_and_reset_requests.py`: Alembic revision 0005 (EPIC-LGN-01): check it holds the columns this ... |
| 7 | ST-TEN09-002-BE-15 | smoke case | `backend/libs/accounts/errors/duplicate_user_exception.py`: DuplicateUserException (field email; INVALID_REQUEST) |
| 8 | ST-TEN09-002-BE-13 | smoke case | `backend/libs/accounts/models/auth_link_model.py`: AuthLinkModel (purpose invitation); there is no AuthLinkModel |
| 9 | ST-TEN09-002-BE-16 | smoke case | `backend/libs/accounts/ports/accounts_fakes.py`: RecordingEmailSender, FakeStepTicket, FakeMfaService, ... |
| 10 | ST-TEN09-002-BE-05 | TC-TEN09-002-J03 | `backend/libs/accounts/policies/email_address_policy.py`: EmailAddressPolicy: normalise (trim, lower case, 254 limit, no line ... |
| 11 | ST-TEN09-002-BE-06 | TC-TEN09-002-J03, TC-TEN09-002-S05 | `backend/libs/accounts/policies/role_ceiling_policy.py`: RoleCeilingPolicy: allows_grant(inviter_role, target_role) |
| 12 | ST-TEN09-002-BE-09 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | `backend/libs/accounts/policies/invitation_status_policy.py`: InvitationStatusPolicy: can_move(from_status, to_status) (pending to ... |
| 13 | ST-TEN09-002-BE-11 | smoke case | `backend/libs/accounts/repositories/auth_link/contract.py`: AuthLinkRepository (Protocol): read methods this epic needs, ... |
| 14 | ST-TEN09-002-BE-12 | smoke case | `backend/libs/accounts/repositories/auth_link/database.py`: DatabaseAuthLinkRepository: the same read methods (parameterised, ... |
| 15 | ST-TEN09-002-BE-03 | TC-TEN09-002-J01, TC-TEN09-002-J03, TC-TEN09-002-S04, TC-TEN09-002-S09, TC-TEN09-002-C02 | `backend/apps/admin_api/schemas/accounts/invite_user_schema.py`: InviteUserSchema: check_email, check_role |
| 16 | ST-TEN09-002-BE-04 | TC-TEN09-002-J01, TC-TEN09-002-C02 | `backend/apps/admin_api/schemas/accounts/invitation_reply_schema.py`: InvitationReplySchema (pending state with the end date) |
| 17 | ST-TEN09-002-BE-02 | TC-TEN09-002-J01, TC-TEN09-002-J03, TC-TEN09-002-S08 | `backend/apps/admin_api/dependencies/user_action_limit_dependency.py`: user_action_limit_dependency: limit_user_actions(action) for invite, ... |
| 18 | ST-TEN09-002-BE-07 | TC-TEN09-002-J01, TC-TEN09-002-P01, TC-TEN09-002-J02, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-S07, TC-TEN09-002-S10 | `backend/libs/accounts/services/user_invite_service.py`: UserInviteService: invite, _create_pending_user |
| 19 | ST-TEN09-002-BE-08 | TC-TEN09-002-P01, TC-TEN09-002-P03, TC-TEN09-002-S06 | `backend/libs/accounts/services/invitation_service.py`: InvitationService: create_invitation, replace_invitation, cancel, ... |
| 20 | ST-TEN09-002-BE-10 | TC-TEN09-002-S12 | `backend/libs/accounts/services/user_audit_service.py`: UserAuditService: record_event(actor, action, user_id, result) (wraps ... |
| 21 | ST-TEN09-002-BE-01 | TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S11, TC-TEN09-002-S13, TC-TEN09-002-S14, TC-TEN09-002-C02 | `backend/apps/admin_api/routers/accounts/users_router.py`: users_router: invite_user (POST /admin/v1/users, header ... |

## 5. The sub-tasks

### ST-TEN09-002-BE-01 users_router: invite_user ; same file as S1

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/accounts/users_router.py` (New; Same file as S1) |
| Classes and methods | `users_router`: `invite_user` (POST `/admin/v1/users`, header `Idempotency-Key`); same file as S1. Contract: C-TEN09-02 |
| What to do | 1. Add to `backend/apps/admin_api/routers/accounts/users_router.py` (the file is created by ST-TEN09-001-BE-01; if that card is not done yet, create the file with this part only).<br>2. Add the route function(s) `users_router`, `invite_user` to `backend/apps/admin_api/routers/accounts/users_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. The LLD gives no separate steps for this file: build what the file row says (`users_router`: `invite_user` (POST `/admin/v1/users`, header `Idempotency-Key`); same file as S1).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S11, TC-TEN09-002-S13, TC-TEN09-002-S14, TC-TEN09-002-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-01 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-02 user_action_limit_dependency: limit_user_actions for invite, resend, ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/user_action_limit_dependency.py` (New) |
| Classes and methods | `user_action_limit_dependency`: `limit_user_actions(action)` for invite, resend, reset [security]. Contract: C-TEN09-02 |
| What to do | 1. Create `backend/apps/admin_api/dependencies/user_action_limit_dependency.py`.<br>2. Add the guard function(s) `user_action_limit_dependency`, `limit_user_actions`. Read the principal from the session through the platform classes (never from the request), refuse the wrong role or tenant with the standard error, and record the refusal.<br>3. LLD S2, UserInviteService.invite, step 1: Guards: Administrator of the tenant only; Viewer, platform users refused; rate limit per user; tenant from the session.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-02 (`require_user_admin`); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J01, TC-TEN09-002-J03, TC-TEN09-002-S08. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| OWASP | A07 · AC-SEC-TEN-16-11 · Repeated invitations, resends, resets and redeems are limited with the wait time |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-002-S08` of AC-SEC-TEN-16-11 pass, and `@owasp A07 AC-SEC-TEN-16-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 no session, 403 wrong role or platform user or other tenant, 429 limit, 5xx standard body; one test per branch, ids TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S04, TC-TEN09-002-S05, TC-TEN09-002-S06. |

### ST-TEN09-002-BE-03 InviteUserSchema: check_email, check_role

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/accounts/invite_user_schema.py` (New) |
| Classes and methods | `InviteUserSchema`: `check_email`, `check_role` [security]. Contract: C-TEN09-02 |
| What to do | 1. Create `backend/apps/admin_api/schemas/accounts/invite_user_schema.py`.<br>2. Add the schema `InviteUserSchema`, `check_email`, `check_role`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. LLD S2, UserInviteService.invite, step 2: Validate e-mail and role; role must be Administrator or Viewer and not above the inviter's own.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-05 (`EmailAddressPolicy.normalise`); ST-TEN09-002-BE-06 (`RoleCeilingPolicy.allows_grant`); ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J01, TC-TEN09-002-J03, TC-TEN09-002-S04, TC-TEN09-002-S09, TC-TEN09-002-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| OWASP | A01 · AC-SEC-TEN-16-04 · Only Administrator or Viewer of the inviter's own tenant can be set as role; a platform role or other value is refused; A03 · AC-SEC-TEN-16-12 · E-mail checked for format, 254 characters, line breaks, markup and hostile text; role from the list; shown back as text |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-002-S04` of AC-SEC-TEN-16-04, `TC-TEN09-002-S09` of AC-SEC-TEN-16-12 pass, and `@owasp A01, A03 AC-SEC-TEN-16-04, AC-SEC-TEN-16-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-04 InvitationReplySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/accounts/invitation_reply_schema.py` (New) |
| Classes and methods | `InvitationReplySchema` (pending state with the end date). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/apps/admin_api/schemas/accounts/invitation_reply_schema.py`.<br>2. Add the schema `InvitationReplySchema`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. The LLD gives no separate steps for this file: build what the file row says (`InvitationReplySchema` (pending state with the end date)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J01, TC-TEN09-002-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-04 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-05 EmailAddressPolicy: normalise

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/email_address_policy.py` (New) |
| Classes and methods | `EmailAddressPolicy`: `normalise` (trim, lower case, 254 limit, no line breaks, no markup) [security]. Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/policies/email_address_policy.py`.<br>2. Add the pure rule class `EmailAddressPolicy`, `normalise`. No database, no clock call except the shared day helper, no side effect.<br>3. LLD S2, UserInviteService.invite, step 2: Validate e-mail and role; role must be Administrator or Viewer and not above the inviter's own.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-06 (`RoleCeilingPolicy.allows_grant`); ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-06 RoleCeilingPolicy: allows_grant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/role_ceiling_policy.py` (New) |
| Classes and methods | `RoleCeilingPolicy`: `allows_grant(inviter_role, target_role)` [security]. Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/policies/role_ceiling_policy.py`.<br>2. Add the pure rule class `RoleCeilingPolicy`, `allows_grant`. No database, no clock call except the shared day helper, no side effect.<br>3. LLD S2, UserInviteService.invite, step 2: Validate e-mail and role; role must be Administrator or Viewer and not above the inviter's own.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-05 (`EmailAddressPolicy.normalise`); ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J03, TC-TEN09-002-S05. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| OWASP | A01 · AC-SEC-TEN-16-05 · No one raises their own role or invites a role above their own |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-002-S05` of AC-SEC-TEN-16-05 pass, and `@owasp A01 AC-SEC-TEN-16-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-07 UserInviteService: invite, _create_pending_user

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/accounts/services/user_invite_service.py` (New) |
| Classes and methods | `UserInviteService`: `invite`, `_create_pending_user`. Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/services/user_invite_service.py`.<br>2. Add the service `UserInviteService`, `invite`, `_create_pending_user`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S2, UserInviteService.invite, step 1: Guards: Administrator of the tenant only; Viewer, platform users refused; rate limit per user; tenant from the session.<br>4. LLD S2, UserInviteService.invite, step 2: Validate e-mail and role; role must be Administrator or Viewer and not above the inviter's own.<br>5. LLD S2, UserInviteService.invite, step 3: Claim the `Idempotency-Key`; a replay returns the first result and sends nothing again.<br>6. LLD S2, UserInviteService.invite, step 4: Open one transaction.<br>7. LLD S2, UserInviteService.invite, step 5: Create the pending user in the inviter's tenant; an e-mail already a user of this tenant is refused naming `email`; an e-mail with an account in another tenant is treated like a new one.<br>8. LLD S2, UserInviteService.invite, step 6: Create the invitation: random token, only its hash stored, ends in 7 days, send count 1.<br>9. LLD S2, UserInviteService.invite, step 7: Write the audit entry (who, invite, which user, when, result).<br>10. LLD S2, UserInviteService.invite, step 8: Send the e-mail inside the time-out; on failure roll back everything and answer that it was not sent.<br>11. LLD S2, UserInviteService.invite, step 9: Commit and return the pending state with the end date; the link is never in the reply or a log.<br>12. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-02 (`require_user_admin`); ST-TEN09-002-BE-02 (`limit_user_actions`); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); ST-TEN09-002-BE-03 (`InviteUserSchema.check_email`); ST-TEN09-002-BE-05 (`EmailAddressPolicy.normalise`); ST-TEN09-002-BE-06 (`RoleCeilingPolicy.allows_grant`); Reuse IdempotencyService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); ST-TEN09-001-BE-08 (`AdminUserRepository.create_pending`); ST-TEN09-002-BE-15 (`DuplicateUserException`); ST-TEN09-002-BE-08 (`InvitationService.create_invitation`); Reuse SecureTokenService (EPIC-SEC-01); ST-TEN09-002-BE-10 (`UserAuditService.record_event`); ST-TEN09-007-IN-02 (`InvitationMailService.send`); ST-TEN09-001-BE-05 (`UserPresenter.present_invitation`); ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J01, TC-TEN09-002-P01, TC-TEN09-002-J02, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-S07, TC-TEN09-002-S10. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| OWASP | A04 · AC-SEC-TEN-16-13 · Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing; A07 · AC-SEC-TEN-16-10 · An e-mail with an account in another tenant gets the same reply as a new e-mail |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-002-S10` of AC-SEC-TEN-16-13, `TC-TEN09-002-S07` of AC-SEC-TEN-16-10 pass, and `@owasp A04, A07 AC-SEC-TEN-16-10, AC-SEC-TEN-16-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN09-002-J02, TC-TEN09-002-P02, TC-TEN09-002-S01, TC-TEN09-002-S02; Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN09-002-J01, TC-TEN09-002-P01. |

### ST-TEN09-002-BE-08 InvitationService: create_invitation, replace_invitation, cancel, ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/invitation_service.py` (New). **Register DR-04:** No second link store: create, replace and cancel call `CredentialLinkService` (`create_invitation`, `cancel_open_links`, `mark_used`) and `AuthLinkRepository` of EPIC-LGN-01. This class keeps only the 7-day rule and the status mapping. |
| Classes and methods | `InvitationService`: `create_invitation`, `replace_invitation`, `cancel`, `expires_at` [security]. Contract: C-TEN09-02 |
| What to do | 1. Register DR-04: No second link store: create, replace and cancel call `CredentialLinkService` (`create_invitation`, `cancel_open_links`, `mark_used`) and `AuthLinkRepository` of EPIC-LGN-01. This class keeps only the 7-day rule and the status mapping.<br>2. Create `backend/libs/accounts/services/invitation_service.py`.<br>3. Add the service `InvitationService`, `create_invitation`, `replace_invitation`, `cancel`, `expires_at`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. LLD S2, UserInviteService.invite, step 6: Create the invitation: random token, only its hash stored, ends in 7 days, send count 1.<br>5. LLD S2, InvitationService, step 1: Token: at least 32 random bytes from the secure source; the stored value is its hash; the link is built once and handed to the mail service only.<br>6. LLD S2, InvitationService, step 3: `expires_at` is now plus `invite_ttl_days` (7) by the one IST clock.<br>7. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse SecureTokenService (EPIC-SEC-01); Reuse IstDayService (libs/common); ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-P01, TC-TEN09-002-P03, TC-TEN09-002-S06. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| OWASP | A07 · AC-SEC-TEN-16-08 · The link is random and long, only its hash is stored, compared by hash, written to no log |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-002-S06` of AC-SEC-TEN-16-08 pass, and `@owasp A07 AC-SEC-TEN-16-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN09-002-J02, TC-TEN09-002-P02, TC-TEN09-002-S01, TC-TEN09-002-S02; Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN09-002-J01, TC-TEN09-002-P01. |

### ST-TEN09-002-BE-09 InvitationStatusPolicy: can_move

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/invitation_status_policy.py` (New). **Register DR-04:** The statuses map onto `AuthLinkState` of EPIC-LGN-01; this policy stays here as the small table of allowed moves. |
| Classes and methods | `InvitationStatusPolicy`: `can_move(from_status, to_status)` (pending to used, cancelled, replaced, expired) [security]. Contract: C-TEN09-02 |
| What to do | 1. Register DR-04: The statuses map onto `AuthLinkState` of EPIC-LGN-01; this policy stays here as the small table of allowed moves.<br>2. Create `backend/libs/accounts/policies/invitation_status_policy.py`.<br>3. Add the pure rule class `InvitationStatusPolicy`, `can_move`. No database, no clock call except the shared day helper, no side effect.<br>4. LLD S2, InvitationService, step 2: A status change is allowed only along: pending to used, cancelled, replaced or expired; nothing leaves a final status.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `InvitationService` and `InvitationStatusPolicy`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-10 UserAuditService: record_event

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/user_audit_service.py` (New) |
| Classes and methods | `UserAuditService`: `record_event(actor, action, user_id, result)` (wraps `AuditService.record`). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/services/user_audit_service.py`.<br>2. Add the service `UserAuditService`, `record_event`, `AuditService.record`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S2, UserInviteService.invite, step 7: Write the audit entry (who, invite, which user, when, result).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN09-002-BE-21: TC-TEN09-002-S12. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| OWASP | A09 · AC-SEC-TEN-16-15 · Invite, resend, cancel, reset and each refusal are audited: who, what, which user, when, result |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-002-S12` of AC-SEC-TEN-16-15 pass, and `@owasp A09 AC-SEC-TEN-16-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-11 AuthLinkRepository : read methods this epic needs, pending_for_users, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/repositories/auth_link/contract.py` (Extend (owner EPIC-LGN-01, ST-LGN01-007-BE-07; New if built first)). **Register DR-04:** The `invitations` table is dropped: an invitation is a row of `auth_links` with purpose invitation. |
| Classes and methods | `AuthLinkRepository` (Protocol): read methods this epic needs, `pending_for_users`, `find_by_hash` (add only if EPIC-LGN-01 lacks them). Contract: C-TEN09-02 (LLD says: `InvitationRepository` (Protocol): `add`, `get_pending_for_user`, `pending_for_users`, `mark`, `find_by_hash`) |
| What to do | 1. Register DR-04: The `invitations` table is dropped: an invitation is a row of `auth_links` with purpose invitation.<br>2. Extend `backend/libs/accounts/repositories/auth_link/contract.py`.<br>3. Add the repository contract `AuthLinkRepository`, `pending_for_users`, `find_by_hash` (Protocol): names and signatures only; the tenant comes from the caller.<br>4. The LLD gives no separate steps for this file: build what the file row says (`AuthLinkRepository` (Protocol): read methods this epic needs, `pending_for_users`, `find_by_hash` (add only if EPIC-LGN-01 lacks them)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-002-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-11 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-12 DatabaseAuthLinkRepository: the same read methods

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/auth_link/database.py` (Extend (owner EPIC-LGN-01, ST-LGN01-007-BE-07; New if built first)). **Register DR-04:** Same reason as ST-TEN09-002-BE-11: one link table. |
| Classes and methods | `DatabaseAuthLinkRepository`: the same read methods (parameterised, tenant filter). Contract: C-TEN09-02 (LLD says: `DatabaseInvitationRepository`) |
| What to do | 1. Register DR-04: Same reason as ST-TEN09-002-BE-11: one link table.<br>2. Extend `backend/libs/accounts/repositories/auth_link/database.py`.<br>3. Add the database repository `DatabaseAuthLinkRepository`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>4. The LLD gives no separate steps for this file: build what the file row says (`DatabaseAuthLinkRepository`: the same read methods (parameterised, tenant filter)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-002-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-12 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-13 AuthLinkModel ; there is no AuthLinkModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/auth_link_model.py` (Reuse (EPIC-LGN-01, ST-LGN01-007-BE-08)). **Register DR-04:** No `InvitationModel`: the model of `auth_links` is used. |
| Classes and methods | `AuthLinkModel` (purpose invitation); there is no `AuthLinkModel`. Contract: C-TEN09-02 (LLD says: `InvitationModel` (invitation_id, tenant_id, user_id, token_hash, status, expires_at, send_count, created_by, created_at) |
| What to do | 1. Register DR-04: No `InvitationModel`: the model of `auth_links` is used.<br>2. Do not rebuild `backend/libs/accounts/models/auth_link_model.py`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `AuthLinkModel` (purpose invitation); there is no `AuthLinkModel`.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-002-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-13 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-14 0005_auth_links_and_reset_requests.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0005_auth_links_and_reset_requests.py` (Reuse (EPIC-LGN-01 owns 0005)). **Register DR-04, DR-11, DR-12:** There is no `0009_invitations`: number 0009 is `api_keys` (EPIC-TEN-05). This card only checks the columns and asks the owner for any that are missing. |
| Classes and methods | Alembic revision 0005 (EPIC-LGN-01): check it holds the columns this epic reads; `admin_users.status` is part of the accounts tables of 0001 (DR-12). Contract: C-TEN09-02 (LLD says: Alembic revision: table `invitations`, row-level security policy, unique `token_hash`, index `(tenant_id, user_id)`; add) |
| What to do | 1. Register DR-04, DR-11, DR-12: There is no `0009_invitations`: number 0009 is `api_keys` (EPIC-TEN-05). This card only checks the columns and asks the owner for any that are missing.<br>2. Do not rebuild `backend/migrations/versions/0005_auth_links_and_reset_requests.py`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: Alembic revision 0005 (EPIC-LGN-01): check it holds the columns this epic reads; `admin_users.status` is part of the accounts tables of 0001 (DR-12).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-002-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-14 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-15 DuplicateUserException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/duplicate_user_exception.py` (New) |
| Classes and methods | `DuplicateUserException` (field `email`; INVALID_REQUEST). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/errors/duplicate_user_exception.py`.<br>2. Add the exception `DuplicateUserException`, `email`: a fixed code and a plain message, no internal or provider detail.<br>3. LLD S2, UserInviteService.invite, step 5: Create the pending user in the inviter's tenant; an e-mail already a user of this tenant is refused naming `email`; an e-mail with an account in another tenant is treated like a new one.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-002-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `UserInviteService.invite` (30 lines at most; helpers split out)` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-16 RecordingEmailSender, FakeStepTicket, FakeMfaService, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/ports/accounts_fakes.py` (New; Location to confirm with `check_structure.py` (Open point D-5)) |
| Classes and methods | `RecordingEmailSender`, `FakeStepTicket`, `FakeMfaService`, `FakeSessionRevoker` (test stand-ins). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/ports/accounts_fakes.py`.<br>2. Add the test stand-ins `RecordingEmailSender`, `FakeStepTicket`, `FakeMfaService`, `FakeSessionRevoker`. They are bound only in tests; the production profile refuses them.<br>3. The LLD gives no separate steps for this file: build what the file row says (`RecordingEmailSender`, `FakeStepTicket`, `FakeMfaService`, `FakeSessionRevoker` (test stand-ins)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-002-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-002-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-16 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-17 test_user_invite_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_user_invite_service.py` (New) |
| Classes and methods | `TestUserInviteService` (one invitation, rollback, same reply for another tenant's e-mail). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/services/test_user_invite_service.py` (New) before any code card is started.<br>2. Write these cases, red first: one invitation, rollback, same reply for another tenant's e-mail.<br>3. Name each case with its id: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03. Pack card: ST-TEN09-002-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-17 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-18 test_invitation_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_invitation_service.py` (New) |
| Classes and methods | `TestInvitationService` (random link, only the hash stored, seven days, clock test). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/services/test_invitation_service.py` (New) before any code card is started.<br>2. Write these cases, red first: random link, only the hash stored, seven days, clock test.<br>3. Name each case with its id: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03. Pack card: ST-TEN09-002-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-18 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-19 test_invitation_status_policy.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/test_invitation_status_policy.py` (New) |
| Classes and methods | `TestInvitationStatusPolicy`, `TestRoleCeilingPolicy`, `TestEmailAddressPolicy`. Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/policies/test_invitation_status_policy.py` (New) before any code card is started.<br>2. Write these cases, red first: `TestInvitationStatusPolicy`, `TestRoleCeilingPolicy`, `TestEmailAddressPolicy`.<br>3. Name each case with its id: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03. Pack card: ST-TEN09-002-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-19 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-20 test_tenant_users_invite_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/accounts/test_tenant_users_invite_api.py` (New) |
| Classes and methods | `TestTenantUsersInviteApi` (P: 201, field messages, duplicate, mail failure). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/tests/api/accounts/test_tenant_users_invite_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: 201, field messages, duplicate, mail failure.<br>3. Name each case with its id: TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-C02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-C02. Pack card: ST-TEN09-002-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-20 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-002-BE-21 test_tenant_users_invite_security.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/accounts/test_tenant_users_invite_security.py` (New) |
| Classes and methods | `TestTenantUsersInviteSecurity` (S: role, ceiling, link storage, same reply, rate, hostile input, repeat, audit). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/tests/security/accounts/test_tenant_users_invite_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: role, ceiling, link storage, same reply, rate, hostile input, repeat, audit.<br>3. Name each case with its id: TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S04, TC-TEN09-002-S05, TC-TEN09-002-S06, TC-TEN09-002-S07, TC-TEN09-002-S08, TC-TEN09-002-S09, TC-TEN09-002-S10, TC-TEN09-002-S11, TC-TEN09-002-S12, TC-TEN09-002-S13, TC-TEN09-002-S14.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S04, TC-TEN09-002-S05, TC-TEN09-002-S06, TC-TEN09-002-S07, TC-TEN09-002-S08, TC-TEN09-002-S09, TC-TEN09-002-S10, TC-TEN09-002-S11, TC-TEN09-002-S12, TC-TEN09-002-S13, TC-TEN09-002-S14. Pack card: ST-TEN09-002-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN09-002-BE-21 |
| OWASP | A01 · AC-SEC-TEN-16-01 · proves the control built in ST-TEN09-001-BE-02: A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded; A01 · AC-SEC-TEN-16-02 · proves the control built in ST-TEN09-001-BE-02: A Viewer calling a write route directly is refused, nothing changes, the refusal is recorded; A01 · AC-SEC-TEN-16-03 · proves the control built in ST-TEN09-001-BE-02: Platform Super Admin and Platform Support are refused on every tenant user route; A01 · AC-SEC-TEN-16-04 · proves the control built in ST-TEN09-002-BE-03: Only Administrator or Viewer of the inviter's own tenant can be set as role; a platform role or other value is refused; A01 · AC-SEC-TEN-16-05 · proves the control built in ST-TEN09-002-BE-06: No one raises their own role or invites a role above their own; A07 · AC-SEC-TEN-16-08 · proves the control built in ST-TEN09-002-BE-08: The link is random and long, only its hash is stored, compared by hash, written to no log; A07 · AC-SEC-TEN-16-10 · proves the control built in ST-TEN09-002-BE-07: An e-mail with an account in another tenant gets the same reply as a new e-mail; A07 · AC-SEC-TEN-16-11 · proves the control built in ST-TEN09-002-BE-02: Repeated invitations, resends, resets and redeems are limited with the wait time; A03 · AC-SEC-TEN-16-12 · proves the control built in ST-TEN09-002-BE-03: E-mail checked for format, 254 characters, line breaks, markup and hostile text; role from the list; shown back as text; A04 · AC-SEC-TEN-16-13 · proves the control built in ST-TEN09-002-BE-07: Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing; A02 · AC-SEC-TEN-16-14 · proves the control built in ST-TEN09-001-BE-05: No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list; A09 · AC-SEC-TEN-16-15 · proves the control built in ST-TEN09-002-BE-10: Invite, resend, cancel, reset and each refusal are audited: who, what, which user, when, result; A10 · AC-SEC-TEN-16-16 · proves the control built in ST-TEN09-007-IN-02: The e-mail call times out, the Administrator is told it was not sent, no half invitation remains, no provider detail; A05 · AC-SEC-TEN-16-17 · proves the control built in ST-TEN09-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-002-J01, TC-TEN09-002-P01, TC-TEN09-002-J02, TC-TEN09-002-P02, TC-TEN09-002-J03, TC-TEN09-002-P03, TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S04, TC-TEN09-002-S05, TC-TEN09-002-S06, TC-TEN09-002-S07, TC-TEN09-002-S08, TC-TEN09-002-S09, TC-TEN09-002-S10, TC-TEN09-002-S11, TC-TEN09-002-S12, TC-TEN09-002-S13, TC-TEN09-002-S14, TC-TEN09-002-C02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-002-BE-01 | TEN09-002.1, TEN09-002.2, TEN09-002.3, TEN09-002.4, TEN09-002.5, TEN09-002.6, TEN09-002.14, TEN09-002.16, TEN09-002.17, C-TEN09-02 | TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S11, TC-TEN09-002-S13, TC-TEN09-002-S14, TC-TEN09-002-C02 | `backend/apps/admin_api/routers/accounts/users_router.py` | S2 (6.2) |
| ST-TEN09-002-BE-02 | TEN09-002.1, TEN09-002.3, TEN09-002.11 | TC-TEN09-002-J01, TC-TEN09-002-J03, TC-TEN09-002-S08 | `backend/apps/admin_api/dependencies/user_action_limit_dependency.py` | S2 (6.2) |
| ST-TEN09-002-BE-03 | TEN09-002.1, TEN09-002.3, TEN09-002.7, TEN09-002.12, C-TEN09-02 | TC-TEN09-002-J01, TC-TEN09-002-J03, TC-TEN09-002-S04, TC-TEN09-002-S09, TC-TEN09-002-C02 | `backend/apps/admin_api/schemas/accounts/invite_user_schema.py` | S2 (6.2) |
| ST-TEN09-002-BE-04 | TEN09-002.1, C-TEN09-02 | TC-TEN09-002-J01, TC-TEN09-002-C02 | `backend/apps/admin_api/schemas/accounts/invitation_reply_schema.py` | S2 (6.2) |
| ST-TEN09-002-BE-05 | TEN09-002.3 | TC-TEN09-002-J03 | `backend/libs/accounts/policies/email_address_policy.py` | S2 (6.2) |
| ST-TEN09-002-BE-06 | TEN09-002.3, TEN09-002.8 | TC-TEN09-002-J03, TC-TEN09-002-S05 | `backend/libs/accounts/policies/role_ceiling_policy.py` | S2 (6.2) |
| ST-TEN09-002-BE-07 | TEN09-002.1, TEN09-002.2, TEN09-002.3, TEN09-002.10, TEN09-002.13 | TC-TEN09-002-J01, TC-TEN09-002-P01, TC-TEN09-002-J02, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-S07, TC-TEN09-002-S10 | `backend/libs/accounts/services/user_invite_service.py` | S2 (6.2) |
| ST-TEN09-002-BE-08 | TEN09-002.1, TEN09-002.3, TEN09-002.9 | TC-TEN09-002-P01, TC-TEN09-002-P03, TC-TEN09-002-S06 | `backend/libs/accounts/services/invitation_service.py` | S2 (6.2) |
| ST-TEN09-002-BE-09 | TEN09-002.1, TEN09-002.2, TEN09-002.3 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | `backend/libs/accounts/policies/invitation_status_policy.py` | S2 (6.2) |
| ST-TEN09-002-BE-10 | TEN09-002.15 | TC-TEN09-002-S12 | `backend/libs/accounts/services/user_audit_service.py` | S2 (6.2) |
| ST-TEN09-002-BE-11 | - | - | `backend/libs/accounts/repositories/auth_link/contract.py` | S2 (6.2) |
| ST-TEN09-002-BE-12 | - | - | `backend/libs/accounts/repositories/auth_link/database.py` | S2 (6.2) |
| ST-TEN09-002-BE-13 | - | - | `backend/libs/accounts/models/auth_link_model.py` | S2 (6.2) |
| ST-TEN09-002-BE-14 | - | - | `backend/migrations/versions/0005_auth_links_and_reset_requests.py` | S2 (6.2) |
| ST-TEN09-002-BE-15 | - | - | `backend/libs/accounts/errors/duplicate_user_exception.py` | S2 (6.2) |
| ST-TEN09-002-BE-16 | - | - | `backend/libs/accounts/ports/accounts_fakes.py` | S2 (6.2) |
| ST-TEN09-002-BE-17 | TEN09-002.1, TEN09-002.2, TEN09-002.3 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | `backend/libs/accounts/services/test_user_invite_service.py` | S2 (6.2) |
| ST-TEN09-002-BE-18 | TEN09-002.1, TEN09-002.2, TEN09-002.3 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | `backend/libs/accounts/services/test_invitation_service.py` | S2 (6.2) |
| ST-TEN09-002-BE-19 | TEN09-002.1, TEN09-002.2, TEN09-002.3 | TC-TEN09-002-J01, TC-TEN09-002-J02, TC-TEN09-002-J03 | `backend/libs/accounts/policies/test_invitation_status_policy.py` | S2 (6.2) |
| ST-TEN09-002-BE-20 | TEN09-002.1, TEN09-002.2, TEN09-002.3, C-TEN09-02 | TC-TEN09-002-P01, TC-TEN09-002-P02, TC-TEN09-002-P03, TC-TEN09-002-C02 | `backend/tests/api/accounts/test_tenant_users_invite_api.py` | S2 (6.2) |
| ST-TEN09-002-BE-21 | TEN09-002.4, TEN09-002.5, TEN09-002.6, TEN09-002.7, TEN09-002.8, TEN09-002.9, TEN09-002.10, TEN09-002.11, TEN09-002.12, TEN09-002.13, TEN09-002.14, TEN09-002.15, TEN09-002.16, TEN09-002.17 | TC-TEN09-002-S01, TC-TEN09-002-S02, TC-TEN09-002-S03, TC-TEN09-002-S04, TC-TEN09-002-S05, TC-TEN09-002-S06, TC-TEN09-002-S07, TC-TEN09-002-S08, TC-TEN09-002-S09, TC-TEN09-002-S10, TC-TEN09-002-S11, TC-TEN09-002-S12, TC-TEN09-002-S13, TC-TEN09-002-S14 | `backend/tests/security/accounts/test_tenant_users_invite_security.py` | S2 (6.2) |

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
| 1 | Appendix B point 2: invitation rules and table not in Annex C/D | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. | Open |
| 2 | Appendix B point 5: e-mail as sign-in name and the cross-tenant e-mail rule | Point 5: The invited person is identified by the validated e-mail; the shown name is the e-mail until a name exists; the cross-tenant e-mail rule keeps the same reply. | Open |
| 3 | Appendix B point 7: on-premise mail relay | Point 7: Port `EmailSenderPort`; invitations cannot be sent in an on-premise install until ABC names the relay. | Open |
| 4 | D-5: Test fakes location (`libs/accounts/ports/accounts_fakes.py`) | {blue}Confirm with `check_structure.py`; move under `tests/` if needed.{/blue} | Open |
| 5 | ST-TEN09-002-BE-08: `auth_links` of EPIC-LGN-01 has the states OPEN, USED, CANCELLED, EXPIRED and no send count; the LLD uses pending, used, cancelled, replaced, expired and a send count. | Map replaced to CANCELLED (by replacement) and keep the send count in the audit entry, or ask EPIC-LGN-01 for a `send_count` column in 0005. | Open |
| 6 | Register DR-04 over the LLD: the register adds a rule to ST-TEN09-002-BE-08 | {blue}No second link store: create, replace and cancel call `CredentialLinkService` (`create_invitation`, `cancel_open_links`, `mark_used`) and `AuthLinkRepository` of EPIC-LGN-01. This class keeps only the 7-day rule and the status mapping.{/blue} | Decided by register DR-04 |
| 7 | Register DR-04 over the LLD: the register adds a rule to ST-TEN09-002-BE-09 | {blue}The statuses map onto `AuthLinkState` of EPIC-LGN-01; this policy stays here as the small table of allowed moves.{/blue} | Decided by register DR-04 |
| 8 | Register DR-04 over the LLD: ST-TEN09-002-BE-11: LLD says `backend/libs/accounts/repositories/invitation/contract.py`, the register gives `backend/libs/accounts/repositories/auth_link/contract.py` | {blue}The `invitations` table is dropped: an invitation is a row of `auth_links` with purpose invitation.{/blue} | Decided by register DR-04 |
| 9 | Register DR-04 over the LLD: ST-TEN09-002-BE-12: LLD says `backend/libs/accounts/repositories/invitation/database.py`, the register gives `backend/libs/accounts/repositories/auth_link/database.py` | {blue}Same reason as ST-TEN09-002-BE-11: one link table.{/blue} | Decided by register DR-04 |
| 10 | Register DR-04 over the LLD: ST-TEN09-002-BE-13: LLD says `backend/libs/accounts/models/invitation_model.py`, the register gives `backend/libs/accounts/models/auth_link_model.py` | {blue}No `InvitationModel`: the model of `auth_links` is used.{/blue} | Decided by register DR-04 |
| 11 | Register DR-04, DR-11, DR-12 over the LLD: ST-TEN09-002-BE-14: LLD says `backend/migrations/versions/0009_invitations.py`, the register gives `backend/migrations/versions/0005_auth_links_and_reset_requests.py` | {blue}There is no `0009_invitations`: number 0009 is `api_keys` (EPIC-TEN-05). This card only checks the columns and asks the owner for any that are missing.{/blue} | Decided by register DR-04, DR-11, DR-12 |
| 12 | Cross-tenant e-mail rule and one reply for every e-mail (AB-5) | {blue}Keep one reply; the rule is confirmed with the owner.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-002 (21 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
