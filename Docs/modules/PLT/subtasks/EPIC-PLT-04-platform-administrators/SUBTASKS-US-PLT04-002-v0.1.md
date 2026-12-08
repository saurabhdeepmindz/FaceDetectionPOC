# Sub-tasks US-PLT04-002 Super Administrator: add a platform administrator and send the invitation

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-002 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-002 Super Administrator: add a platform administrator and send the invitation (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to add a platform administrator with a role and send a one-time invitation, so that a new colleague can set a password and register the second factor. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-002; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-02; uses: none |
| Sub-tasks | 8 cards (002-BE-01, 002-BE-02, 002-BE-03, 002-BE-04, 002-BE-05, 002-BE-06, 002-BE-07, 002-BE-08) |
| Security criteria | 7 of 10 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-002-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-002-01 | AC-PLT-08-03 | Given valid name, e-mail and role, when Send invitation is pressed, then the user is created with that role, a one-time invitation is sent, a message says the invitation is valid for 7 days, and the user appears as Invite pending with second factor Not registered. | `TC-PLT04-002-J01` | `TC-PLT04-002-P01` | - | `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-02 | AC-PLT-08-04 | Given an empty name, an empty or wrong e-mail or no role, when the call is made, then nothing is created and no e-mail is sent. | `TC-PLT04-002-J02` | `TC-PLT04-002-P02` | - | `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-03 | AC-PLT-08-14 | {blue}Given an e-mail that already belongs to a platform user, when the invitation is sent, then it is refused with a message and nothing is created.{/blue} | `TC-PLT04-002-J03` | `TC-PLT04-002-P03` | - | `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-04 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call add directly on the API, then the server refuses with the standard error and writes an audit entry; the platform user routes are not reachable with tenant credentials. | - | - | `TC-PLT04-002-S01` | `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-05 | AC-SEC-PLT-08-05 | Given a name, an e-mail or a role with a wrong type, length or format, or an e-mail already in use, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved; markup, quote characters and line breaks stay plain text everywhere they are shown or placed in a header or e-mail. | - | - | `TC-PLT04-002-S02` | `ST-PLT04-002-BE-05`, `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-06 | AC-SEC-PLT-08-06 | Given Send invitation pressed twice (double click, retry), when the second arrives, then there is no second user and only the newest link works. | - | - | `TC-PLT04-002-S03` | `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-07 | AC-SEC-PLT-08-07 | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after its validity, can be used only for the invited account, and nobody, including the Super Administrator, sees the link or sets another person's password. | - | - | `TC-PLT04-002-S04` | `ST-PLT04-002-BE-01`, `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-08 | AC-SEC-PLT-08-10 | Given an add, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | - | - | `TC-PLT04-002-S05` | `ST-PLT04-002-BE-07` |
| AC-US-PLT04-002-09 | AC-SEC-PLT-08-11 | Given the invitation e-mail, when it is sent, then it goes only to the typed address, contains no password or secret, and a slow or failing mail service gives the standard answer without internal detail; retries wait longer each time and stop after a stated number. | - | - | `TC-PLT04-002-S06` | `ST-PLT04-002-BE-07`, `ST-PLT04-002-BE-08` |
| AC-US-PLT04-002-10 | AC-SEC-PLT-08-13 | {blue}Given a failure part-way through add (for example the user is saved but the invitation cannot be sent), when it happens, then nothing is left half done and the administrator gets a clear result.{/blue} | - | - | `TC-PLT04-002-S07` | `ST-PLT04-002-BE-07` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/accounts/services/test_invitation_mail_service.py` | Suggested name (not in the LLD). |
| P | `backend/tests/api/test_platform_user_invitation_002_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_user_invitation_002_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-04` | `backend/libs/accounts/repositories/user/contract.py` (UserRepository) | `ST-PLT04-002-BE-07` |
| `ST-PLT04-001-BE-05` | `backend/libs/accounts/repositories/user/database.py` (DatabaseUserRepository) | `ST-PLT04-002-BE-07` |
| `ST-PLT04-001-BE-08` | `backend/apps/admin_api/presenters/accounts/platform_user_presenter.py` (PlatformUserPresenter) | `ST-PLT04-002-BE-07` |
| `ST-PLT04-003-BE-01` | `backend/libs/accounts/errors/not_pending_exception.py` (NotPendingException) | `ST-PLT04-002-BE-07` |
| `ST-PLT04-007-BE-02` | `backend/libs/audit/services/platform_audit_recorder.py` (PlatformAuditRecorder) | `ST-PLT04-002-BE-07` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse InvitationIssuerPort (EPIC-LGN-01, DR-04: one `auth_links` table)
- Reuse MailSenderPort (EPIC-LGN-01, DR-04)
- Reuse PlatformRoleDependency (EPIC-SEC-01)
- Reuse RateLimitService (EPIC-SEC-01)
- Reuse UserRepository (EPIC-LGN-01, DR-05)
- Reuse invitation service (EPIC-LGN-01)
- Reuse repeat protection (EPIC-SEC-01)
- Reuse repeat protection and RateLimitService (EPIC-SEC-01)
- Reuse shared validation (EPIC-SEC-01)
- Reuse standard failure body (EPIC-SEC-01)
- Reuse the outside-call client (EPIC-SEC-01)
- Reuse the repeat protection and the unit-of-work helper (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-002-BE-07` | every test case of this story as a placeholder: J01, P01, J02, P02, J03, P03, S01, S02, S03, S04, S05, S06, S07 | tests only (`backend/libs/accounts/services/platform_user_invitation_service.py` and the files of section 2) |
| 1 | `ST-PLT04-002-BE-03` | supporting test beside the file | email_in_use_exception.py: EmailInUseException |
| 2 | `ST-PLT04-002-BE-04` | supporting test beside the file | mail_unavailable_exception.py: MailUnavailableException |
| 3 | `ST-PLT04-002-BE-01` | S04 | invitation_issuer_port.py: InvitationIssuerPort.issue, InvitationIssuerPort.cancel_open |
| 4 | `ST-PLT04-002-BE-02` | supporting test beside the file | mail_sender_port.py: MailSenderPort.send (owned by EPIC-LGN-01) |
| 5 | `ST-PLT04-002-BE-06` | supporting test beside the file | <number from DR-11>_platform_user_email_unique.py: upgrade, downgrade |
| 6 | `ST-PLT04-002-BE-05` | S02 | platform_user_create_schema.py: PlatformUserCreateSchema.validate_fields |
| 7 | `ST-PLT04-002-BE-08` | S06 | invitation_mail_service.py: InvitationMailService.send_invitation |
| 8 | `ST-PLT04-002-BE-07` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-002-BE-07`. The card order below is the LLD order.

### ST-PLT04-002-BE-01 InvitationIssuerPort

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/ports/invitation_issuer_port.py` - New (not in the skeleton) |
| Classes and methods | InvitationIssuerPort.issue, InvitationIssuerPort.cancel_open |
| What to do | 1. Write the Protocol `InvitationIssuerPort` in `invitation_issuer_port.py` with the method signatures `issue, cancel_open`: names, typed arguments, typed result, no body.<br>2. Note from the LLD: Filled by the invitation service of EPIC-LGN-01; stand-in in invitation_fakes.py.<br>3. Services depend on this port, never on the adapter (rule B3). Write the stand-in (fake) for tests so work does not wait for the other epic. |
| Depends on | Reuse invitation service (EPIC-LGN-01) |
| Test first | `TC-PLT04-002-S04` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/ports/test_invitation_issuer_port.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-002-BE-01); no separate steps table |
| OWASP | A07 · AC-SEC-PLT-08-07 · Invitation is one-time, unguessable, expires, works only for the invited account (hash stored) |
| Done when | the tests S04 pass; the security test `TC-PLT04-002-S04` of `AC-SEC-PLT-08-07` passes, and `@owasp A07 AC-SEC-PLT-08-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-02 InvitationMailPort

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/ports/mail_sender_port.py` - Reuse (owned by EPIC-LGN-01). LLD says New `InvitationMailPort.send_invitation` in `invitation_mail_port.py`; the register wins (DR-04) |
| Classes and methods | MailSenderPort.send (owned by EPIC-LGN-01) |
| What to do | 1. Do not write a new port. Use `MailSenderPort` of EPIC-LGN-01 (DR-04). Its send method name is the one EPIC-LGN-01 gives it.<br>2. Wire the stand-in `FakeMailSender` (the test mailbox) for tests, so the stories of this epic run before the real e-mail service exists.<br>3. Test: the fake records the typed address, the subject and the body, and the body holds no password and no secret. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/ports/test_mail_sender_port.py`; it carries story US-PLT04-002 and the criteria of the cards that use it. The card is covered by `ST-PLT04-002-BE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-002-BE-02); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-03 EmailInUseException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/errors/email_in_use_exception.py` - New (not in the skeleton) |
| Classes and methods | EmailInUseException |
| What to do | 1. Create `EmailInUseException` in `email_in_use_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 409 EMAIL_IN_USE.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/errors/test_email_in_use_exception.py`; it carries story US-PLT04-002 and the criteria of the cards that use it. The card is covered by `ST-PLT04-002-BE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-002-BE-03); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-04 MailUnavailableException

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/accounts/errors/mail_unavailable_exception.py` - New (not in the skeleton) |
| Classes and methods | MailUnavailableException |
| What to do | 1. Create `MailUnavailableException` in `mail_unavailable_exception.py` as a subclass of the shared base exception (EPIC-SEC-01). It carries the status and reason code: 503; unit of work undone.<br>2. Services raise it; the shared handler turns it into the standard failure body. Write no body, stack or query text here.<br>3. Add one unit test that the status and reason code are the ones named above. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/accounts/errors/test_mail_unavailable_exception.py`; it carries story US-PLT04-002 and the criteria of the cards that use it. The card is covered by `ST-PLT04-002-BE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-002-BE-04); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-05 PlatformUserCreateSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/accounts/platform_user_create_schema.py` - New (not in the skeleton) |
| Classes and methods | PlatformUserCreateSchema.validate_fields |
| What to do | 1. Write `PlatformUserCreateSchema.validate_fields` in `platform_user_create_schema.py`. name 1 to 100, e-mail at most 254, role one of two.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Reuse shared validation (EPIC-SEC-01) |
| Test first | `TC-PLT04-002-S02` (write first from the pack; they fail before the code). Test file: `backend/apps/admin_api/schemas/accounts/test_platform_user_create_schema.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT04-002-BE-05); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-08-05 · Name, e-mail and role checked by type, length, format; used e-mail refused; plain text everywhere |
| Done when | the tests S02 pass; the security test `TC-PLT04-002-S02` of `AC-SEC-PLT-08-05` passes, and `@owasp A03 AC-SEC-PLT-08-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-06 <number from DR-11>_platform_user_email_unique

| Row | Detail |
|---|---|
| Relative size | Medium (needs a test database or several parts) |
| Files | `backend/migrations/versions/<number from DR-11>_platform_user_email_unique.py` - New |
| Classes and methods | upgrade, downgrade |
| What to do | 1. Write the Alembic file `<number from DR-11>_platform_user_email_unique.py` with `upgrade` and `downgrade`. Unique index on lower(email) where tenant_id is null (open point 11 of the epic).<br>2. Use the number the decision register gives (no other number). The file only creates or changes tables; no data rules.<br>3. Test: upgrade then downgrade on an empty database leaves the schema as it began. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/tests/data/test_platform_user_email_unique.py (Suggested folder)`; it carries story US-PLT04-002 and the criteria of the cards that use it. The card is covered by `ST-PLT04-002-BE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT04-002-BE-06); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-07 PlatformUserInvitationService

| Row | Detail |
|---|---|
| Relative size | Large (13 steps, 2 method(s)) |
| Files | `backend/libs/accounts/services/platform_user_invitation_service.py` - New (not in the skeleton). Test beside: `test_platform_user_invitation_service.py` |
| Classes and methods | PlatformUserInvitationService.add_user, PlatformUserInvitationService.resend_invitation |
| What to do | 1. Write `PlatformUserInvitationService` in `platform_user_invitation_service.py` with `add_user, resend_invitation`. test_platform_user_invitation_service.py beside. Each method one unit of work.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.2 steps of `PlatformUserInvitationService.add_user` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard: Super Administrator only; Idempotency-Key checked (same key, same result). Calls: Reuse PlatformRoleDependency, repeat protection (EPIC-SEC-01). Control: AC-SEC-PLT-08-01, 06.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Validate name, e-mail, role. Calls: PlatformUserCreateSchema.validate_fields. Control: AC-SEC-PLT-08-05.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Refuse a used e-mail (case ignored; empty tenant counts as one value). Calls: DatabaseUserRepository.find_platform_by_email. Control: EmailInUseException.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Open one unit of work: create the user (Invite pending, second factor Not registered). Calls: DatabaseUserRepository (add). Control: AC-SEC-PLT-08-13.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Issue the one-time invitation, only a hash stored, valid 7 days. Calls: InvitationIssuerPort.issue. Control: AC-SEC-PLT-08-07.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 6: Write the audit entry. Calls: PlatformAuditRecorder.record_action. Control: AC-SEC-PLT-08-10.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 7: Send the e-mail to the typed address; on failure undo all and answer 503. Calls: InvitationMailService.send_invitation. Control: AC-SEC-PLT-08-11.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 8: Commit and return the user without link or password. Calls: PlatformUserPresenter.present. Control: AC-SEC-PLT-08-09.<br>4. Follow the LLD 6.3 steps of `resend_invitation` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Guard and UUID check before any lookup. Calls: Reuse PlatformRoleDependency (EPIC-SEC-01). Control: AC-SEC-PLT-08-01.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Read the user; refuse unless Invite pending (409 NOT_PENDING). Calls: DatabaseUserRepository.get. Control: NotPendingException.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Check the resend limit (suggested 3 per hour per user). Calls: Reuse RateLimitService (EPIC-SEC-01). Control: AC-SEC-PLT-08-06.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: One unit of work: cancel the earlier link, issue a new one, audit entry. Calls: InvitationIssuerPort.cancel_open, .issue, PlatformAuditRecorder.record_action. Control: Only the newest link works.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Send to the stored address; undo on failure. Calls: InvitationMailService.send_invitation. Control: AC-SEC-PLT-08-11. |
| Depends on | `ST-PLT04-002-BE-01`; `ST-PLT04-002-BE-03`; `ST-PLT04-003-BE-01`; `ST-PLT04-001-BE-04`; `ST-PLT04-001-BE-05`; `ST-PLT04-001-BE-08`; `ST-PLT04-002-BE-05`; `ST-PLT04-007-BE-02`; `ST-PLT04-002-BE-08`; `ST-PLT04-002-BE-02`; `ST-PLT04-002-BE-04`; Reuse PlatformRoleDependency (EPIC-SEC-01); Reuse repeat protection (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse repeat protection and RateLimitService (EPIC-SEC-01); Reuse the repeat protection and the unit-of-work helper (EPIC-SEC-01); Reuse UserRepository (EPIC-LGN-01, DR-05); Reuse InvitationIssuerPort (EPIC-LGN-01, DR-04: one `auth_links` table); Reuse MailSenderPort (EPIC-LGN-01, DR-04); Port `InvitationIssuerPort` - stand-in: 7 days; fake issuer in tests / invitation_fakes.py; lock released by the repository in tests |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-002-J01`, `TC-PLT04-002-J02`, `TC-PLT04-002-J03` in `backend/libs/accounts/services/test_invitation_mail_service.py`; P: `TC-PLT04-002-P01`, `TC-PLT04-002-P02`, `TC-PLT04-002-P03` in `backend/tests/api/test_platform_user_invitation_002_api.py`; S: `TC-PLT04-002-S01`, `TC-PLT04-002-S02`, `TC-PLT04-002-S03`, `TC-PLT04-002-S04`, `TC-PLT04-002-S05`, `TC-PLT04-002-S06`, `TC-PLT04-002-S07` in `backend/tests/security/test_platform_user_invitation_002_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps of `PlatformUserInvitationService.add_user` |
| OWASP | A04 · AC-SEC-PLT-08-06 · A double click or retry of Send invitation makes one user; repeated resends are limited; A04 · AC-SEC-PLT-08-13 · A failure part-way through add or remove leaves nothing half done (one unit of work); A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes; A09 · AC-SEC-PLT-08-10 · tested here (built in ST-PLT04-007-BE-02): Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen |
| Done when | the tests J01, P01, J02, P02, J03, P03, S01, S02, S03, S04 ... pass; the security test `TC-PLT04-002-S03` of `AC-SEC-PLT-08-06` passes, and `@owasp A04 AC-SEC-PLT-08-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-002-S07` of `AC-SEC-PLT-08-13` passes, and `@owasp A04 AC-SEC-PLT-08-13` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-002-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-002-S05` of `AC-SEC-PLT-08-10` passes, and `@owasp A09 AC-SEC-PLT-08-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_add_user_failure_undoes_all`); Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-002-BE-08 InvitationMailService

| Row | Detail |
|---|---|
| Relative size | Medium (0 steps) |
| Files | `backend/libs/accounts/services/invitation_mail_service.py` - New (not in the skeleton) |
| Classes and methods | InvitationMailService.send_invitation |
| What to do | 1. Write `InvitationMailService` in `invitation_mail_service.py` with `send_invitation`. Fills InvitationMailPort through the outside-call client of EPIC-SEC-01 (timeout, back-off, stop).<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show). |
| Depends on | `ST-PLT04-002-BE-02`; `ST-PLT04-002-BE-01`; `ST-PLT04-002-BE-03`; `ST-PLT04-002-BE-04`; Reuse standard failure body (EPIC-SEC-01); Reuse MailSenderPort (EPIC-LGN-01, DR-04); Reuse the outside-call client (EPIC-SEC-01); Port `InvitationMailPort` - stand-in: FakeInvitationMail (test mailbox) |
| Test first | `TC-PLT04-002-S06` (write first from the pack; they fail before the code). Test file: `backend/libs/accounts/services/test_invitation_mail_service.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT04-002-BE-08); no separate steps table |
| OWASP | A10 · AC-SEC-PLT-08-11 · The e-mail goes only to the typed address, with timeout and retries that wait longer and stop; A05 · AC-SEC-PLT-08-11 · A slow or failing mail service gives the standard answer (503) without internal detail; the e-mail holds no password or secret |
| Done when | the tests S06 pass; the security test `TC-PLT04-002-S06` of `AC-SEC-PLT-08-11` passes, and `@owasp A10 AC-SEC-PLT-08-11`, `@owasp A05 AC-SEC-PLT-08-11` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-002-BE-01` | AC-US-PLT04-002-07 | S04 | `backend/libs/accounts/ports/invitation_issuer_port.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-002-BE-02` | - | supporting | `backend/libs/accounts/ports/mail_sender_port.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-002-BE-03` | - | supporting | `backend/libs/accounts/errors/email_in_use_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-002-BE-04` | - | supporting | `backend/libs/accounts/errors/mail_unavailable_exception.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-002-BE-05` | AC-US-PLT04-002-05 | S02 | `backend/apps/admin_api/schemas/accounts/platform_user_create_schema.py` | 6.2 Slice B - Add and invite (US-PLT04-002, back end) |
| `ST-PLT04-002-BE-06` | - | supporting | `backend/migrations/versions/<number from DR-11>_platform_user_email_unique.py` | 6.2 Slice B - Add and invite (US-PLT04-002, back end) |
| `ST-PLT04-002-BE-07` | AC-US-PLT04-002-01, AC-US-PLT04-002-02, AC-US-PLT04-002-03, AC-US-PLT04-002-04, AC-US-PLT04-002-05, AC-US-PLT04-002-06, AC-US-PLT04-002-07, AC-US-PLT04-002-08 ... | J01, P01, J02, P02, J03, P03, S01, S02, S03, S04, S05, S06, S07 | `backend/libs/accounts/services/platform_user_invitation_service.py` | 6.2 Slice B - Add and invite (US-PLT04-002, back end) |
| `ST-PLT04-002-BE-08` | AC-US-PLT04-002-09 | S06 | `backend/libs/accounts/services/invitation_mail_service.py` | 6.2 Slice B - Add and invite (US-PLT04-002, back end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `InvitationIssuerPort` (ST-PLT04-002-BE-01): the LLD says the one-time value is stored in `admin_invitations`. DR-04 replaces it with the one link table `auth_links` (purpose invitation), owned by EPIC-LGN-01. | {blue}Reach it only through `InvitationIssuerPort`; the table name never appears in this epic.{/blue} | - |
| 2 | `ST-PLT04-002-BE-02`: LLD says New `InvitationMailPort.send_invitation` in `invitation_mail_port.py`; the register (DR-04) says one `MailSenderPort`, owned by EPIC-LGN-01; no second mail port. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 3 | `ST-PLT04-002-BE-06`: the unique index on lower(email) where tenant_id is null has no number in the migration register (DR-11 lists 0000 to 0021 without it). | {blue}Ask the register owner for a number, or fold the index into 0001 accounts_tables (EPIC-SEC-01). Do not pick a number here.{/blue} | - |
| 4 | `ST-PLT04-002-BE-08` fills `InvitationMailPort` in the LLD; per DR-04 it calls `MailSenderPort` (EPIC-LGN-01) through the outside-call client. | {blue}Class and file stay; only the port it fills changes.{/blue} | - |
| 5 | DR-15: the second factor is required for all four console roles; the new user registers it on first sign-in (EPIC-LGN-01). | {blue}No code in this story; the list shows Not registered until then.{/blue} | - |
| 6 | TBD-PLT04-03: Role change and remove are not in FR-005.2 (from FRD). | {blue}Stand-in until it exists: Built as suggested; can be switched off in the router include{/blue} | - |
| 7 | TBD-PLT04-07: Invitation validity 7 days and send-again-cancels (not confirmed for platform users) (from T-D8 assumption). | {blue}Stand-in until it exists: 7 days; fake issuer in tests{/blue} | - |
| 8 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
