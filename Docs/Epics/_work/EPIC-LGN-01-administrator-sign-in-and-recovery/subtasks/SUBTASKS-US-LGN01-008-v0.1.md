# Sub-tasks US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-008 Person sets a new password from an invitation or an approved reset (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S4), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 11 |
| Criteria | 5 (3 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-008-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-008-01 | AC-LGN-01-13 | Given an invited person with a valid one-time link (valid 7 days, decision T-D8), when the new password and the repeat are sent, then the server accepts only a password of at least 12 characters with a letter and a digit that is the same in both fields, and then the next step is second-factor set-up. | TC-LGN01-008-J01 (J); TC-LGN01-008-P01 (P) | J: unit tests of `credential_links_router`, `SetPasswordService`, `UserService`, `PasswordHistoryRepository`, `NoStoreResponseUtil`; P: `test_set_password_ok`, `test_response_no_store_and_no_value` in `backend/tests/api/test_set_password_api.py` | `ST-LGN01-008-BE-01`, `ST-LGN01-008-BE-03`, `ST-LGN01-008-BE-05`, `ST-LGN01-008-BE-06`, `ST-LGN01-008-BE-07`, `ST-LGN01-008-BE-08`, `ST-LGN01-008-BE-09`, `ST-LGN01-008-BE-11` (test pack) |
| AC-US-LGN01-008-02 | AC-LGN-01-18 | Given an approved reset, when the person sets a new password through the one-time link and, if the second factor was reset, registers the app again before they are signed in, then the earlier password and app no longer work. | TC-LGN01-008-J02 (J); TC-LGN01-008-P02 (P) | J: unit tests of `SetPasswordService`, `UserService`; P: `test_reset_ends_old_password` in `backend/tests/api/test_set_password_api.py` | `ST-LGN01-008-BE-03`, `ST-LGN01-008-BE-05`, `ST-LGN01-008-BE-07`, `ST-LGN01-008-BE-11` (test pack) |
| AC-US-LGN01-008-03 | AC-SEC-LGN-01-06 | Given a new password that is shorter than 12 characters, lacks a letter or a digit, repeats one of the last five, or is on the list of common passwords, when it is set, then it is refused with the rule stated and the old password stays. | TC-LGN01-008-S01 (S) | `test_ac_sec_lgn_01_06` in `backend/tests/security/test_sign_in_controls.py`; also: `test_short_password_422`, `test_no_digit_422`, `test_last_five_422`, `test_common_password_422`, `test_old_password_stays_on_refusal` | `ST-LGN01-008-BE-03`, `ST-LGN01-008-BE-04`, `ST-LGN01-008-BE-06`, `ST-LGN01-008-BE-08`, `ST-LGN01-008-BE-11` (test pack) |
| AC-US-LGN01-008-04 | AC-SEC-LGN-01-14 | Given a password or link value, when a response, a log line or an address is produced, then the value is not in it; the set-password response tells the browser not to store it. | TC-LGN01-008-S02 (S) | `test_ac_sec_lgn_01_14` in `backend/tests/security/test_sign_in_controls.py`; also: `test_response_no_store_and_no_value`, `test_rollback_hash_history_link` | `ST-LGN01-008-BE-03`, `ST-LGN01-008-BE-09`, `ST-LGN01-008-BE-10`, `ST-LGN01-008-BE-11` (test pack) |
| AC-US-LGN01-008-05 | AC-SEC-LGN-01-13 | Given a password with a wrong type or length (for example a very long text), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-LGN01-008-S03 (S) | `test_ac_sec_lgn_01_13` in `backend/tests/security/test_sign_in_controls.py`; also: `test_bad_length_400` | `ST-LGN01-008-BE-01`, `ST-LGN01-008-BE-02`, `ST-LGN01-008-BE-11` (test pack) |

The test-pack card of this story is `ST-LGN01-008-BE-11`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `PasswordPolicy` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `UnitOfWork` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| `MfaSecretCipher` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-007: `ST-LGN01-007-BE-03`, `ST-LGN01-007-BE-05` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-008-BE-11` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-008-BE-07` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-J02 | password_history_model.py |
| 2 | `ST-LGN01-008-BE-08` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-S01 | password_rejected_exception.py |
| 3 | `ST-LGN01-008-BE-06` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-S01 | PasswordHistoryRepository.last_five ... |
| 4 | `ST-LGN01-008-BE-09` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-S02 | NoStoreResponseUtil.apply |
| 5 | `ST-LGN01-008-BE-04` | Unit test of the card; TC-LGN01-008-S01 | PasswordPolicy.check_rule ... |
| 6 | `ST-LGN01-008-BE-02` | Unit test of the card; TC-LGN01-008-S03 | SetPasswordRequestSchema.validate_lengths ... |
| 7 | `ST-LGN01-008-BE-03` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-J02, TC-LGN01-008-S01, TC-LGN01-008-S02 | SetPasswordService.set_password ... |
| 8 | `ST-LGN01-008-BE-05` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-J02 | UserService.create_invited_user ... |
| 9 | `ST-LGN01-008-BE-10` | Unit test of the card; TC-LGN01-008-S02 | UnitOfWork.run |
| 10 | `ST-LGN01-008-BE-01` | Unit test of the card; TC-LGN01-008-J01, TC-LGN01-008-S03 | credential_links_router.set_password |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-008-BE-01 credential_links_router.set_password

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/auth/credential_links_router.py` : Extend (same file) |
| Classes and methods | credential_links_router: set_password |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-008-BE-02 (SetPasswordRequestSchema); ST-LGN01-008-BE-03 (SetPasswordService); ST-LGN01-008-BE-05 (UserService); ST-LGN01-008-BE-10 (Reuse UnitOfWork (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_credential_links_router.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S03; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-008-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-02 SetPasswordRequestSchema.validate_lengths ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/set_password_request_schema.py` : New |
| Classes and methods | SetPasswordRequestSchema: validate_lengths, validate_match (12 to 128; both fields equal; server checks again) |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>2. Check both fields and the rule; name the broken rule and keep the old password (control step for AC-SEC-LGN-01-06).<br>Rules from the LLD: 12 to 128; both fields equal; server checks again. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_set_password_request_schema.py` (G7); test cases it helps pass: TC-LGN01-008-S03; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| OWASP | A03 · AC-SEC-LGN-01-13 · New and repeat password are checked for type and length; a very long text is refused and nothing is saved |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-008-S03 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-03 SetPasswordService.set_password ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/set_password_service.py` : New |
| Classes and methods | SetPasswordService: set_password, next_step |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'), all of them:<br>1. Read the flow value; an ended flow is LINK_INVALID.<br>2. Check both fields and the rule; name the broken rule and keep the old password (control step for AC-SEC-LGN-01-06).<br>3. In one unit of work store the new hash, add it to the history and mark the link used (or leave it open until the app is registered, for a combined reset).<br>4. Answer with no-store headers; the password is in no log, address or reply (control step for AC-SEC-LGN-01-14). |
| Depends on | ST-LGN01-007-BE-05 (FlowValueService); ST-LGN01-008-BE-02 (SetPasswordRequestSchema); ST-LGN01-008-BE-04 (Reuse PasswordPolicy (EPIC-SEC-01)); ST-LGN01-008-BE-06 (PasswordHistoryRepository); ST-LGN01-008-BE-10 (Reuse UnitOfWork (EPIC-SEC-01)); ST-LGN01-008-BE-05 (UserService); ST-LGN01-007-BE-03 (CredentialLinkService); ST-LGN01-008-BE-09 (NoStoreResponseUtil); ST-LGN01-008-BE-07 (password_history_model.py); ST-LGN01-008-BE-08 (password_rejected_exception.py); platform: Reuse Logging filter and header middleware (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_set_password_service.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-J02, TC-LGN01-008-P02, TC-LGN01-008-S01, TC-LGN01-008-S02; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| OWASP | A02 · AC-SEC-LGN-01-14 · A password or link value is in no response, log line or address; the set-password reply is not stored by the browser |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-008-S02 of `AC-SEC-LGN-01-14` passes, and `@owasp A02 AC-SEC-LGN-01-14` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: hash, history row and link use-up are one unit of work; test_rollback_hash_history_link makes the third write fail and shows the first two are undone. Not applicable: date rule, path identifier, form. |

### ST-LGN01-008-BE-04 PasswordPolicy.check_rule ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/password_policy.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | PasswordPolicy: check_rule, is_reused, is_common (12 characters, a letter and a digit, not the last five, not on the common list; list source Suggested) |
| What to do | Do not rebuild `PasswordPolicy`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>2. Check both fields and the rule; name the broken rule and keep the old password (control step for AC-SEC-LGN-01-06).<br>Rules from the LLD: 12 characters, a letter and a digit, not the last five, not on the common list; list source Suggested. |
| Depends on | No other card of this epic; Reuse PasswordPolicy (EPIC-SEC-01), or its fake in tests/ until it exists; platform: Reuse PasswordPolicy (EPIC-SEC-01) |
| Test first | Write first: the call test in `backend/libs/accounts/policies/test_password_policy.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-008-S01; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| OWASP | A07 · AC-SEC-LGN-01-06 · A password under 12 characters, without a letter or a digit, in the last five, or on the common list is refused with the rule stated |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-008-S01 of `AC-SEC-LGN-01-06` passes, and `@owasp A07 AC-SEC-LGN-01-06` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-05 UserService.create_invited_user ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/user_service.py` : New (LLD: EPIC-SEC-01) - call and test)<br>**Register DR-05:** UserService is owned and built here (create_invited_user, store_password_hash); PLT-04 and TEN-09 add small services beside it, not into it. LLD says Reuse (EPIC-SEC-01). |
| Classes and methods | UserService: create_invited_user, store_password_hash (create_invited_user is called by EPIC-PLT-01; store_password_hash name Suggested) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Build it in this epic (see Register note in Files).<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>3. In one unit of work store the new hash, add it to the history and mark the link used (or leave it open until the app is registered, for a combined reset).<br>Rules from the LLD: create_invited_user is called by EPIC-PLT-01; store_password_hash name Suggested. |
| Depends on | ST-LGN01-008-BE-06 (PasswordHistoryRepository); ST-LGN01-008-BE-07 (password_history_model.py); ST-LGN01-008-BE-08 (password_rejected_exception.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_user_service.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-J02, TC-LGN01-008-P02; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-06 PasswordHistoryRepository.last_five ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/password_history/` : New (folder with contract.py, database.py, __init__.py) |
| Classes and methods | PasswordHistoryRepository: last_five, add (contract.py, database.py, __init__.py) |
| What to do | Write the repository folder (contract.py, database.py, __init__.py) with the methods named. Bound parameters only; no string-built queries. The contract file holds the interface, database.py the SQL.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>2. Check both fields and the rule; name the broken rule and keep the old password (control step for AC-SEC-LGN-01-06).<br>3. In one unit of work store the new hash, add it to the history and mark the link used (or leave it open until the app is registered, for a combined reset).<br>Rules from the LLD: contract.py, database.py, __init__.py. |
| Depends on | ST-LGN01-008-BE-07 (password_history_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/repositories/password_history/test_password_history.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S01; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-07 password_history_model.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/password_history_model.py` : New (table Suggested)<br>**Register DR-11:** password_history is not in the register list; Suggested: add it to migration 0005 (open point). LLD says revision lgn01_auth_tables. |
| Classes and methods | PasswordHistoryModel (hash only) |
| What to do | Write the model class for the table named. Map every column the LLD notes; a secret or hash column holds only the hashed or encrypted value.<br>Rules from the LLD: hash only. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/models/test_password_history_model.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-J02, TC-LGN01-008-P02; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-008-BE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-08 password_rejected_exception.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/password_rejected_exception.py` : New |
| Classes and methods | PasswordRejectedException (422 PASSWORD_REJECTED names the rule) |
| What to do | Write the exception class named, carrying its HTTP status and reason code. It holds one plain message and no internal detail.<br>Rules from the LLD: 422 PASSWORD_REJECTED names the rule. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_password_rejected_exception.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S01; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-008-BE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-09 NoStoreResponseUtil.apply

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/utils/no_store_response_util.py` : New |
| Classes and methods | NoStoreResponseUtil: apply (no-store on set-password, mfa/setup and mfa/register replies; the shared header middleware is EPIC-SEC-01) |
| What to do | Write the helper method(s) named as small pure functions.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>4. Answer with no-store headers; the password is in no log, address or reply (control step for AC-SEC-LGN-01-14).<br>Rules from the LLD: no-store on set-password, mfa/setup and mfa/register replies; the shared header middleware is EPIC-SEC-01. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/utils/test_no_store_response_util.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S02; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-008-BE-10 UnitOfWork.run

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/database/services/unit_of_work_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | UnitOfWork: run (one commit or one rollback) |
| What to do | Do not rebuild `UnitOfWork`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S4, 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)'):<br>3. In one unit of work store the new hash, add it to the history and mark the link used (or leave it open until the app is registered, for a combined reset).<br>7. In one unit of work store the encrypted secret, end earlier factors, create the session and end the flow.<br>Rules from the LLD: one commit or one rollback. |
| Depends on | ST-LGN01-008-BE-06 (PasswordHistoryRepository); ST-LGN01-008-BE-07 (password_history_model.py); ST-LGN01-008-BE-08 (password_rejected_exception.py); Reuse UnitOfWork (EPIC-SEC-01), or its fake in tests/ until it exists; platform: Reuse UnitOfWork (EPIC-SEC-01) |
| Test first | Write first: the call test in `backend/libs/database/services/test_unit_of_work_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-008-S02; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: SetPasswordService.set_password and MfaEnrolmentService (US-LGN01-008, 009)' |
| OWASP | A04 · AC-SEC-LGN-01-14 · Link use-up and password write, or factor and session write, are one unit of work; a failure leaves nothing half-written |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-008-S02 of `AC-SEC-LGN-01-14` passes, and `@owasp A04 AC-SEC-LGN-01-14` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: test_rollback_hash_history_link (uses the shared UnitOfWork). Not applicable: date rule, path identifier, form. |

### ST-LGN01-008-BE-11 test_set_password_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_set_password_api.py` : New |
| Classes and methods | test_set_password_ok, test_short_password_422, test_no_digit_422, test_last_five_422, test_common_password_422, test_old_password_stays_on_refusal, test_reset_ends_old_password, test_response_no_store_and_no_value, test_rollback_hash_history_link, test_bad_length_400 |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_set_password_ok`; `test_short_password_422`; `test_no_digit_422`; `test_last_five_422`; `test_common_password_422`; `test_old_password_stays_on_refusal`; `test_reset_ends_old_password`; `test_response_no_store_and_no_value`; `test_rollback_hash_history_link`; `test_bad_length_400`.<br>Security tests: S01 (`test_ac_sec_lgn_01_06`), S02 (`test_ac_sec_lgn_01_14`), S03 (`test_ac_sec_lgn_01_13`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_set_password_api.py`: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-J02, TC-LGN01-008-P02, TC-LGN01-008-S01, TC-LGN01-008-S02, TC-LGN01-008-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, file table row ST-LGN01-008-BE-11 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-008-BE-01` | AC-LGN-01-13, AC-SEC-LGN-01-13 | TC-LGN01-008-J01, TC-LGN01-008-S03 | `backend/apps/admin_api/routers/auth/credential_links_router.py` | LLD S4 |
| `ST-LGN01-008-BE-02` | AC-SEC-LGN-01-13 | TC-LGN01-008-S03 | `backend/apps/admin_api/schemas/auth/set_password_request_schema.py` | LLD S4 |
| `ST-LGN01-008-BE-03` | AC-LGN-01-13, AC-LGN-01-18, AC-SEC-LGN-01-06, AC-SEC-LGN-01-14 | TC-LGN01-008-J01, TC-LGN01-008-J02, TC-LGN01-008-S01, TC-LGN01-008-S02 | `backend/libs/accounts/services/set_password_service.py` | LLD S4 |
| `ST-LGN01-008-BE-04` | AC-SEC-LGN-01-06 | TC-LGN01-008-S01 | `backend/libs/accounts/policies/password_policy.py` | LLD S4 |
| `ST-LGN01-008-BE-05` | AC-LGN-01-13, AC-LGN-01-18 | TC-LGN01-008-J01, TC-LGN01-008-J02 | `backend/libs/accounts/services/user_service.py` | LLD S4 |
| `ST-LGN01-008-BE-06` | AC-LGN-01-13, AC-SEC-LGN-01-06 | TC-LGN01-008-J01, TC-LGN01-008-S01 | `backend/libs/accounts/repositories/password_history/` | LLD S4 |
| `ST-LGN01-008-BE-07` | AC-LGN-01-13, AC-LGN-01-18 | TC-LGN01-008-J01, TC-LGN01-008-J02 | `backend/libs/accounts/models/password_history_model.py` | LLD S4 |
| `ST-LGN01-008-BE-08` | AC-LGN-01-13, AC-SEC-LGN-01-06 | TC-LGN01-008-J01, TC-LGN01-008-S01 | `backend/libs/accounts/errors/password_rejected_exception.py` | LLD S4 |
| `ST-LGN01-008-BE-09` | AC-LGN-01-13, AC-SEC-LGN-01-14 | TC-LGN01-008-J01, TC-LGN01-008-S02 | `backend/apps/admin_api/utils/no_store_response_util.py` | LLD S4 |
| `ST-LGN01-008-BE-10` | AC-SEC-LGN-01-14 | TC-LGN01-008-S02 | `backend/libs/database/services/unit_of_work_service.py` | LLD S4 |
| `ST-LGN01-008-BE-11` | all | all | `backend/tests/api/test_set_password_api.py` | LLD S4 |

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
| 1 | TBD-LGN01-12: Password rule beyond 12 characters; common list source | {blue}Full rule from `PasswordPolicy`; shown on refusal{/blue} | Open |
| 2 | password_history is not in the migration register. | {blue}Add it to migration 0005 and tell the register owner{/blue} | Open |
| 3 | DR-05: UserService is built here (LLD says Reuse). | {blue}As the register states{/blue} | Open |
| 4 | `ST-LGN01-008-BE-05`: register DR-05 applied; says Reuse (EPIC-SEC-01). | {blue}Card follows the register{/blue} | Decided by register |
| 5 | `ST-LGN01-008-BE-07`: register DR-11 applied; says revision lgn01_auth_tables. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
