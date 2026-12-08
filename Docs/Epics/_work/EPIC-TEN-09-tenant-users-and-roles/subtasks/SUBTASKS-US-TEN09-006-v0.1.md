# Sub-tasks US-TEN09-006 Use an invitation link once

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-006. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-006 Use an invitation link once (BE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S6 (6.6); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 10 cards (ST-TEN09-006-BE-01 to ST-TEN09-006-BE-10) |
| Contracts | C-TEN09-06; uses none |
| Test cases | 5 (2 security) |
| Test-pack card | ST-TEN09-006-BE-10 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-006.1 | AC-TEN-16-07 | {blue}Given an invited person who opens the link in time, when they redeem it and then set a password and register the second factor, then their row shows Registered and they have the role the Administrator chose.{/blue} | TC-TEN09-006-J01, TC-TEN09-006-P01 | ST-TEN09-006-BE-03, ST-TEN09-006-BE-04, ST-TEN09-006-BE-08, ST-TEN09-006-BE-01, ST-TEN09-006-BE-09 |
| TEN09-006.2 | AC-SEC-TEN-16-07 | {blue}Given an invitation link, when it is used a second time, after 7 days (clock test), after being cancelled or after a newer link was sent, then it is refused with one message that does not say which case applies; a valid link works once only.{/blue} | TC-TEN09-006-S01 | ST-TEN09-006-BE-04, ST-TEN09-006-BE-10 |
| TEN09-006.3 | AC-SEC-TEN-16-08 | {blue}Given an invitation link is checked, when the token arrives, then it is compared by its hash, it is never written to a log or a reply, and a guessed token is refused with the same one message.{/blue} | TC-TEN09-006-S02 | ST-TEN09-006-BE-01, ST-TEN09-006-BE-10 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-06 | TC-TEN09-006-C06 | ST-TEN09-006-BE-01, ST-TEN09-006-BE-02, ST-TEN09-006-BE-09 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse SecureTokenService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse AuthLinkRepository (EPIC-LGN-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port `StepTicketPort` (`issue(user_id, purpose) -> ticket`) | EPIC-LGN-01 (sign-in screen) | `SignedStepTicketService` (trigger: The LGN-01 story set fixes the ticket) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-006-BE-08 | TC-TEN09-006-J01 | the test file `backend/libs/accounts/services/test_invitation_redeem_service.py` itself (red) |
| 2 | ST-TEN09-006-BE-09 | TC-TEN09-006-P01, TC-TEN09-006-C06 | the test file `backend/tests/api/accounts/test_invitation_redeem_api.py` itself (red) |
| 3 | ST-TEN09-006-BE-10 | TC-TEN09-006-S01, TC-TEN09-006-S02 | the test file `backend/tests/security/accounts/test_invitation_redeem_security.py` itself (red) |
| 4 | ST-TEN09-006-BE-07 | smoke case | `backend/libs/accounts/errors/invalid_link_exception.py`: InvalidLinkException (code INVALID_LINK, one message) |
| 5 | ST-TEN09-006-BE-05 | smoke case | `backend/libs/accounts/ports/step_ticket_port.py`: StepTicketPort: issue(user_id, purpose) (TBD-Future EPIC-LGN-01) |
| 6 | ST-TEN09-006-BE-02 | TC-TEN09-006-C06 | `backend/apps/admin_api/schemas/accounts/redeem_invitation_schema.py`: RedeemInvitationSchema: check_token (length, characters) |
| 7 | ST-TEN09-006-BE-03 | TC-TEN09-006-J01 | `backend/apps/admin_api/dependencies/redeem_limit_dependency.py`: redeem_limit_dependency: limit_redeem_by_address |
| 8 | ST-TEN09-006-BE-04 | TC-TEN09-006-J01, TC-TEN09-006-P01, TC-TEN09-006-S01 | `backend/libs/accounts/services/invitation_redeem_service.py`: InvitationRedeemService: redeem, _refuse_one_message |
| 9 | ST-TEN09-006-BE-06 | smoke case | `backend/libs/accounts/services/signed_step_ticket_service.py`: SignedStepTicketService: issue (single-use signed ticket in Redis; ... |
| 10 | ST-TEN09-006-BE-01 | TC-TEN09-006-P01, TC-TEN09-006-S02, TC-TEN09-006-C06 | `backend/apps/admin_api/routers/auth/invitation_router.py`: invitation_router: redeem_invitation (POST ... |

## 5. The sub-tasks

### ST-TEN09-006-BE-01 invitation_router: redeem_invitation

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/auth/invitation_router.py` (New; Folder `routers/auth/` not in the repo (EPIC-LGN-01 creates `auth_router.py` there)). **Register DR-04:** The public redeem route is added to the public route list of EPIC-SEC-01 (six routes now). |
| Classes and methods | `invitation_router`: `redeem_invitation` (POST `/admin/v1/auth/invitation/redeem`) [security]. Contract: C-TEN09-06 |
| What to do | 1. Register DR-04: The public redeem route is added to the public route list of EPIC-SEC-01 (six routes now).<br>2. Create `backend/apps/admin_api/routers/auth/invitation_router.py`.<br>3. Add the route function(s) `invitation_router`, `redeem_invitation` to `backend/apps/admin_api/routers/auth/invitation_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>4. The LLD gives no separate steps for this file: build what the file row says (`invitation_router`: `redeem_invitation` (POST `/admin/v1/auth/invitation/redeem`) [security]).<br>5. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-006-BE-10 (tests written first) |
| Test first | From the test pack ST-TEN09-006-BE-10: TC-TEN09-006-P01, TC-TEN09-006-S02, TC-TEN09-006-C06. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN09-006-BE-01 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-006-BE-02 RedeemInvitationSchema: check_token

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/accounts/redeem_invitation_schema.py` (New) |
| Classes and methods | `RedeemInvitationSchema`: `check_token` (length, characters) [security]. Contract: C-TEN09-06 |
| What to do | 1. Create `backend/apps/admin_api/schemas/accounts/redeem_invitation_schema.py`.<br>2. Add the schema `RedeemInvitationSchema`, `check_token`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. LLD S6, InvitationRedeemService.redeem, step 1: Rate limit by caller address; check the token shape.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-006-BE-10 (tests written first) |
| Test first | From the test pack ST-TEN09-006-BE-10: TC-TEN09-006-C06. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `InvitationRedeemService.redeem` (C-TEN09-06)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-006-BE-03 redeem_limit_dependency: limit_redeem_by_address

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/redeem_limit_dependency.py` (New) |
| Classes and methods | `redeem_limit_dependency`: `limit_redeem_by_address` [security]. Contract: C-TEN09-06 |
| What to do | 1. Create `backend/apps/admin_api/dependencies/redeem_limit_dependency.py`.<br>2. Add the guard function(s) `redeem_limit_dependency`, `limit_redeem_by_address`. Read the principal from the session through the platform classes (never from the request), refuse the wrong role or tenant with the standard error, and record the refusal.<br>3. LLD S6, InvitationRedeemService.redeem, step 1: Rate limit by caller address; check the token shape.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-006-BE-02 (`RedeemInvitationSchema.check_token`); ST-TEN09-006-BE-10 (tests written first) |
| Test first | From the test pack ST-TEN09-006-BE-10: TC-TEN09-006-J01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `InvitationRedeemService.redeem` (C-TEN09-06)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 no session, 403 wrong role or platform user or other tenant, 429 limit, 5xx standard body; one test per branch, ids TC-TEN09-006-S01, TC-TEN09-006-S02. |

### ST-TEN09-006-BE-04 InvitationRedeemService: redeem, _refuse_one_message

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/invitation_redeem_service.py` (New). **Register DR-04:** Lookup by hash and mark-used go through `AuthLinkRepository.find_by_hash` and `CredentialLinkService.mark_used` of EPIC-LGN-01. |
| Classes and methods | `InvitationRedeemService`: `redeem`, `_refuse_one_message` [security]. Contract: C-TEN09-06 |
| What to do | 1. Register DR-04: Lookup by hash and mark-used go through `AuthLinkRepository.find_by_hash` and `CredentialLinkService.mark_used` of EPIC-LGN-01.<br>2. Create `backend/libs/accounts/services/invitation_redeem_service.py`.<br>3. Add the service `InvitationRedeemService`, `redeem`, `_refuse_one_message`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. LLD S6, InvitationRedeemService.redeem, step 1: Rate limit by caller address; check the token shape.<br>5. LLD S6, InvitationRedeemService.redeem, step 2: Hash the token and find the invitation by hash. {blue}The lookup has no tenant yet: it uses one narrow database function that returns only the invitation row for a given hash (Open point D-3).{/blue}<br>6. LLD S6, InvitationRedeemService.redeem, step 3: Refuse with the one message unless the invitation is pending, within 7 days, not replaced and not cancelled; the message never says which case applies.<br>7. LLD S6, InvitationRedeemService.redeem, step 4: One transaction: mark used, issue the single-use step ticket, write the audit entry.<br>8. LLD S6, InvitationRedeemService.redeem, step 5: Return the role and the ticket; the token is in no log and no reply.<br>9. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>10. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-006-BE-03 (`limit_redeem_by_address`); ST-TEN09-006-BE-02 (`RedeemInvitationSchema.check_token`); Reuse SecureTokenService (EPIC-SEC-01); Reuse AuthLinkRepository (EPIC-LGN-01); ST-TEN09-002-BE-09 (`InvitationStatusPolicy.can_move`); ST-TEN09-006-BE-07 (`InvalidLinkException`); ST-TEN09-006-BE-05 (`StepTicketPort.issue`); ST-TEN09-002-BE-10 (`UserAuditService.record_event`); ST-TEN09-006-BE-10 (tests written first) |
| Test first | From the test pack ST-TEN09-006-BE-10: TC-TEN09-006-J01, TC-TEN09-006-P01, TC-TEN09-006-S01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `InvitationRedeemService.redeem` (C-TEN09-06)` |
| OWASP | A07 · AC-SEC-TEN-16-07 · An invitation link is used once; refused after use, after 7 days, after cancel or after a newer link, with one message |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-006-S01` of AC-SEC-TEN-16-07 pass, and `@owasp A07 AC-SEC-TEN-16-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests ST-TEN09-006-BE-10; Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN09-006-S01. |

### ST-TEN09-006-BE-05 StepTicketPort: issue

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/ports/step_ticket_port.py` (New) |
| Classes and methods | `StepTicketPort`: `issue(user_id, purpose)` (TBD-Future EPIC-LGN-01). Contract: C-TEN09-06 |
| What to do | 1. Create `backend/libs/accounts/ports/step_ticket_port.py`.<br>2. Add the port `StepTicketPort`, `issue` (Protocol) so the real service can be swapped in later without touching the callers.<br>3. LLD S6, InvitationRedeemService.redeem, step 4: One transaction: mark used, issue the single-use step ticket, write the audit entry.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | port `StepTicketPort` (stand-in in LLD 8.2); ST-TEN09-006-BE-10 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-006-BE-10; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `InvitationRedeemService.redeem` (C-TEN09-06)` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-006-BE-06 SignedStepTicketService: issue

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/signed_step_ticket_service.py` (New) |
| Classes and methods | `SignedStepTicketService`: `issue` (single-use signed ticket in Redis; stand-in until LGN-01 fixes the ticket). Contract: C-TEN09-06 |
| What to do | 1. Create `backend/libs/accounts/services/signed_step_ticket_service.py`.<br>2. Add the service `SignedStepTicketService`, `issue`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S6, InvitationRedeemService.redeem, step 4: One transaction: mark used, issue the single-use step ticket, write the audit entry.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-006-BE-05 (`StepTicketPort.issue`); ST-TEN09-002-BE-10 (`UserAuditService.record_event`); ST-TEN09-006-BE-10 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-006-BE-10; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `InvitationRedeemService.redeem` (C-TEN09-06)` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-006-BE-07 InvalidLinkException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/invalid_link_exception.py` (New) |
| Classes and methods | `InvalidLinkException` (code INVALID_LINK, one message). Contract: C-TEN09-06 |
| What to do | 1. Create `backend/libs/accounts/errors/invalid_link_exception.py`.<br>2. Add the exception `InvalidLinkException`: a fixed code and a plain message, no internal or provider detail.<br>3. LLD S6, InvitationRedeemService.redeem, step 3: Refuse with the one message unless the invitation is pending, within 7 days, not replaced and not cancelled; the message never says which case applies.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-006-BE-10 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-006-BE-10; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `InvitationRedeemService.redeem` (C-TEN09-06)` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN09-006-S01. |

### ST-TEN09-006-BE-08 test_invitation_redeem_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_invitation_redeem_service.py` (New) |
| Classes and methods | `TestInvitationRedeemService` (J: second use, day 7 clock test, cancelled, replaced, guessed token). Contract: C-TEN09-06 |
| What to do | 1. Create `backend/libs/accounts/services/test_invitation_redeem_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: second use, day 7 clock test, cancelled, replaced, guessed token.<br>3. Name each case with its id: TC-TEN09-006-J01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-006-J01. Pack card: ST-TEN09-006-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN09-006-BE-08 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN09-006-S01. |

### ST-TEN09-006-BE-09 test_invitation_redeem_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/accounts/test_invitation_redeem_api.py` (New) |
| Classes and methods | `TestInvitationRedeemApi` (P: ticket, one message). Contract: C-TEN09-06 |
| What to do | 1. Create `backend/tests/api/accounts/test_invitation_redeem_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: ticket, one message.<br>3. Name each case with its id: TC-TEN09-006-P01, TC-TEN09-006-C06.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-006-P01, TC-TEN09-006-C06. Pack card: ST-TEN09-006-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN09-006-BE-09 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-006-BE-10 test_invitation_redeem_security.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/accounts/test_invitation_redeem_security.py` (New) |
| Classes and methods | `TestInvitationRedeemSecurity` (S: single use, same message, hash compare, never logged). Contract: C-TEN09-06 |
| What to do | 1. Create `backend/tests/security/accounts/test_invitation_redeem_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: single use, same message, hash compare, never logged.<br>3. Name each case with its id: TC-TEN09-006-S01, TC-TEN09-006-S02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-006-S01, TC-TEN09-006-S02. Pack card: ST-TEN09-006-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN09-006-BE-10 |
| OWASP | A07 · AC-SEC-TEN-16-07 · proves the control built in ST-TEN09-006-BE-04: An invitation link is used once; refused after use, after 7 days, after cancel or after a newer link, with one message; A07 · AC-SEC-TEN-16-08 · proves the control built in ST-TEN09-002-BE-08: The link is random and long, only its hash is stored, compared by hash, written to no log |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-006-J01, TC-TEN09-006-P01, TC-TEN09-006-S01, TC-TEN09-006-S02, TC-TEN09-006-C06); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-006-BE-01 | TEN09-006.1, TEN09-006.3, C-TEN09-06 | TC-TEN09-006-P01, TC-TEN09-006-S02, TC-TEN09-006-C06 | `backend/apps/admin_api/routers/auth/invitation_router.py` | S6 (6.6) |
| ST-TEN09-006-BE-02 | C-TEN09-06 | TC-TEN09-006-C06 | `backend/apps/admin_api/schemas/accounts/redeem_invitation_schema.py` | S6 (6.6) |
| ST-TEN09-006-BE-03 | TEN09-006.1 | TC-TEN09-006-J01 | `backend/apps/admin_api/dependencies/redeem_limit_dependency.py` | S6 (6.6) |
| ST-TEN09-006-BE-04 | TEN09-006.1, TEN09-006.2 | TC-TEN09-006-J01, TC-TEN09-006-P01, TC-TEN09-006-S01 | `backend/libs/accounts/services/invitation_redeem_service.py` | S6 (6.6) |
| ST-TEN09-006-BE-05 | - | - | `backend/libs/accounts/ports/step_ticket_port.py` | S6 (6.6) |
| ST-TEN09-006-BE-06 | - | - | `backend/libs/accounts/services/signed_step_ticket_service.py` | S6 (6.6) |
| ST-TEN09-006-BE-07 | - | - | `backend/libs/accounts/errors/invalid_link_exception.py` | S6 (6.6) |
| ST-TEN09-006-BE-08 | TEN09-006.1 | TC-TEN09-006-J01 | `backend/libs/accounts/services/test_invitation_redeem_service.py` | S6 (6.6) |
| ST-TEN09-006-BE-09 | TEN09-006.1, C-TEN09-06 | TC-TEN09-006-P01, TC-TEN09-006-C06 | `backend/tests/api/accounts/test_invitation_redeem_api.py` | S6 (6.6) |
| ST-TEN09-006-BE-10 | TEN09-006.2, TEN09-006.3 | TC-TEN09-006-S01, TC-TEN09-006-S02 | `backend/tests/security/accounts/test_invitation_redeem_security.py` | S6 (6.6) |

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
| 1 | TBD-Future EPIC-LGN-01: shape of the step ticket handed to the sign-in screen | Port `StepTicketPort`, stand-in `SignedStepTicketService`, replaced when the LGN-01 stories fix the ticket. | Open |
| 2 | Appendix B point 2: redeem call not in Annex D | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. | Open |
| 3 | Register DR-04 over the LLD: the register adds a rule to ST-TEN09-006-BE-01 | {blue}The public redeem route is added to the public route list of EPIC-SEC-01 (six routes now).{/blue} | Decided by register DR-04 |
| 4 | Register DR-04 over the LLD: the register adds a rule to ST-TEN09-006-BE-04 | {blue}Lookup by hash and mark-used go through `AuthLinkRepository.find_by_hash` and `CredentialLinkService.mark_used` of EPIC-LGN-01.{/blue} | Decided by register DR-04 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-006 (10 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
