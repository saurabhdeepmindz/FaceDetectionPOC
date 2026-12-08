# Sub-tasks US-LGN01-012 Invitation and reset e-mails go only to the address on the account (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-012 Invitation and reset e-mails go only to the address on the account (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S6), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 7 |
| Criteria | 1 (1 security) |
| Story size (from the story) | Low |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-012-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-012-01 | AC-SEC-LGN-01-15 | Given an invitation or reset e-mail, when it is sent, then it goes only to the address held on the account (never to an address typed on the forgot-password page), contains no password or secret, and a slow or failed mail service gives the standard answer without internal detail. | TC-LGN01-012-S01 (S) | `test_ac_sec_lgn_01_15` in `backend/tests/security/test_sign_in_controls.py`; also: `test_goes_only_to_account_address`, `test_typed_address_never_used`, `test_no_secret_in_body`, `test_line_breaks_removed`, `test_slow_mail_standard_answer`, `test_retries_stop`, `test_dev_adapter_refused_in_production` | `ST-LGN01-012-BE-01`, `ST-LGN01-012-BE-02`, `ST-LGN01-012-BE-03`, `ST-LGN01-012-BE-04`, `ST-LGN01-012-BE-05`, `ST-LGN01-012-BE-06`, `ST-LGN01-012-BE-07` (test pack) |

This story has no non-security criterion, so there are no J, P or E cases; the S case of each criterion is the test.

The test-pack card of this story is `ST-LGN01-012-BE-07`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `OutsideCallService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-001: `ST-LGN01-001-BE-08` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| E-mail service INT-04 behind `MailSenderPort` (DR-04) | Host e-mail service via EPIC-SEC-01 outside-call client | Local file adapter in tests and development, refused in the production profile |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-012-BE-07` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-012-BE-02` | Unit test of the card; TC-LGN01-012-S01 | MailSenderPort.send |
| 2 | `ST-LGN01-012-BE-06` | Unit test of the card; TC-LGN01-012-S01 | MailSettings.timeout_seconds ... |
| 3 | `ST-LGN01-012-BE-05` | Unit test of the card; TC-LGN01-012-S01 | MailHeaderUtil.strip_line_breaks |
| 4 | `ST-LGN01-012-BE-01` | Unit test of the card; TC-LGN01-012-S01 | InvitationMailService.send_link ... |
| 5 | `ST-LGN01-012-BE-03` | Unit test of the card; TC-LGN01-012-S01 | HostMailAdapter.send |
| 6 | `ST-LGN01-012-BE-04` | Unit test of the card; TC-LGN01-012-S01 | OutsideCallService.call |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-012-BE-01 InvitationMailService.send_link ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/invitation_mail_service.py` : New<br>**Register DR-10:** The standard failure answer is built by ErrorBodyService and ErrorPresenter (EPIC-SEC-01). LLD says ExceptionHandler. |
| Classes and methods | InvitationMailService: send_link, build_message (address read from the account, never from a request) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S6, 'Steps: InvitationMailService.send_link (US-LGN01-012)'), all of them:<br>1. Load the address from the account record; a request never supplies it (control step for AC-SEC-LGN-01-15).<br>2. Build the message with the link and nothing else secret; strip line breaks from every header value.<br>3. Send with a timeout; retries wait longer each time and stop after the stated number.<br>4. A slow or failed service gives the standard answer without internal detail; the outcome is logged without secrets.<br>Rules from the LLD: address read from the account, never from a request. |
| Depends on | ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-012-BE-05 (MailHeaderUtil); ST-LGN01-012-BE-02 (MailSenderPort); ST-LGN01-012-BE-03 (HostMailAdapter); ST-LGN01-012-BE-04 (Reuse OutsideCallService (EPIC-SEC-01)); ST-LGN01-012-BE-06 (MailSettings); ST-LGN01-006-BE-01 (AuthAuditService); platform: Reuse ExceptionHandler (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_invitation_mail_service.py` (G7); test cases it helps pass: TC-LGN01-012-S01; the API or journey cases are in the test-pack card ST-LGN01-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: InvitationMailService.send_link (US-LGN01-012)' |
| OWASP | A05 · AC-SEC-LGN-01-15 · A slow or failing mail service gives the standard answer with no internal detail; no stack, query or path in a failure body |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-012-S01 of `AC-SEC-LGN-01-15` passes, and `@owasp A05 AC-SEC-LGN-01-15` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-012-BE-02 MailSenderPort.send

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/ports/mail_sender_port.py` : New |
| Classes and methods | MailSenderPort: send (Protocol; adapters below) |
| What to do | Write the port (a typing Protocol) named. It holds the method signature only, so a second adapter can be added later.<br>Your part of the steps (LLD S6, 'Steps: InvitationMailService.send_link (US-LGN01-012)'):<br>3. Send with a timeout; retries wait longer each time and stop after the stated number.<br>Rules from the LLD: Protocol; adapters below. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/ports/test_mail_sender_port.py` (G7); test cases it helps pass: TC-LGN01-012-S01; the API or journey cases are in the test-pack card ST-LGN01-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: InvitationMailService.send_link (US-LGN01-012)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-012-BE-03 HostMailAdapter.send

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/host_mail_adapter_service.py` : New |
| Classes and methods | HostMailAdapter: send (calls the outside-call client; cloud e-mail service INT-04) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Your part of the steps (LLD S6, 'Steps: InvitationMailService.send_link (US-LGN01-012)'):<br>3. Send with a timeout; retries wait longer each time and stop after the stated number.<br>Rules from the LLD: calls the outside-call client; cloud e-mail service INT-04. |
| Depends on | No other card of this epic; platform: Reuse OutsideCallService (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_host_mail_adapter_service.py` (G7); test cases it helps pass: TC-LGN01-012-S01; the API or journey cases are in the test-pack card ST-LGN01-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: InvitationMailService.send_link (US-LGN01-012)' |
| OWASP | A10 · AC-SEC-LGN-01-15 · Invitation and reset e-mail goes only to the address held on the account, with a time limit, growing retries and a stop |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-012-S01 of `AC-SEC-LGN-01-15` passes, and `@owasp A10 AC-SEC-LGN-01-15` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-012-BE-04 OutsideCallService.call

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/outside_call_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | OutsideCallService: call (timeout, growing retries, breaker; name Suggested) |
| What to do | Do not rebuild `OutsideCallService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S6, 'Steps: InvitationMailService.send_link (US-LGN01-012)'):<br>3. Send with a timeout; retries wait longer each time and stop after the stated number.<br>Rules from the LLD: timeout, growing retries, breaker; name Suggested. |
| Depends on | No other card of this epic; Reuse OutsideCallService (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/common/services/test_outside_call_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-012-S01; the API or journey cases are in the test-pack card ST-LGN01-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: InvitationMailService.send_link (US-LGN01-012)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-012-BE-05 MailHeaderUtil.strip_line_breaks

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/utils/mail_header_util.py` : New |
| Classes and methods | MailHeaderUtil: strip_line_breaks (applied to every value placed in a header or subject) |
| What to do | Write the helper method(s) named as small pure functions.<br>Your part of the steps (LLD S6, 'Steps: InvitationMailService.send_link (US-LGN01-012)'):<br>2. Build the message with the link and nothing else secret; strip line breaks from every header value.<br>Rules from the LLD: applied to every value placed in a header or subject. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/utils/test_mail_header_util.py` (G7); test cases it helps pass: TC-LGN01-012-S01; the API or journey cases are in the test-pack card ST-LGN01-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: InvitationMailService.send_link (US-LGN01-012)' |
| OWASP | A10 · AC-SEC-LGN-01-15 · Line breaks are removed from every value placed in a mail header or subject |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-012-S01 of `AC-SEC-LGN-01-15` passes, and `@owasp A10 AC-SEC-LGN-01-15` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-012-BE-06 MailSettings.timeout_seconds ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/config/mail.py` : New |
| Classes and methods | MailSettings: timeout_seconds, max_retries, first_wait_seconds, link_base_url (link_base_url from the environment) |
| What to do | Write the settings class(es) named. Values are read from the environment; an out-of-range value stops the start.<br>Your part of the steps (LLD S6, 'Steps: InvitationMailService.send_link (US-LGN01-012)'):<br>3. Send with a timeout; retries wait longer each time and stop after the stated number.<br>Rules from the LLD: link_base_url from the environment. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/config/test_mail.py` (G7); test cases it helps pass: TC-LGN01-012-S01; the API or journey cases are in the test-pack card ST-LGN01-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, table 'Steps: InvitationMailService.send_link (US-LGN01-012)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-012-BE-07 test_invitation_mail_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_invitation_mail_api.py` : New |
| Classes and methods | test_goes_only_to_account_address, test_typed_address_never_used, test_no_secret_in_body, test_line_breaks_removed, test_slow_mail_standard_answer, test_retries_stop, test_dev_adapter_refused_in_production |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_goes_only_to_account_address`; `test_typed_address_never_used`; `test_no_secret_in_body`; `test_line_breaks_removed`; `test_slow_mail_standard_answer`; `test_retries_stop`; `test_dev_adapter_refused_in_production`.<br>Security tests: S01 (`test_ac_sec_lgn_01_15`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_invitation_mail_api.py`: TC-LGN01-012-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-012-BE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-012-BE-01` | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `backend/libs/accounts/services/invitation_mail_service.py` | LLD S6 |
| `ST-LGN01-012-BE-02` | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `backend/libs/accounts/ports/mail_sender_port.py` | LLD S6 |
| `ST-LGN01-012-BE-03` | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `backend/libs/accounts/services/host_mail_adapter_service.py` | LLD S6 |
| `ST-LGN01-012-BE-04` | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `backend/libs/common/services/outside_call_service.py` | LLD S6 |
| `ST-LGN01-012-BE-05` | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `backend/libs/accounts/utils/mail_header_util.py` | LLD S6 |
| `ST-LGN01-012-BE-06` | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `backend/config/mail.py` | LLD S6 |
| `ST-LGN01-012-BE-07` | all | all | `backend/tests/api/test_invitation_mail_api.py` | LLD S6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | DR-04: MailSenderPort is owned here; EPIC-TEN-09 and EPIC-PLT-04 use it. | {blue}As the register states{/blue} | Open |
| 2 | DR-10: failure body from ErrorBodyService and ErrorPresenter. | {blue}As the register states{/blue} | Open |
| 3 | `ST-LGN01-012-BE-01`: register DR-10 applied; says ExceptionHandler. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
