# Sub-tasks US-TEN09-003 Send an invitation again

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-003. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-003 Send an invitation again (BE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S3 (6.3); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 5 cards (ST-TEN09-003-BE-01 to ST-TEN09-003-BE-05) |
| Contracts | C-TEN09-03; uses none |
| Test cases | 11 (8 security) |
| Test-pack card | ST-TEN09-003-BE-04 |
| Register overrides on cards | 1 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-003.1 | AC-TEN-16-05 | {blue}Given a pending invitation, when the Administrator presses Send again, then a new link is sent and the earlier link no longer works.{/blue} | TC-TEN09-003-J01, TC-TEN09-003-P01 | ST-TEN09-003-BE-02, ST-TEN09-003-BE-05, ST-TEN09-003-BE-01, ST-TEN09-003-BE-03 |
| TEN09-003.2 | AC-SEC-TEN-16-01 | Given a signed-in user of tenant A, when they call the resend with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-003-S01 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.3 | AC-SEC-TEN-16-02 | {blue}Given a Viewer, when they call the resend directly on the API (buttons hidden or not), then the server refuses it, nothing changes and the refusal is recorded.{/blue} | TC-TEN09-003-S02 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.4 | AC-SEC-TEN-16-03 | {blue}Given a Platform Super Admin or Platform Support user, when they call the resend, then the server refuses them; platform users are managed through the platform routes only.{/blue} | TC-TEN09-003-S03 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.5 | AC-SEC-TEN-16-07 | {blue}Given an invitation link, when it is used after a newer link was sent, then it is refused with one message that does not say which case applies; a valid link works once only.{/blue} | TC-TEN09-003-S04 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.6 | AC-SEC-TEN-16-11 | {blue}Given repeated resends above the stated rate, when they are sent, then they are limited with the standard error and the wait time.{/blue} | TC-TEN09-003-S05 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.7 | AC-SEC-TEN-16-13 | {blue}Given Send again pressed twice or replayed, when the second request arrives, then only one new link is valid and one e-mail is sent; a cancelled or used invitation cannot be made valid again. If any step fails the earlier link stays and nothing changes (rollback test).{/blue} | TC-TEN09-003-S06 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.8 | AC-SEC-TEN-16-14 | Given any reply or log of the resend, when it is read, then it holds no invitation link, no token and no hash. | TC-TEN09-003-S07 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |
| TEN09-003.9 | AC-SEC-TEN-16-15 | Given a resend or a refused access, when it happens, then an audit entry records who, what, which user, when and result. | TC-TEN09-003-S08 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-04 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-03 | TC-TEN09-003-C03 | ST-TEN09-003-BE-01, ST-TEN09-003-BE-03 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse IdempotencyService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-003-BE-05 | TC-TEN09-003-J01 | the test file `backend/libs/accounts/services/test_invitation_replace.py` itself (red) |
| 2 | ST-TEN09-003-BE-03 | TC-TEN09-003-P01, TC-TEN09-003-C03 | the test file `backend/tests/api/accounts/test_tenant_users_resend_api.py` itself (red) |
| 3 | ST-TEN09-003-BE-04 | TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08 | the test file `backend/tests/security/accounts/test_tenant_users_resend_security.py` itself (red) |
| 4 | ST-TEN09-003-BE-02 | TC-TEN09-003-J01, TC-TEN09-003-P01 | `backend/libs/accounts/services/invitation_service.py`: InvitationService.replace_invitation (same file as S2) |
| 5 | ST-TEN09-003-BE-01 | TC-TEN09-003-P01, TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08, TC-TEN09-003-C03 | `backend/apps/admin_api/routers/accounts/users_router.py`: users_router: resend_invitation (POST ... |

## 5. The sub-tasks

### ST-TEN09-003-BE-01 users_router: resend_invitation ; same file as S1

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/accounts/users_router.py` (New; Same file as S1) |
| Classes and methods | `users_router`: `resend_invitation` (POST `/admin/v1/users/{id}/invitation/resend`); same file as S1. Contract: C-TEN09-03 |
| What to do | 1. Add to `backend/apps/admin_api/routers/accounts/users_router.py` (the file is created by ST-TEN09-001-BE-01; if that card is not done yet, create the file with this part only).<br>2. Add the route function(s) `users_router`, `resend_invitation` to `backend/apps/admin_api/routers/accounts/users_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. LLD S3, users_router.resend_invitation, step 1: Guards and rate limit as S2; load the user and its invitation by id inside the tenant (another tenant's id answers like an unknown id).<br>4. LLD S3, users_router.resend_invitation, step 2: Refuse unless the invitation is pending.<br>5. LLD S3, users_router.resend_invitation, step 3: Claim the `Idempotency-Key`; one transaction: earlier link replaced, new random link, hash and end date stored, send count plus one, audit entry.<br>6. LLD S3, users_router.resend_invitation, step 4: Send the e-mail; on failure roll back so the earlier link still works.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-02 (`require_user_admin`); ST-TEN09-002-BE-02 (`limit_user_actions`); ST-TEN09-001-BE-08 (`AdminUserRepository.get_in_tenant`); ST-TEN09-002-BE-09 (`InvitationStatusPolicy.can_move`); Reuse IdempotencyService (EPIC-SEC-01); ST-TEN09-003-BE-02 (`InvitationService.replace_invitation`); ST-TEN09-002-BE-10 (`UserAuditService.record_event`); ST-TEN09-007-IN-02 (`InvitationMailService.send`); ST-TEN09-003-BE-04 (tests written first) |
| Test first | From the test pack ST-TEN09-003-BE-04: TC-TEN09-003-P01, TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08, TC-TEN09-003-C03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `users_router.resend_invitation` (C-TEN09-03)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: the `{id}` or `{panel}` value is checked by the shared identifier pipe (bad format answers 400 naming the field); the route is added to the hostile-input sweep and the company-scope manifest; tests TC-TEN09-003-S01. |

### ST-TEN09-003-BE-02 InvitationService.replace_invitation

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/invitation_service.py` (New; Same file as S2). **Register DR-04:** `replace_invitation` calls `CredentialLinkService.cancel_open_links` and then `create_invitation` of EPIC-LGN-01; no `invitations` table. |
| Classes and methods | `InvitationService.replace_invitation` (same file as S2). Contract: C-TEN09-03 |
| What to do | 1. Register DR-04: `replace_invitation` calls `CredentialLinkService.cancel_open_links` and then `create_invitation` of EPIC-LGN-01; no `invitations` table.<br>2. Add to `backend/libs/accounts/services/invitation_service.py` (the file is created by ST-TEN09-002-BE-08; if that card is not done yet, create the file with this part only).<br>3. Add the service `InvitationService.replace_invitation`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. LLD S3, users_router.resend_invitation, step 3: Claim the `Idempotency-Key`; one transaction: earlier link replaced, new random link, hash and end date stored, send count plus one, audit entry.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse IdempotencyService (EPIC-SEC-01); ST-TEN09-002-BE-08 (`InvitationService.replace_invitation`); ST-TEN09-002-BE-10 (`UserAuditService.record_event`); ST-TEN09-003-BE-04 (tests written first) |
| Test first | From the test pack ST-TEN09-003-BE-04: TC-TEN09-003-J01, TC-TEN09-003-P01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `users_router.resend_invitation` (C-TEN09-03)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S06. |

### ST-TEN09-003-BE-03 test_tenant_users_resend_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/accounts/test_tenant_users_resend_api.py` (New) |
| Classes and methods | `TestTenantUsersResendApi` (P: new link, earlier link refused). Contract: C-TEN09-03 |
| What to do | 1. Create `backend/tests/api/accounts/test_tenant_users_resend_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: new link, earlier link refused.<br>3. Name each case with its id: TC-TEN09-003-P01, TC-TEN09-003-C03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-003-P01, TC-TEN09-003-C03. Pack card: ST-TEN09-003-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN09-003-BE-03 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-003-BE-04 test_tenant_users_resend_security.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/accounts/test_tenant_users_resend_security.py` (New) |
| Classes and methods | `TestTenantUsersResendSecurity` (S: tenant swap, Viewer, platform user, old link, rate, repeat, audit, no link in reply). Contract: C-TEN09-03 |
| What to do | 1. Create `backend/tests/security/accounts/test_tenant_users_resend_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: tenant swap, Viewer, platform user, old link, rate, repeat, audit, no link in reply.<br>3. Name each case with its id: TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08. Pack card: ST-TEN09-003-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN09-003-BE-04 |
| OWASP | A01 · AC-SEC-TEN-16-01 · proves the control built in ST-TEN09-001-BE-02: A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded; A01 · AC-SEC-TEN-16-02 · proves the control built in ST-TEN09-001-BE-02: A Viewer calling a write route directly is refused, nothing changes, the refusal is recorded; A01 · AC-SEC-TEN-16-03 · proves the control built in ST-TEN09-001-BE-02: Platform Super Admin and Platform Support are refused on every tenant user route; A07 · AC-SEC-TEN-16-07 · proves the control built in ST-TEN09-006-BE-04: An invitation link is used once; refused after use, after 7 days, after cancel or after a newer link, with one message; A07 · AC-SEC-TEN-16-11 · proves the control built in ST-TEN09-002-BE-02: Repeated invitations, resends, resets and redeems are limited with the wait time; A04 · AC-SEC-TEN-16-13 · proves the control built in ST-TEN09-002-BE-07: Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing; A02 · AC-SEC-TEN-16-14 · proves the control built in ST-TEN09-001-BE-05: No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list; A09 · AC-SEC-TEN-16-15 · proves the control built in ST-TEN09-002-BE-10: Invite, resend, cancel, reset and each refusal are audited: who, what, which user, when, result |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-003-J01, TC-TEN09-003-P01, TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08, TC-TEN09-003-C03); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-003-BE-05 test_invitation_replace.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_invitation_replace.py` (New) |
| Classes and methods | `TestInvitationReplace` (J: send count, replaced status, final status cannot return). Contract: C-TEN09-03 |
| What to do | 1. Create `backend/libs/accounts/services/test_invitation_replace.py` (New) before any code card is started.<br>2. Write these cases, red first: J: send count, replaced status, final status cannot return.<br>3. Name each case with its id: TC-TEN09-003-J01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-003-J01. Pack card: ST-TEN09-003-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN09-003-BE-05 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-003-BE-01 | TEN09-003.1, TEN09-003.2, TEN09-003.3, TEN09-003.4, TEN09-003.5, TEN09-003.6, TEN09-003.7, TEN09-003.8, TEN09-003.9, C-TEN09-03 | TC-TEN09-003-P01, TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08, TC-TEN09-003-C03 | `backend/apps/admin_api/routers/accounts/users_router.py` | S3 (6.3) |
| ST-TEN09-003-BE-02 | TEN09-003.1 | TC-TEN09-003-J01, TC-TEN09-003-P01 | `backend/libs/accounts/services/invitation_service.py` | S3 (6.3) |
| ST-TEN09-003-BE-03 | TEN09-003.1, C-TEN09-03 | TC-TEN09-003-P01, TC-TEN09-003-C03 | `backend/tests/api/accounts/test_tenant_users_resend_api.py` | S3 (6.3) |
| ST-TEN09-003-BE-04 | TEN09-003.2, TEN09-003.3, TEN09-003.4, TEN09-003.5, TEN09-003.6, TEN09-003.7, TEN09-003.8, TEN09-003.9 | TC-TEN09-003-S01, TC-TEN09-003-S02, TC-TEN09-003-S03, TC-TEN09-003-S04, TC-TEN09-003-S05, TC-TEN09-003-S06, TC-TEN09-003-S07, TC-TEN09-003-S08 | `backend/tests/security/accounts/test_tenant_users_resend_security.py` | S3 (6.3) |
| ST-TEN09-003-BE-05 | TEN09-003.1 | TC-TEN09-003-J01 | `backend/libs/accounts/services/test_invitation_replace.py` | S3 (6.3) |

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
| 1 | Appendix B point 2: resend call not in Annex D.4 (path suggested) | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. | Open |
| 2 | Register DR-04 over the LLD: the register adds a rule to ST-TEN09-003-BE-02 | {blue}`replace_invitation` calls `CredentialLinkService.cancel_open_links` and then `create_invitation` of EPIC-LGN-01; no `invitations` table.{/blue} | Decided by register DR-04 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-003 (5 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
