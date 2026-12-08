# Sub-tasks US-TEN09-005 Approve a second-factor re-registration

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-005. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-005 Approve a second-factor re-registration (BE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S5 (6.5); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 6 cards (ST-TEN09-005-BE-01 to ST-TEN09-005-BE-06) |
| Contracts | C-TEN09-05; uses none |
| Test cases | 10 (7 security) |
| Test-pack card | ST-TEN09-005-BE-06 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-005.1 | AC-TEN-16-10 | {blue}Given a named user of the tenant, when an Administrator of the same tenant calls the reset, then the user's current authenticator stops working at once and the user sets up the authenticator again at the next sign-in (the reset itself is FR-006.4 of EPIC-LGN-01).{/blue} | TC-TEN09-005-J01, TC-TEN09-005-P01 | ST-TEN09-005-BE-02, ST-TEN09-005-BE-03, ST-TEN09-005-BE-04, ST-TEN09-005-BE-01, ST-TEN09-005-BE-05 |
| TEN09-005.2 | AC-SEC-TEN-16-01 | Given a signed-in user of tenant A, when they call the reset with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. | TC-TEN09-005-S01 | ST-TEN09-005-BE-01, ST-TEN09-005-BE-06 |
| TEN09-005.3 | AC-SEC-TEN-16-06 | Given a re-registration of a second factor, when it is requested by a Viewer, by a user of another tenant or by a platform user, then it is refused; only an Administrator of the same tenant can approve it. | TC-TEN09-005-S02 | ST-TEN09-005-BE-02, ST-TEN09-005-BE-06 |
| TEN09-005.4 | AC-SEC-TEN-16-09 | {blue}Given an approved reset, when the user then signs in with the old authenticator code or an old session, then the old second factor is refused at once and the user must register again. If any step fails the old factor stays and nothing changes (rollback test).{/blue} | TC-TEN09-005-S03 | ST-TEN09-005-BE-02, ST-TEN09-005-BE-06 |
| TEN09-005.5 | AC-SEC-TEN-16-11 | {blue}Given repeated resets above the stated rate, when they are sent, then they are limited with the standard error and the wait time.{/blue} | TC-TEN09-005-S04 | ST-TEN09-005-BE-01, ST-TEN09-005-BE-06 |
| TEN09-005.6 | AC-SEC-TEN-16-14 | Given any reply or log of the reset, when it is read, then it holds no second-factor secret, no hash and no token. | TC-TEN09-005-S05 | ST-TEN09-005-BE-01, ST-TEN09-005-BE-06 |
| TEN09-005.7 | AC-SEC-TEN-16-15 | Given an approved reset or a refused access, when it happens, then an audit entry records who, what, which user, when and result. | TC-TEN09-005-S06 | ST-TEN09-005-BE-01, ST-TEN09-005-BE-06 |
| TEN09-005.8 | AC-SEC-TEN-16-17 | Given any failure of the reset route, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN09-005-S07 | ST-TEN09-005-BE-01, ST-TEN09-005-BE-06 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-05 | TC-TEN09-005-C05 | ST-TEN09-005-BE-01, ST-TEN09-005-BE-05 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse RolePermissionPolicy (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse UnitOfWork (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse ResetApprovalService (EPIC-LGN-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse SessionAuthenticationService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port `ResetApprovalService.approve_direct` (door of `libs.accounts`) (`reset_factor(user_id)`) | EPIC-LGN-01 (FR-006.4) | `FakeMfaService` (trigger: LGN-01 reset story built) |
| Port Session revoke (`revoke_user_sessions(user_id)`) | EPIC-SEC-01 / EPIC-LGN-01 | `FakeSessionRevoker` (trigger: Platform session class built) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-005-BE-04 | TC-TEN09-005-J01 | the test file `backend/libs/accounts/services/test_user_reset_service.py` itself (red) |
| 2 | ST-TEN09-005-BE-05 | TC-TEN09-005-P01, TC-TEN09-005-C05 | the test file `backend/tests/api/accounts/test_tenant_users_reset_api.py` itself (red) |
| 3 | ST-TEN09-005-BE-06 | TC-TEN09-005-S01, TC-TEN09-005-S02, TC-TEN09-005-S03, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07 | the test file `backend/tests/security/accounts/test_tenant_users_reset_security.py` itself (red) |
| 4 | ST-TEN09-005-BE-02 | TC-TEN09-005-J01, TC-TEN09-005-P01, TC-TEN09-005-S02, TC-TEN09-005-S03 | `backend/libs/accounts/services/user_reset_service.py`: UserResetService: reset_second_factor |
| 5 | ST-TEN09-005-BE-03 | TC-TEN09-005-J01, TC-TEN09-005-P01 | `backend/libs/accounts/services/reset_approval_service.py`: ResetApprovalService: approve_direct (EPIC-LGN-01; reused, not built ... |
| 6 | ST-TEN09-005-BE-01 | TC-TEN09-005-P01, TC-TEN09-005-S01, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07, TC-TEN09-005-C05 | `backend/apps/admin_api/routers/accounts/users_router.py`: users_router: reset_mfa (POST /admin/v1/users/{id}/reset-mfa); same ... |

## 5. The sub-tasks

### ST-TEN09-005-BE-01 users_router: reset_mfa ; same file as S1

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/accounts/users_router.py` (New; Same file as S1) |
| Classes and methods | `users_router`: `reset_mfa` (POST `/admin/v1/users/{id}/reset-mfa`); same file as S1. Contract: C-TEN09-05 |
| What to do | 1. Add to `backend/apps/admin_api/routers/accounts/users_router.py` (the file is created by ST-TEN09-001-BE-01; if that card is not done yet, create the file with this part only).<br>2. Add the route function(s) `users_router`, `reset_mfa` to `backend/apps/admin_api/routers/accounts/users_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. The LLD gives no separate steps for this file: build what the file row says (`users_router`: `reset_mfa` (POST `/admin/v1/users/{id}/reset-mfa`); same file as S1).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-005-BE-06 (tests written first) |
| Test first | From the test pack ST-TEN09-005-BE-06: TC-TEN09-005-P01, TC-TEN09-005-S01, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07, TC-TEN09-005-C05. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN09-005-BE-01 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: the `{id}` or `{panel}` value is checked by the shared identifier pipe (bad format answers 400 naming the field); the route is added to the hostile-input sweep and the company-scope manifest; tests TC-TEN09-005-S01, TC-TEN09-005-S02. |

### ST-TEN09-005-BE-02 UserResetService: reset_second_factor

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/accounts/services/user_reset_service.py` (New). **Register DR-07:** Call `ResetApprovalService.approve_direct` of EPIC-LGN-01 for a tenant administrator re-registering a user; self-approval is refused by the server. |
| Classes and methods | `UserResetService`: `reset_second_factor` [security]. Contract: C-TEN09-05 |
| What to do | 1. Register DR-07: Call `ResetApprovalService.approve_direct` of EPIC-LGN-01 for a tenant administrator re-registering a user; self-approval is refused by the server.<br>2. Create `backend/libs/accounts/services/user_reset_service.py`.<br>3. Add the service `UserResetService`, `reset_second_factor`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. LLD S5, UserResetService.reset_second_factor, step 1: Guards: role Administrator, tenant of the caller equals the tenant of the user; Viewer, other tenant and platform users refused. {blue}Own account: refused unless ABC decides otherwise (Appendix B point 4).{/blue}<br>5. LLD S5, UserResetService.reset_second_factor, step 2: Open one transaction.<br>6. LLD S5, UserResetService.reset_second_factor, step 3: Invalidate the current factor (the user sets it up again at the next sign-in).<br>7. LLD S5, UserResetService.reset_second_factor, step 4: End every session of the user.<br>8. LLD S5, UserResetService.reset_second_factor, step 5: Write the audit entry; commit. On any failure the old factor stays and nothing changes.<br>9. LLD S5, UserResetService.reset_second_factor, step 6: Return the user with `second_factor` = `not_registered_yet`; no secret, hash or token in the reply or log.<br>10. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>11. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-001-BE-02 (`require_user_admin`); ST-TEN09-001-BE-08 (`AdminUserRepository.get_in_tenant`); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse ResetApprovalService (EPIC-LGN-01); Reuse SessionAuthenticationService (EPIC-SEC-01); ST-TEN09-002-BE-10 (`UserAuditService.record_event`); ST-TEN09-001-BE-05 (`UserPresenter.present_list`); ST-TEN09-005-BE-06 (tests written first) |
| Test first | From the test pack ST-TEN09-005-BE-06: TC-TEN09-005-J01, TC-TEN09-005-P01, TC-TEN09-005-S02, TC-TEN09-005-S03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), table `Steps: `UserResetService.reset_second_factor` (C-TEN09-05)` |
| OWASP | A01 · AC-SEC-TEN-16-06 · Only an Administrator of the same tenant can approve a second-factor reset; A07 · AC-SEC-TEN-16-09 · After a reset the old authenticator code and old sessions are refused at once |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-005-S02` of AC-SEC-TEN-16-06, `TC-TEN09-005-S03` of AC-SEC-TEN-16-09 pass, and `@owasp A01, A07 AC-SEC-TEN-16-06, AC-SEC-TEN-16-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN09-005-S01, TC-TEN09-005-S03. |

### ST-TEN09-005-BE-03 ResetApprovalService: approve_direct

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/reset_approval_service.py` (Reuse (EPIC-LGN-01, ST-LGN01-011-BE-03)). **Register DR-07:** The reset logic is `ResetApprovalService.approve_direct` (not `MfaService.reset_factor`); the Re-register action carries the request id. |
| Classes and methods | `ResetApprovalService`: `approve_direct` (EPIC-LGN-01; reused, not built here). Contract: C-TEN09-05 (LLD says: `MfaService`: `reset_factor(user_id)` (EPIC-LGN-01; reused, not built here)) |
| What to do | 1. Register DR-07: The reset logic is `ResetApprovalService.approve_direct` (not `MfaService.reset_factor`); the Re-register action carries the request id.<br>2. Do not rebuild `backend/libs/accounts/services/reset_approval_service.py`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `ResetApprovalService`: `approve_direct` (EPIC-LGN-01; reused, not built here).<br>4. LLD S5, UserResetService.reset_second_factor, step 3: Invalidate the current factor (the user sets it up again at the next sign-in).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse ResetApprovalService (EPIC-LGN-01); ST-TEN09-005-BE-06 (tests written first) |
| Test first | From the test pack ST-TEN09-005-BE-06: TC-TEN09-005-J01, TC-TEN09-005-P01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), table `Steps: `UserResetService.reset_second_factor` (C-TEN09-05)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-005-BE-04 test_user_reset_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_user_reset_service.py` (New) |
| Classes and methods | `TestUserResetService` (J: same tenant only, rollback keeps the old factor). Contract: C-TEN09-05 |
| What to do | 1. Create `backend/libs/accounts/services/test_user_reset_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: same tenant only, rollback keeps the old factor.<br>3. Name each case with its id: TC-TEN09-005-J01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-005-J01. Pack card: ST-TEN09-005-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN09-005-BE-04 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-005-BE-05 test_tenant_users_reset_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/accounts/test_tenant_users_reset_api.py` (New) |
| Classes and methods | `TestTenantUsersResetApi` (P: old factor stops, state not registered yet). Contract: C-TEN09-05 |
| What to do | 1. Create `backend/tests/api/accounts/test_tenant_users_reset_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: old factor stops, state not registered yet.<br>3. Name each case with its id: TC-TEN09-005-P01, TC-TEN09-005-C05.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-005-P01, TC-TEN09-005-C05. Pack card: ST-TEN09-005-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN09-005-BE-05 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-005-BE-06 test_tenant_users_reset_security.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/accounts/test_tenant_users_reset_security.py` (New) |
| Classes and methods | `TestTenantUsersResetSecurity` (S: Viewer, other tenant, platform user, old code and old session refused, rate, no secret, audit, failure body). Contract: C-TEN09-05 |
| What to do | 1. Create `backend/tests/security/accounts/test_tenant_users_reset_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: Viewer, other tenant, platform user, old code and old session refused, rate, no secret, audit, failure body.<br>3. Name each case with its id: TC-TEN09-005-S01, TC-TEN09-005-S02, TC-TEN09-005-S03, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-005-S01, TC-TEN09-005-S02, TC-TEN09-005-S03, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07. Pack card: ST-TEN09-005-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN09-005-BE-06 |
| OWASP | A01 · AC-SEC-TEN-16-01 · proves the control built in ST-TEN09-001-BE-02: A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded; A01 · AC-SEC-TEN-16-06 · proves the control built in ST-TEN09-005-BE-02: Only an Administrator of the same tenant can approve a second-factor reset; A07 · AC-SEC-TEN-16-09 · proves the control built in ST-TEN09-005-BE-02: After a reset the old authenticator code and old sessions are refused at once; A07 · AC-SEC-TEN-16-11 · proves the control built in ST-TEN09-002-BE-02: Repeated invitations, resends, resets and redeems are limited with the wait time; A02 · AC-SEC-TEN-16-14 · proves the control built in ST-TEN09-001-BE-05: No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list; A09 · AC-SEC-TEN-16-15 · proves the control built in ST-TEN09-002-BE-10: Invite, resend, cancel, reset and each refusal are audited: who, what, which user, when, result; A05 · AC-SEC-TEN-16-17 · proves the control built in ST-TEN09-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-005-J01, TC-TEN09-005-P01, TC-TEN09-005-S01, TC-TEN09-005-S02, TC-TEN09-005-S03, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07, TC-TEN09-005-C05); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-005-BE-01 | TEN09-005.1, TEN09-005.2, TEN09-005.5, TEN09-005.6, TEN09-005.7, TEN09-005.8, C-TEN09-05 | TC-TEN09-005-P01, TC-TEN09-005-S01, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07, TC-TEN09-005-C05 | `backend/apps/admin_api/routers/accounts/users_router.py` | S5 (6.5) |
| ST-TEN09-005-BE-02 | TEN09-005.1, TEN09-005.3, TEN09-005.4 | TC-TEN09-005-J01, TC-TEN09-005-P01, TC-TEN09-005-S02, TC-TEN09-005-S03 | `backend/libs/accounts/services/user_reset_service.py` | S5 (6.5) |
| ST-TEN09-005-BE-03 | TEN09-005.1 | TC-TEN09-005-J01, TC-TEN09-005-P01 | `backend/libs/accounts/services/reset_approval_service.py` | S5 (6.5) |
| ST-TEN09-005-BE-04 | TEN09-005.1 | TC-TEN09-005-J01 | `backend/libs/accounts/services/test_user_reset_service.py` | S5 (6.5) |
| ST-TEN09-005-BE-05 | TEN09-005.1, C-TEN09-05 | TC-TEN09-005-P01, TC-TEN09-005-C05 | `backend/tests/api/accounts/test_tenant_users_reset_api.py` | S5 (6.5) |
| ST-TEN09-005-BE-06 | TEN09-005.2, TEN09-005.3, TEN09-005.4, TEN09-005.5, TEN09-005.6, TEN09-005.7, TEN09-005.8 | TC-TEN09-005-S01, TC-TEN09-005-S02, TC-TEN09-005-S03, TC-TEN09-005-S04, TC-TEN09-005-S05, TC-TEN09-005-S06, TC-TEN09-005-S07 | `backend/tests/security/accounts/test_tenant_users_reset_security.py` | S5 (6.5) |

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
| 1 | Appendix B point 4: self-approval and a tenant with one administrator | Point 4: Self-approval refused by default and a tenant with one administrator needs a platform path (Suggested); an Open point, not a blocker. | Open |
| 2 | Appendix B point 6: Re-register for a user who has not registered yet | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. | Open |
| 3 | TBD-Future EPIC-LGN-01: story of the reset itself (FR-006.4) | Journey tests (S8) use the LGN-01 screens by their route; story ids filled in when the LGN-01 story set is final. | Open |
| 4 | ST-TEN09-005-BE-03: `approve_direct` is not built yet and its signature is open (point D5 of the LGN-01 LLD). | Confirm the signature and the request id in the LGN-01 LLD v0.2; until then `FakeMfaService` stands in. | Open |
| 5 | Register DR-07 over the LLD: the register adds a rule to ST-TEN09-005-BE-02 | {blue}Call `ResetApprovalService.approve_direct` of EPIC-LGN-01 for a tenant administrator re-registering a user; self-approval is refused by the server.{/blue} | Decided by register DR-07 |
| 6 | Register DR-07 over the LLD: ST-TEN09-005-BE-03: LLD says `backend/libs/accounts/services/mfa_service.py`, the register gives `backend/libs/accounts/services/reset_approval_service.py` | {blue}The reset logic is `ResetApprovalService.approve_direct` (not `MfaService.reset_factor`); the Re-register action carries the request id.{/blue} | Decided by register DR-07 |
| 7 | Self-approval and a tenant with one administrator (Appendix B point 4) | {blue}Self-approval is refused by the server (DR-07); a platform path covers the single-administrator tenant.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-005 (6 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
