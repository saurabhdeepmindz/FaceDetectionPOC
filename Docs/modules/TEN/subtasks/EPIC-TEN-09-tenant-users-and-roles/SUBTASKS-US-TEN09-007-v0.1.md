# Sub-tasks US-TEN09-007 Invitation e-mail through the e-mail service

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-007. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-007 Invitation e-mail through the e-mail service (INT) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S7 (6.7); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 5 cards (ST-TEN09-007-IN-01 to ST-TEN09-007-IN-05) |
| Contracts | none owned; uses none |
| Test cases | 3 (1 security) |
| Test-pack card | ST-TEN09-007-IN-05 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-007.1 | AC-TEN-16-02 | {blue}Given a valid invitation, when it is sent, then the e-mail with the one-time link valid for 7 days leaves through the e-mail service and the link appears in no log.{/blue} | TC-TEN09-007-P01, TC-TEN09-007-E01 | ST-TEN09-007-IN-02, ST-TEN09-007-IN-05 |
| TEN09-007.2 | AC-SEC-TEN-16-16 | {blue}Given the e-mail service is slow or failing, when an invitation is sent, then the call times out, the Administrator is told it was not sent, no half invitation remains and no internal detail is returned.{/blue} | TC-TEN09-007-S01 | ST-TEN09-007-IN-02, ST-TEN09-007-IN-05 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse MailSenderPort (EPIC-LGN-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port `MailSenderPort` (`send(message)`) | E-mail service INT-04 | `RecordingEmailSender` (tests); the real adapter is the shared outside-call client (trigger: Provider chosen by the host; on-premise relay named by ABC) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-007-IN-04 | supporting cases | the test file `backend/libs/accounts/services/test_invitation_mail_service.py` itself (red) |
| 2 | ST-TEN09-007-IN-05 | TC-TEN09-007-P01, TC-TEN09-007-S01 | the test file `backend/tests/api/accounts/test_invitation_mail_api.py` itself (red) |
| 3 | ST-TEN09-007-IN-03 | smoke case | `backend/libs/accounts/errors/mail_send_failed_exception.py`: MailSendFailedException (no provider detail) |
| 4 | ST-TEN09-007-IN-01 | smoke case | `backend/libs/accounts/ports/mail_sender_port.py`: MailSenderPort: send(message) with time-out (EPIC-LGN-01; reused) |
| 5 | ST-TEN09-007-IN-02 | TC-TEN09-007-P01, TC-TEN09-007-E01, TC-TEN09-007-S01 | `backend/libs/accounts/services/invitation_mail_service.py`: InvitationMailService: send_link, build_message, _clean_text (line ... |

## 5. The sub-tasks

### ST-TEN09-007-IN-01 MailSenderPort: send with time-out

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/ports/mail_sender_port.py` (Reuse (EPIC-LGN-01, ST-LGN01-012-BE-02)). **Register DR-04:** One mail port, owned by EPIC-LGN-01; `EmailSenderPort` is not built here. |
| Classes and methods | `MailSenderPort`: `send(message)` with time-out (EPIC-LGN-01; reused). Contract: C-TEN09-02, C-TEN09-03 (LLD says: `EmailSenderPort`: `send(message)` with time-out (adapter: the shared outside-call client of EPIC-SEC-01) [security]) |
| What to do | 1. Register DR-04: One mail port, owned by EPIC-LGN-01; `EmailSenderPort` is not built here.<br>2. Do not rebuild `backend/libs/accounts/ports/mail_sender_port.py`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `MailSenderPort`: `send(message)` with time-out (EPIC-LGN-01; reused).<br>4. LLD S7, InvitationMailService.send, step 1: Build the message from the account address held by the service (never a typed address other than the one just validated), with the link and no password or secret.<br>5. LLD S7, InvitationMailService.send, step 3: Call the e-mail service through the port with the time-out; growing retry and breaker belong to the shared client.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse MailSenderPort (EPIC-LGN-01); ST-TEN09-007-IN-05 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-007-IN-05; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), table `Steps: `InvitationMailService.send`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-007-IN-02 InvitationMailService: send_link, build_message, _clean_text

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/invitation_mail_service.py` (Reuse (EPIC-LGN-01, ST-LGN01-012-BE-01)). **Register DR-01, DR-04:** The class is owned by EPIC-LGN-01; this card calls it, proves that line breaks are removed, and adds the cleaning only if it is missing. |
| Classes and methods | `InvitationMailService`: `send_link`, `build_message`, `_clean_text` (line breaks removed from user text) [security]. Contract: C-TEN09-02, C-TEN09-03 (LLD says: `InvitationMailService`: `send(invitation, link, email)`, `_clean_text` [security]) |
| What to do | 1. Register DR-01, DR-04: The class is owned by EPIC-LGN-01; this card calls it, proves that line breaks are removed, and adds the cleaning only if it is missing.<br>2. Do not rebuild `backend/libs/accounts/services/invitation_mail_service.py`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `InvitationMailService`: `send_link`, `build_message`, `_clean_text` (line breaks removed from user text) [security].<br>4. LLD S7, InvitationMailService.send, step 1: Build the message from the account address held by the service (never a typed address other than the one just validated), with the link and no password or secret.<br>5. LLD S7, InvitationMailService.send, step 2: Remove line-break characters from every user text before it enters a header.<br>6. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-007-IN-05 (tests written first) |
| Test first | From the test pack ST-TEN09-007-IN-05: TC-TEN09-007-P01, TC-TEN09-007-E01, TC-TEN09-007-S01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), table `Steps: `InvitationMailService.send`` |
| OWASP | A10 · AC-SEC-TEN-16-16 · The e-mail call times out, the Administrator is told it was not sent, no half invitation remains, no provider detail |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN09-007-S01` of AC-SEC-TEN-16-16 pass, and `@owasp A10 AC-SEC-TEN-16-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-007-IN-03 MailSendFailedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/mail_send_failed_exception.py` (New) |
| Classes and methods | `MailSendFailedException` (no provider detail). Contract: C-TEN09-02, C-TEN09-03 |
| What to do | 1. Create `backend/libs/accounts/errors/mail_send_failed_exception.py`.<br>2. Add the exception `MailSendFailedException`: a fixed code and a plain message, no internal or provider detail.<br>3. LLD S7, InvitationMailService.send, step 4: Return sent or failed without provider detail; on failure the caller rolls back.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-007-IN-05 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-007-IN-05; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), table `Steps: `InvitationMailService.send`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-007-IN-04 test_invitation_mail_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/test_invitation_mail_service.py` (New) |
| Classes and methods | `TestInvitationMailService` (J: line breaks removed, time-out, failure rolls back). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/libs/accounts/services/test_invitation_mail_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: line breaks removed, time-out, failure rolls back.<br>3. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: supporting cases without their own test id (they carry the story and criterion). Pack card: ST-TEN09-007-IN-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), file table row ST-TEN09-007-IN-04 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-007-IN-05 test_invitation_mail_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/accounts/test_invitation_mail_api.py` (New) |
| Classes and methods | `TestInvitationMailApi` (P, S: mail trap, link not in any log, slow service). Contract: C-TEN09-02 |
| What to do | 1. Create `backend/tests/api/accounts/test_invitation_mail_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P, S: mail trap, link not in any log, slow service.<br>3. Name each case with its id: TC-TEN09-007-P01, TC-TEN09-007-S01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-007-P01, TC-TEN09-007-S01. Pack card: ST-TEN09-007-IN-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), file table row ST-TEN09-007-IN-05 |
| OWASP | A10 · AC-SEC-TEN-16-16 · proves the control built in ST-TEN09-007-IN-02: The e-mail call times out, the Administrator is told it was not sent, no half invitation remains, no provider detail |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-007-P01, TC-TEN09-007-E01, TC-TEN09-007-S01); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-007-IN-01 | - | - | `backend/libs/accounts/ports/mail_sender_port.py` | S7 (6.7) |
| ST-TEN09-007-IN-02 | TEN09-007.1, TEN09-007.2 | TC-TEN09-007-P01, TC-TEN09-007-E01, TC-TEN09-007-S01 | `backend/libs/accounts/services/invitation_mail_service.py` | S7 (6.7) |
| ST-TEN09-007-IN-03 | - | - | `backend/libs/accounts/errors/mail_send_failed_exception.py` | S7 (6.7) |
| ST-TEN09-007-IN-04 | - | - | `backend/libs/accounts/services/test_invitation_mail_service.py` | S7 (6.7) |
| ST-TEN09-007-IN-05 | TEN09-007.1, TEN09-007.2 | TC-TEN09-007-P01, TC-TEN09-007-S01 | `backend/tests/api/accounts/test_invitation_mail_api.py` | S7 (6.7) |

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
| 1 | Appendix B point 7: on-premise mail relay is the customer's and not contracted | Point 7: Port `EmailSenderPort`; invitations cannot be sent in an on-premise install until ABC names the relay. | Open |
| 2 | Register DR-04 over the LLD: ST-TEN09-007-IN-01: LLD says `backend/libs/accounts/ports/email_sender_port.py`, the register gives `backend/libs/accounts/ports/mail_sender_port.py` | {blue}One mail port, owned by EPIC-LGN-01; `EmailSenderPort` is not built here.{/blue} | Decided by register DR-04 |
| 3 | Register DR-01, DR-04 over the LLD: ST-TEN09-007-IN-02: LLD says `InvitationMailService`: `send(invitation, link, email)`, `_clean_text` [security] | {blue}The class is owned by EPIC-LGN-01; this card calls it, proves that line breaks are removed, and adds the cleaning only if it is missing.{/blue} | Decided by register DR-01, DR-04 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-007 (5 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
