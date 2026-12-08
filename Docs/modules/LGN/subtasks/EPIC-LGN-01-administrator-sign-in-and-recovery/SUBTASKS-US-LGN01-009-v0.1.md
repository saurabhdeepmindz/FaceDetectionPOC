# Sub-tasks US-LGN01-009 Person registers the authenticator app and the first code signs them in (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-009 Person registers the authenticator app and the first code signs them in (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S4), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 6 |
| Criteria | 2 (1 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-009-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-009-01 | AC-LGN-01-15 | Given the first-time second-factor set-up, when the person enters the first six-digit code from the app, then only a correct code completes set-up and signs them in; a wrong code keeps them on the page with the wrong-code message. | TC-LGN01-009-J01 (J); TC-LGN01-009-P01 (P) | J: unit tests of `credential_links_router`, `MfaRegisterRequestSchema`, `MfaEnrolmentService`, `AuthPresenter`; P: `test_right_first_code_signs_in`, `test_wrong_code_stays`, `test_old_app_ends`, `test_flow_expired_410`, `test_rollback_factor_and_session` in `backend/tests/api/test_mfa_enrolment_api.py` | `ST-LGN01-009-BE-01`, `ST-LGN01-009-BE-02`, `ST-LGN01-009-BE-03`, `ST-LGN01-009-BE-05`, `ST-LGN01-009-BE-06` (test pack) |
| AC-US-LGN01-009-02 | AC-SEC-LGN-01-14 | Given a second-factor secret, when a response, a log line or an address is produced, then the value is not in it; set-up responses tell the browser not to store them; the second-factor secret is shown only on the set-up page. | TC-LGN01-009-S01 (S) | `test_ac_sec_lgn_01_14` in `backend/tests/security/test_sign_in_controls.py`; also: `test_setup_gives_secret_once`, `test_secret_not_in_log_or_address`, `test_reload_makes_new_secret` | `ST-LGN01-009-BE-03`, `ST-LGN01-009-BE-04`, `ST-LGN01-009-BE-05`, `ST-LGN01-009-BE-06` (test pack) |

The test-pack card of this story is `ST-LGN01-009-BE-06`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `SecureTokenService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `UnitOfWork` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `MfaSecretCipher` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-002: `ST-LGN01-002-BE-05`, `ST-LGN01-002-BE-11`, `ST-LGN01-002-BE-15` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-003: `ST-LGN01-003-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-007: `ST-LGN01-007-BE-05`, `ST-LGN01-007-BE-06` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-008: `ST-LGN01-008-BE-10` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-009-BE-06` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-009-BE-02` | Unit test of the card; TC-LGN01-009-J01 | MfaRegisterRequestSchema.validate_code |
| 2 | `ST-LGN01-009-BE-03` | Unit test of the card; TC-LGN01-009-J01, TC-LGN01-009-S01 | MfaEnrolmentService.start_setup ... |
| 3 | `ST-LGN01-009-BE-04` | Unit test of the card; TC-LGN01-009-S01 | MfaSecretCipher.encrypt ... |
| 4 | `ST-LGN01-009-BE-05` | Unit test of the card; TC-LGN01-009-J01, TC-LGN01-009-S01 | AuthPresenter.present_mfa_setup |
| 5 | `ST-LGN01-009-BE-01` | Unit test of the card; TC-LGN01-009-J01 | credential_links_router.start_mfa_setup ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-009-BE-01 credential_links_router.start_mfa_setup ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/auth/credential_links_router.py` : Extend (same file) |
| Classes and methods | credential_links_router: start_mfa_setup, register_mfa |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-009-BE-02 (MfaRegisterRequestSchema); ST-LGN01-009-BE-03 (MfaEnrolmentService); ST-LGN01-009-BE-04 (Reuse SecretCipherService (EPIC-SEC-01)); ST-LGN01-009-BE-05 (AuthPresenter) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_credential_links_router.py` (G7); test cases it helps pass: TC-LGN01-009-J01, TC-LGN01-009-P01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-009-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-009-BE-02 MfaRegisterRequestSchema.validate_code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/mfa_register_request_schema.py` : New |
| Classes and methods | MfaRegisterRequestSchema: validate_code |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>6. Register: check six digits; verify against the pending secret; a wrong code adds one to the counter. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_mfa_register_request_schema.py` (G7); test cases it helps pass: TC-LGN01-009-J01, TC-LGN01-009-P01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-009-BE-03 MfaEnrolmentService.start_setup ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/mfa_enrolment_service.py` : New |
| Classes and methods | MfaEnrolmentService: start_setup, register_factor, build_otpauth_uri (secret held pending for the flow; shown once) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'), all of them:<br>5. Set-up: make a secret from the secure random source, hold it pending in the flow, answer once with the text and the otpauth address.<br>6. Register: check six digits; verify against the pending secret; a wrong code adds one to the counter.<br>7. In one unit of work store the encrypted secret, end earlier factors, create the session and end the flow.<br>8. Write the audit entries for password set and registration.<br>Rules from the LLD: secret held pending for the flow; shown once. |
| Depends on | ST-LGN01-007-BE-06 (Reuse SecureTokenService (EPIC-SEC-01)); ST-LGN01-007-BE-05 (FlowValueService); ST-LGN01-009-BE-02 (MfaRegisterRequestSchema); ST-LGN01-002-BE-15 (MfaService); ST-LGN01-003-BE-01 (FailedAttemptService); ST-LGN01-008-BE-10 (Reuse UnitOfWork (EPIC-SEC-01)); ST-LGN01-009-BE-04 (Reuse SecretCipherService (EPIC-SEC-01)); ST-LGN01-002-BE-11 (MfaFactorRepository); ST-LGN01-002-BE-05 (SessionIssueService); ST-LGN01-006-BE-01 (AuthAuditService) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_mfa_enrolment_service.py` (G7); test cases it helps pass: TC-LGN01-009-J01, TC-LGN01-009-P01, TC-LGN01-009-S01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: factor replace and session creation are one unit of work; test_rollback_factor_and_session. Not applicable: date rule, path identifier, form. |

### ST-LGN01-009-BE-04 MfaSecretCipher.encrypt ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/mfa_secret_cipher_service.py` : Reuse<br>**Register DR-10:** SecretCipherService belongs to EPIC-SEC-01. The file keeps the LLD path as a thin MfaSecretCipher that only calls SecretCipherService (no cipher code of its own). LLD says New cipher class. |
| Classes and methods | MfaSecretCipher: encrypt, decrypt (key from settings, never in code (Suggested class)) |
| What to do | Do not rebuild `SecretCipherService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>7. In one unit of work store the encrypted secret, end earlier factors, create the session and end the flow.<br>Rules from the LLD: key from settings, never in code (Suggested class). |
| Depends on | No other card of this epic; Reuse SecretCipherService (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/accounts/services/test_mfa_secret_cipher_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-009-S01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| OWASP | A02 · AC-SEC-LGN-01-14 · The app secret is stored encrypted, shown once, and kept out of logs and addresses; set-up replies are not stored by the browser |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-009-S01 of `AC-SEC-LGN-01-14` passes, and `@owasp A02 AC-SEC-LGN-01-14` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-009-BE-05 AuthPresenter.present_mfa_setup

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/auth/auth_presenter.py` : Extend (same file) |
| Classes and methods | AuthPresenter: present_mfa_setup (secret and otpauth address in the body only) |
| What to do | Write the presenter method(s) named. They shape the answer only; no rule and no database call. Never put a password, a code, a link value or a secret in a body.<br>Rules from the LLD: secret and otpauth address in the body only. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/presenters/auth/test_auth_presenter.py` (G7); test cases it helps pass: TC-LGN01-009-J01, TC-LGN01-009-P01, TC-LGN01-009-S01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-009-BE-05 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-009-BE-06 test_mfa_enrolment_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_mfa_enrolment_api.py` : New |
| Classes and methods | test_setup_gives_secret_once, test_reload_makes_new_secret, test_right_first_code_signs_in, test_wrong_code_stays, test_old_app_ends, test_secret_not_in_log_or_address, test_flow_expired_410, test_rollback_factor_and_session |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_setup_gives_secret_once`; `test_reload_makes_new_secret`; `test_right_first_code_signs_in`; `test_wrong_code_stays`; `test_old_app_ends`; `test_secret_not_in_log_or_address`; `test_flow_expired_410`; `test_rollback_factor_and_session`.<br>Security tests: S01 (`test_ac_sec_lgn_01_14`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_mfa_enrolment_api.py`: TC-LGN01-009-J01, TC-LGN01-009-P01, TC-LGN01-009-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-009-BE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-009-BE-01` | AC-LGN-01-15 | TC-LGN01-009-J01 | `backend/apps/admin_api/routers/auth/credential_links_router.py` | LLD S4 |
| `ST-LGN01-009-BE-02` | AC-LGN-01-15 | TC-LGN01-009-J01 | `backend/apps/admin_api/schemas/auth/mfa_register_request_schema.py` | LLD S4 |
| `ST-LGN01-009-BE-03` | AC-LGN-01-15, AC-SEC-LGN-01-14 | TC-LGN01-009-J01, TC-LGN01-009-S01 | `backend/libs/accounts/services/mfa_enrolment_service.py` | LLD S4 |
| `ST-LGN01-009-BE-04` | AC-SEC-LGN-01-14 | TC-LGN01-009-S01 | `backend/libs/accounts/services/mfa_secret_cipher_service.py` | LLD S4 |
| `ST-LGN01-009-BE-05` | AC-LGN-01-15, AC-SEC-LGN-01-14 | TC-LGN01-009-J01, TC-LGN01-009-S01 | `backend/apps/admin_api/presenters/auth/auth_presenter.py` | LLD S4 |
| `ST-LGN01-009-BE-06` | all | all | `backend/tests/api/test_mfa_enrolment_api.py` | LLD S4 |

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
| 1 | TBD-LGN01-13: QR code and what happens to the old secret | {blue}QR drawn in the browser; the new registration ends the old app{/blue} | Open |
| 2 | DR-10: SecretCipherService is EPIC-SEC-01's; the card is a thin call. | {blue}As the register states{/blue} | Open |
| 3 | `ST-LGN01-009-BE-04`: register DR-10 applied; says New cipher class. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
