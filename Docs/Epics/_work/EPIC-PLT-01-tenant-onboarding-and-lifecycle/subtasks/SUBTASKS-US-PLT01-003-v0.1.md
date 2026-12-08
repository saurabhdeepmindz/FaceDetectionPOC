# Sub-tasks US-PLT01-003 First administrator's invitation is sent and can be sent again (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-003. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-003 - First administrator's invitation is sent and can be sent again (BE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 6: 003-BE-01 to 003-BE-06 |
| Acceptance criteria | 3 (2 security) |
| Contracts used | C-PLT01-06 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-003-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-003-01 | AC-PLT-05-12 | {blue}Given the invitation cannot be sent, when the tenant is created, then the result says that the invitation was not sent and Send again is available through C-PLT01-06. This state is not drawn.{/blue} | TC-PLT01-003-J01 | TC-PLT01-003-P01 | ST-PLT01-003-BE-01, ST-PLT01-003-BE-02, ST-PLT01-003-BE-03; tests in ST-PLT01-003-BE-06 |
| AC-US-PLT01-003-02 | AC-SEC-PLT-05-06 | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after 7 days, can be used only for the invited account, and the Super Administrator never sees a password or link. | TC-PLT01-003-S01 (security suite) | - | ST-PLT01-003-BE-04; tests in ST-PLT01-003-BE-06 |
| AC-US-PLT01-003-03 | AC-SEC-PLT-05-08 | Given the invitation e-mail, when it is sent, then it goes only to the address typed in the form with line breaks removed, a slow or failing mail service ends in a clear result without internal detail, and retries wait longer each time and stop after a stated number. | TC-PLT01-003-S02 (security suite) | - | ST-PLT01-003-BE-01, ST-PLT01-003-BE-05; tests in ST-PLT01-003-BE-06 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Session guard `session_dependency.py` | EPIC-LGN-01 over SessionAuthenticationService (EPIC-SEC-01) | Test fixture signing a fake platform session |
| Standard failure body, exception handler, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, TenantScopeService | EPIC-SEC-01 | In-memory fakes in `tests/` only |
| `UserService.create_invited_user`, `CredentialLinkService.create_invitation`, `InvitationMailService.send_link` | EPIC-LGN-01 | `FakeFirstAdmin` in tests; the port keeps the rest unchanged |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-003-BE-06 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-003-BE-03 | TC-PLT01-003-J01, TC-PLT01-003-P01 | InvitationAlreadyAcceptedException |
| 3 | ST-PLT01-003-BE-01 | TC-PLT01-003-J01, TC-PLT01-003-P01, TC-PLT01-003-S02 | InvitationService.send_first_admin_invitation, InvitationService.resend |
| 4 | ST-PLT01-003-BE-02 | TC-PLT01-003-J01, TC-PLT01-003-P01 | tenants_router.resend_invitation |
| 5 | ST-PLT01-003-BE-04 | TC-PLT01-003-S01 | CredentialLinkService.create_invitation |
| 6 | ST-PLT01-003-BE-05 | TC-PLT01-003-S02 | InvitationMailService.send_link |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-003-BE-01 InvitationService: send_first_admin_invitation, resend

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/invitation_service.py` - New [not on disk yet] |
| Classes and methods | InvitationService: send_first_admin_invitation, resend |
| What to do | 1. Create `backend/libs/tenants/services/invitation_service.py` with InvitationService.send_first_admin_invitation, InvitationService.resend. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 6: After the commit ask for the invitation; a mail failure does not undo the tenant, `invitation_sent` is false.<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 1: Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06).<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 2: The mail goes to the address held on the account, line breaks removed, through the shared sender with a time limit and a limited number of growing retries (control step for AC-SEC-PLT-05-08).<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 3: Record `invitation_sent`; on failure answer with a clear result without internal detail.<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 4: Resend: refuse with ALREADY_ACCEPTED when the password was already set. |
| Depends on | ST-PLT01-002-BE-06 (FirstAdminPort); ST-PLT01-003-BE-04 (Reuse CredentialLinkService (EPIC-LGN-01)); ST-PLT01-003-BE-05 (Reuse InvitationMailService (EPIC-LGN-01)) |
| Test first | Write first, in the closing card's file: TC-PLT01-003-J01, TC-PLT01-003-P01, TC-PLT01-003-S02. Closing card: ST-PLT01-003-BE-06. Own unit test beside the code: `backend/libs/tenants/services/test_invitation_service.py` (no TC id of its own; it carries story US-PLT01-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)'. When pass 2 exists this row gains the file path. |
| OWASP | A05 · AC-SEC-PLT-05-08 · A slow or failing mail service ends in a clear result without internal detail |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S02` of `AC-SEC-PLT-05-08` passes, and `@owasp A05 AC-SEC-PLT-05-08` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-003-BE-02 tenants_router: resend_invitation

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend [exists on disk] |
| Classes and methods | tenants_router: resend_invitation |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/tenants_router.py` with the route function(s) tenants_router.resend_invitation. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 1: Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06).<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 2: The mail goes to the address held on the account, line breaks removed, through the shared sender with a time limit and a limited number of growing retries (control step for AC-SEC-PLT-05-08).<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 3: Record `invitation_sent`; on failure answer with a clear result without internal detail.<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 4: Resend: refuse with ALREADY_ACCEPTED when the password was already set. |
| Depends on | ST-PLT01-003-BE-01 (InvitationService); ST-PLT01-001-BE-02 (platform_role_dependency) |
| Test first | Write first, in the closing card's file: TC-PLT01-003-J01, TC-PLT01-003-P01. Closing card: ST-PLT01-003-BE-06. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` (no TC id of its own; it carries story US-PLT01-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifier in the path: `tenant_id` checked by the shared identifier pipe; route added to the hostile-input sweep and to the company-scope manifest. Late call: a resend that arrives after the password was set gives 409 ALREADY_ACCEPTED (`test_resend_after_accept_409`). Others: not applicable. |

### ST-PLT01-003-BE-03 InvitationAlreadyAcceptedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/invitation_already_accepted_exception.py` - New [not on disk yet] |
| Classes and methods | InvitationAlreadyAcceptedException (409 ALREADY_ACCEPTED (suggested)) |
| What to do | 1. Create `backend/libs/tenants/errors/invitation_already_accepted_exception.py` with InvitationAlreadyAcceptedException. It carries the code the standard failure body shows; no internal detail in the message.<br>2. LLD note: 409 ALREADY_ACCEPTED (suggested).<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 4: Resend: refuse with ALREADY_ACCEPTED when the password was already set. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-003-J01, TC-PLT01-003-P01. Closing card: ST-PLT01-003-BE-06. Own unit test beside the code: `backend/libs/tenants/errors/test_invitation_already_accepted_exception.py` (no TC id of its own; it carries story US-PLT01-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-003-BE-04 CredentialLinkService: create_invitation

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/credential_link_service.py` - Reuse (EPIC-LGN-01) - call and test |
| Classes and methods | CredentialLinkService: create_invitation (one-time, unguessable, 7 days, newer cancels older; the Super Administrator never sees it) |
| What to do | 1. Do not rebuild CredentialLinkService: it is made by EPIC-LGN-01. This card uses CredentialLinkService.create_invitation in InvitationService.send_first_admin_invitation and resend and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-LGN-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: one-time, unguessable, 7 days, newer cancels older; the Super Administrator never sees it.<br>4. The link is a row of the single `auth_links` table, purpose invitation (DR-04).<br>5. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 1: Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-003-S01. Closing card: ST-PLT01-003-BE-06. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A07 · AC-SEC-PLT-05-06 · The invitation link is one-time, cannot be guessed, expires after 7 days, works for the invited account only, and a newer link cancels the older one |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S01` of `AC-SEC-PLT-05-06` passes, and `@owasp A07 AC-SEC-PLT-05-06` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-003-BE-05 InvitationMailService: send_link

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/invitation_mail_service.py` - Reuse (EPIC-LGN-01) - call and test |
| Classes and methods | InvitationMailService: send_link (goes only to the address on the account, through the shared outside-call client) |
| What to do | 1. Do not rebuild InvitationMailService: it is made by EPIC-LGN-01. This card uses InvitationMailService.send_link in InvitationService.send_first_admin_invitation and resend and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-LGN-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: goes only to the address on the account, through the shared outside-call client.<br>4. The mail goes through the one `MailSenderPort` of EPIC-LGN-01 (DR-04).<br>5. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 2: The mail goes to the address held on the account, line breaks removed, through the shared sender with a time limit and a limited number of growing retries (control step for AC-SEC-PLT-05-08). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-003-S02. Closing card: ST-PLT01-003-BE-06. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A10 · AC-SEC-PLT-05-08 · The invitation e-mail goes only to the address held on the account, with a time limit and a limited number of retries |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S02` of `AC-SEC-PLT-05-08` passes, and `@owasp A10 AC-SEC-PLT-05-08` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-003-BE-06 test_invitation_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_invitation_api.py` - New [not on disk yet] |
| Classes and methods | test_invitation_sent_flag, test_not_sent_still_201, test_resend_cancels_old_link, test_resend_after_accept_409, test_mail_down_clear_result |
| What to do | 1. Create `backend/tests/api/test_invitation_api.py` with the tests: test_invitation_sent_flag, test_not_sent_still_201, test_resend_cancels_old_link, test_resend_after_accept_409, test_mail_down_clear_result. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_invitation_sent_flag, test_not_sent_still_201, test_resend_cancels_old_link, test_resend_after_accept_409, test_mail_down_clear_result. Test cases of the story: TC-PLT01-003-S01, TC-PLT01-003-S02, TC-PLT01-003-J01, TC-PLT01-003-P01. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-003-BE-01 | AC-US-PLT01-003-01, AC-US-PLT01-003-03 | TC-PLT01-003-J01, TC-PLT01-003-P01, TC-PLT01-003-S02 | `backend/libs/tenants/services/invitation_service.py` | LLD S2 |
| ST-PLT01-003-BE-02 | AC-US-PLT01-003-01 | TC-PLT01-003-J01, TC-PLT01-003-P01 | `backend/apps/admin_api/routers/tenants/tenants_router.py` | LLD S2 |
| ST-PLT01-003-BE-03 | AC-US-PLT01-003-01 | TC-PLT01-003-J01, TC-PLT01-003-P01 | `backend/libs/tenants/errors/invitation_already_accepted_exception.py` | LLD S2 |
| ST-PLT01-003-BE-04 | AC-US-PLT01-003-02 | TC-PLT01-003-S01 | `backend/libs/accounts/services/credential_link_service.py` | LLD S2 |
| ST-PLT01-003-BE-05 | AC-US-PLT01-003-03 | TC-PLT01-003-S02 | `backend/libs/accounts/services/invitation_mail_service.py` | LLD S2 |
| ST-PLT01-003-BE-06 | - | - | `backend/tests/api/test_invitation_api.py` | LLD S2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | none beyond the LLD | - |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
