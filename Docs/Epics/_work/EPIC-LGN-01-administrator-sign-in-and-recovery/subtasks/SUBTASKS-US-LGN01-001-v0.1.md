# Sub-tasks US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-001 Administrator's username and password are checked (step 1) (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S1), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 13 |
| Criteria | 4 (3 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-001-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-001-01 | AC-LGN-01-03 | Given a wrong username or a wrong password, when C-LGN01-01 is called, then the answer is one message ('The username or password is not right') that does not say which was wrong, together with the attempts left before the lock (decision L-D2). | TC-LGN01-001-J01 (J); TC-LGN01-001-P01 (P) | J: unit tests of `auth_router`, `AuthPresenter`, `LoginFlowService`, `AdminUserRepository`, `AdminRole`, `SignInService`; P: `test_wrong_pair_one_answer` in `backend/tests/api/test_login_api.py` | `ST-LGN01-001-BE-01`, `ST-LGN01-001-BE-03`, `ST-LGN01-001-BE-04`, `ST-LGN01-001-BE-06`, `ST-LGN01-001-BE-08`, `ST-LGN01-001-BE-10`, `ST-LGN01-001-BE-11`, `ST-LGN01-001-BE-13` (test pack) |
| AC-US-LGN01-001-02 | AC-SEC-LGN-01-02 | Given a username that does not exist and a username that exists with a wrong password, when each is submitted, then the text, the HTTP status and the shape of the answer are the same, and the attempts-left figure does not reveal whether the account exists. | TC-LGN01-001-S01 (S) | `test_ac_sec_lgn_01_02` in `backend/tests/security/test_sign_in_controls.py`; also: `test_unknown_user_same_answer` | `ST-LGN01-001-BE-03`, `ST-LGN01-001-BE-04`, `ST-LGN01-001-BE-06`, `ST-LGN01-001-BE-13` (test pack) |
| AC-US-LGN01-001-03 | AC-SEC-LGN-01-03 | Given repeated sign-in requests from one source, when the limit is passed, then further requests are limited with the standard error, and the answer does not say whether the account exists. | TC-LGN01-001-S02 (S) | `test_ac_sec_lgn_01_03` in `backend/tests/security/test_sign_in_controls.py`; also: `test_rate_limit_429` | `ST-LGN01-001-BE-01`, `ST-LGN01-001-BE-12`, `ST-LGN01-001-BE-13` (test pack) |
| AC-US-LGN01-001-04 | AC-SEC-LGN-01-13 | Given a username or password with a wrong type, length or format (for example a very long text), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved; markup or quote characters stay plain text. | TC-LGN01-001-S03 (S) | `test_ac_sec_lgn_01_13` in `backend/tests/security/test_sign_in_controls.py`; also: `test_bad_type_400`, `test_hostile_text_plain` | `ST-LGN01-001-BE-01`, `ST-LGN01-001-BE-02`, `ST-LGN01-001-BE-13` (test pack) |

The test-pack card of this story is `ST-LGN01-001-BE-13`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `RateLimitService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-002: `ST-LGN01-002-BE-13` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-003: `ST-LGN01-003-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-001-BE-13` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-001-BE-10` | Unit test of the card; TC-LGN01-001-J01 | AdminRole.PLATFORM_SUPER_ADMIN ... |
| 2 | `ST-LGN01-001-BE-09` | Unit test of the card (supporting, no case id) | admin_user_model.py |
| 3 | `ST-LGN01-001-BE-06` | Unit test of the card; TC-LGN01-001-J01, TC-LGN01-001-S01 | invalid_credentials_exception.py |
| 4 | `ST-LGN01-001-BE-07` | Unit test of the card (supporting, no case id) | account_locked_exception.py |
| 5 | `ST-LGN01-001-BE-08` | Unit test of the card; TC-LGN01-001-J01 | AdminUserRepository.get_by_username ... |
| 6 | `ST-LGN01-001-BE-02` | Unit test of the card; TC-LGN01-001-S03 | LoginRequestSchema.validate_username ... |
| 7 | `ST-LGN01-001-BE-04` | Unit test of the card; TC-LGN01-001-J01, TC-LGN01-001-S01 | LoginFlowService.start_sign_in ... |
| 8 | `ST-LGN01-001-BE-05` | Unit test of the card (supporting, no case id) | StepOneTokenService.issue ... |
| 9 | `ST-LGN01-001-BE-11` | Unit test of the card; TC-LGN01-001-J01 | SignInService.verify_password |
| 10 | `ST-LGN01-001-BE-12` | Unit test of the card; TC-LGN01-001-S02 | RateLimitService.check |
| 11 | `ST-LGN01-001-BE-03` | Unit test of the card; TC-LGN01-001-J01, TC-LGN01-001-S01 | AuthPresenter.present_step_one ... |
| 12 | `ST-LGN01-001-BE-01` | Unit test of the card; TC-LGN01-001-J01, TC-LGN01-001-S02, TC-LGN01-001-S03 | auth_router.login |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-001-BE-01 auth_router.login

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/auth/auth_router.py` : New (folder `routers/auth/` named in the epic; no file yet) |
| Classes and methods | auth_router: login (thin: rate limit, schema, one service call) |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router.<br>Rules from the LLD: thin: rate limit, schema, one service call. |
| Depends on | ST-LGN01-001-BE-02 (LoginRequestSchema); ST-LGN01-001-BE-03 (AuthPresenter); ST-LGN01-001-BE-04 (LoginFlowService); ST-LGN01-001-BE-05 (StepOneTokenService); ST-LGN01-001-BE-11 (SignInService); ST-LGN01-001-BE-12 (Reuse RateLimitService (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_auth_router.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S02, TC-LGN01-001-S03; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-001-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-02 LoginRequestSchema.validate_username ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/login_request_schema.py` : New |
| Classes and methods | LoginRequestSchema: validate_username, validate_password (type and length; plain text) |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'):<br>2. Check type and length of both fields; markup and quotes stay plain text; name the wrong field (control step for AC-SEC-LGN-01-13).<br>Rules from the LLD: type and length; plain text. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_login_request_schema.py` (G7); test cases it helps pass: TC-LGN01-001-S03; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| OWASP | A03 · AC-SEC-LGN-01-13 · Username and password are checked for type and length; markup and quotes stay plain text; the field is named in the refusal |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-001-S03 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-03 AuthPresenter.present_step_one ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/auth/auth_presenter.py` : New |
| Classes and methods | AuthPresenter: present_step_one, present_failure (one shape for wrong username and wrong password) |
| What to do | Write the presenter method(s) named. They shape the answer only; no rule and no database call. Never put a password, a code, a link value or a secret in a body.<br>Your part of the steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'):<br>5. On a match issue the one-time step-1 value bound to the account and answer `mfa_required`; no session yet (control step for AC-SEC-LGN-01-04).<br>Rules from the LLD: one shape for wrong username and wrong password. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/presenters/auth/test_auth_presenter.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-04 LoginFlowService.start_sign_in ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/accounts/services/login_flow_service.py` : New |
| Classes and methods | LoginFlowService: start_sign_in, dummy_check, attempts_left |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'), all of them:<br>1. Limit the call by source and by username; a passed limit is 429 with the standard body (control step for AC-SEC-LGN-01-03).<br>2. Check type and length of both fields; markup and quotes stay plain text; name the wrong field (control step for AC-SEC-LGN-01-13).<br>3. Find the account; if none, run a dummy hash check so the time is alike (control step for AC-SEC-LGN-01-02).<br>4. Compare the password with the stored hash. On a mismatch add one to the shared counter, lock at the limit and answer with the one wrong-pair body and the attempts left.<br>5. On a match issue the one-time step-1 value bound to the account and answer `mfa_required`; no session yet (control step for AC-SEC-LGN-01-04).<br>6. Write the audit entry for success or failure, without the password. |
| Depends on | ST-LGN01-001-BE-12 (Reuse RateLimitService (EPIC-SEC-01)); ST-LGN01-001-BE-02 (LoginRequestSchema); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-001-BE-11 (SignInService); ST-LGN01-003-BE-01 (FailedAttemptService); ST-LGN01-001-BE-05 (StepOneTokenService); ST-LGN01-001-BE-03 (AuthPresenter); ST-LGN01-002-BE-13 (AuthCookieUtil); ST-LGN01-006-BE-01 (AuthAuditService); ST-LGN01-001-BE-06 (invalid_credentials_exception.py); ST-LGN01-001-BE-07 (account_locked_exception.py); ST-LGN01-001-BE-09 (admin_user_model.py); ST-LGN01-001-BE-10 (AdminRole) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_login_flow_service.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| OWASP | A07 · AC-SEC-LGN-01-02 · A wrong username and a wrong password give the same text, status and shape; the attempts-left figure does not show whether the account exists |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-001-S01 of `AC-SEC-LGN-01-02` passes, and `@owasp A07 AC-SEC-LGN-01-02` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-05 StepOneTokenService.issue ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/step_one_token_service.py` : New |
| Classes and methods | StepOneTokenService: issue, consume (random id in an HTTP-only cookie; the state is held on the server, 5 minutes (Suggested)) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Your part of the steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'):<br>5. On a match issue the one-time step-1 value bound to the account and answer `mfa_required`; no session yet (control step for AC-SEC-LGN-01-04).<br>Rules from the LLD: random id in an HTTP-only cookie; the state is held on the server, 5 minutes (Suggested). |
| Depends on | ST-LGN01-001-BE-06 (invalid_credentials_exception.py); ST-LGN01-001-BE-07 (account_locked_exception.py); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-001-BE-09 (admin_user_model.py); ST-LGN01-001-BE-10 (AdminRole) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_step_one_token_service.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-001-01). The full cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-06 invalid_credentials_exception.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/invalid_credentials_exception.py` : New |
| Classes and methods | InvalidCredentialsException (401 INVALID_CREDENTIALS (name Suggested)) |
| What to do | Write the exception class named, carrying its HTTP status and reason code. It holds one plain message and no internal detail.<br>Rules from the LLD: 401 INVALID_CREDENTIALS (name Suggested). |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_invalid_credentials_exception.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-001-BE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-07 account_locked_exception.py (internal; no locked reply)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/account_locked_exception.py` : New |
| Classes and methods | AccountLockedException (internal only, DR-15: never sent to the person signing in; the sign-in answer for a locked account is the same InvalidCredentialsException reply as a wrong password: same body, same status, same timing path) |
| What to do | Write the exception class named as an internal signal only (no 423, no ACCOUNT_LOCKED reply). The sign-in flow turns it into the same generic invalid-credentials reply as a wrong password (same body, status and timing path); the lock is still recorded (audit entry, alert) and a recovery notice is mailed to the registered address. It holds one plain message and no internal detail.<br>Rules from DR-15 (decided 5 Dec 2026): a locked account gets the same message and status as a wrong password. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_account_locked_exception.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-001-01). The full cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-001-BE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-08 AdminUserRepository.get_by_username ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/admin_user/` : New (folder with contract.py, database.py, __init__.py) (named in structure) |
| Classes and methods | AdminUserRepository: get_by_username, get_by_id, bump_failed_attempts, set_locked, clear_attempts (contract.py, database.py, __init__.py; bound parameters only) |
| What to do | Write the repository folder (contract.py, database.py, __init__.py) with the methods named. Bound parameters only; no string-built queries. The contract file holds the interface, database.py the SQL.<br>Your part of the steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'):<br>3. Find the account; if none, run a dummy hash check so the time is alike (control step for AC-SEC-LGN-01-02).<br>Rules from the LLD: contract.py, database.py, __init__.py; bound parameters only. |
| Depends on | ST-LGN01-001-BE-09 (admin_user_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/repositories/admin_user/test_admin_user.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-09 admin_user_model.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/admin_user_model.py` : New (table from Annex C base revision)<br>**Register DR-11:** Table admin_users comes from migration 0001 accounts_tables (EPIC-SEC-01). Columns failed_attempts, locked_at, password_changed_at are not in the register list: ask SEC-01 to put them in 0001 (open point). DR-12 adds admin_users.status. LLD says revision lgn01_auth_tables. |
| Classes and methods | AdminUserModel (failed_attempts, locked_at, password_changed_at are Suggested columns if Annex C lacks them) |
| What to do | Write the model class for the table named. Map every column the LLD notes; a secret or hash column holds only the hashed or encrypted value.<br>Rules from the LLD: failed_attempts, locked_at, password_changed_at are Suggested columns if Annex C lacks them. |
| Depends on | ST-LGN01-001-BE-10 (AdminRole) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/models/test_admin_user_model.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-001-01). The full cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-001-BE-09 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-10 AdminRole.PLATFORM_SUPER_ADMIN ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/enums/admin_role_enum.py` : New |
| Classes and methods | AdminRole: PLATFORM_SUPER_ADMIN, PLATFORM_SUPPORT, TENANT_ADMIN, TENANT_VIEWER; AccountState: INVITED, ACTIVE, LOCKED (role ids 10001, 10002, 20001, 20002) |
| What to do | Write the enum class(es) named, with the members listed. Plain constants; no logic.<br>Rules from the LLD: role ids 10001, 10002, 20001, 20002. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/enums/test_admin_role_enum.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-001-BE-10 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-11 SignInService.verify_password

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/sign_in_service.py` : New (LLD: EPIC-SEC-01) - call and test)<br>**Register DR-05:** EPIC-LGN-01 owns the flow classes SignInService, MfaService and UserService; EPIC-SEC-01 owns only the rules (AccountLockPolicy, password policy, session rules). LLD says Reuse (EPIC-SEC-01). |
| Classes and methods | SignInService: verify_password (Argon2id compare; method name Suggested until the SEC-01 LLD exists) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Build it in this epic (see Register note in Files).<br>Your part of the steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'):<br>4. Compare the password with the stored hash. On a mismatch add one to the shared counter, lock at the limit and answer with the one wrong-pair body and the attempts left.<br>Rules from the LLD: Argon2id compare; method name Suggested until the SEC-01 LLD exists. |
| Depends on | ST-LGN01-001-BE-06 (invalid_credentials_exception.py); ST-LGN01-001-BE-07 (account_locked_exception.py); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-001-BE-09 (admin_user_model.py); ST-LGN01-001-BE-10 (AdminRole) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_sign_in_service.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-12 RateLimitService.check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/rate_limit_service.py` : Reuse (EPIC-SEC-01) - call and test<br>**Register DR-15:** When Redis is down, sign-in fails closed (the call is refused, not allowed). Add this case to the tests. |
| Classes and methods | RateLimitService: check (by source and by username; 429 never says if the account exists) |
| What to do | Do not rebuild `RateLimitService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S1, 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)'):<br>1. Limit the call by source and by username; a passed limit is 429 with the standard body (control step for AC-SEC-LGN-01-03).<br>Rules from the LLD: by source and by username; 429 never says if the account exists. |
| Depends on | ST-LGN01-001-BE-06 (invalid_credentials_exception.py); ST-LGN01-001-BE-07 (account_locked_exception.py); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-001-BE-09 (admin_user_model.py); ST-LGN01-001-BE-10 (AdminRole); Reuse RateLimitService (EPIC-SEC-01), or its fake in tests/ until it exists; platform: Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write first: the call test in `backend/libs/cache/services/test_rate_limit_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-001-S02; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LoginFlowService.start_sign_in (US-LGN01-001)' |
| OWASP | A07 · AC-SEC-LGN-01-03 · Repeated sign-in calls from one source are limited and the answer does not say whether the account exists |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-001-S02 of `AC-SEC-LGN-01-03` passes, and `@owasp A07 AC-SEC-LGN-01-03` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-001-BE-13 test_login_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_login_api.py` : New |
| Classes and methods | test_right_pair_gives_step_one_only, test_wrong_pair_one_answer, test_unknown_user_same_answer, test_rate_limit_429, test_bad_type_400, test_hostile_text_plain, test_no_session_after_step_one |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_right_pair_gives_step_one_only`; `test_wrong_pair_one_answer`; `test_unknown_user_same_answer`; `test_rate_limit_429`; `test_bad_type_400`; `test_hostile_text_plain`; `test_no_session_after_step_one`.<br>Security tests: S01 (`test_ac_sec_lgn_01_02`), S02 (`test_ac_sec_lgn_01_03`), S03 (`test_ac_sec_lgn_01_13`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_login_api.py`: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01, TC-LGN01-001-S02, TC-LGN01-001-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-001-BE-13 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-001-BE-01` | AC-LGN-01-03, AC-SEC-LGN-01-03, AC-SEC-LGN-01-13 | TC-LGN01-001-J01, TC-LGN01-001-S02, TC-LGN01-001-S03 | `backend/apps/admin_api/routers/auth/auth_router.py` | LLD S1 |
| `ST-LGN01-001-BE-02` | AC-SEC-LGN-01-13 | TC-LGN01-001-S03 | `backend/apps/admin_api/schemas/auth/login_request_schema.py` | LLD S1 |
| `ST-LGN01-001-BE-03` | AC-LGN-01-03, AC-SEC-LGN-01-02 | TC-LGN01-001-J01, TC-LGN01-001-S01 | `backend/apps/admin_api/presenters/auth/auth_presenter.py` | LLD S1 |
| `ST-LGN01-001-BE-04` | AC-LGN-01-03, AC-SEC-LGN-01-02 | TC-LGN01-001-J01, TC-LGN01-001-S01 | `backend/libs/accounts/services/login_flow_service.py` | LLD S1 |
| `ST-LGN01-001-BE-05` | supports AC-LGN-01-03 | supporting | `backend/libs/accounts/services/step_one_token_service.py` | LLD S1 |
| `ST-LGN01-001-BE-06` | AC-LGN-01-03, AC-SEC-LGN-01-02 | TC-LGN01-001-J01, TC-LGN01-001-S01 | `backend/libs/accounts/errors/invalid_credentials_exception.py` | LLD S1 |
| `ST-LGN01-001-BE-07` | supports AC-LGN-01-03 | supporting | `backend/libs/accounts/errors/account_locked_exception.py` | LLD S1 |
| `ST-LGN01-001-BE-08` | AC-LGN-01-03 | TC-LGN01-001-J01 | `backend/libs/accounts/repositories/admin_user/` | LLD S1 |
| `ST-LGN01-001-BE-09` | supports AC-LGN-01-03 | supporting | `backend/libs/accounts/models/admin_user_model.py` | LLD S1 |
| `ST-LGN01-001-BE-10` | AC-LGN-01-03 | TC-LGN01-001-J01 | `backend/libs/accounts/enums/admin_role_enum.py` | LLD S1 |
| `ST-LGN01-001-BE-11` | AC-LGN-01-03 | TC-LGN01-001-J01 | `backend/libs/accounts/services/sign_in_service.py` | LLD S1 |
| `ST-LGN01-001-BE-12` | AC-SEC-LGN-01-03 | TC-LGN01-001-S02 | `backend/libs/cache/services/rate_limit_service.py` | LLD S1 |
| `ST-LGN01-001-BE-13` | all | all | `backend/tests/api/test_login_api.py` | LLD S1 |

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
| 1 | TBD-LGN01-02: One shared counter for passwords and codes | {blue}One counter in `FailedAttemptService`{/blue} | Open |
| 2 | TBD-LGN01-04: When the locked answer may be shown | {blue}Never at sign-in: a locked account gets the same generic invalid-credentials reply as a wrong password; the check order sits in one method{/blue} | Decided by DR-15 (5 Dec 2026) |
| 3 | DR-15 (locked account gets the same message as a wrong password) against ACCOUNT_LOCKED 423 and a Locked page in the LLD, stories 003 and 017 and the HF page. | {blue}Decided 5 Dec 2026: DR-15 stands (same message). Stories 003 and 017, AC-LGN-01-06/07/09, the LLD and the HF page (state account-locked, now the recovery notice) are amended; the cards follow DR-15.{/blue} | Decided 5 Dec 2026 |
| 4 | DR-05: SignInService is built here (not reused). The Argon2id compare helper is a SEC-01 rule. | {blue}Confirm the split with the SEC-01 LLD{/blue} | Open |
| 5 | Columns failed_attempts, locked_at, password_changed_at are not in the register list for migration 0001. | {blue}Ask EPIC-SEC-01 to add them to 0001, or add to 0005{/blue} | Open |
| 6 | `ST-LGN01-001-BE-09`: register DR-11 applied; says revision lgn01_auth_tables. | {blue}Card follows the register{/blue} | Decided by register |
| 7 | `ST-LGN01-001-BE-11`: register DR-05 applied; says Reuse (EPIC-SEC-01). | {blue}Card follows the register{/blue} | Decided by register |
| 8 | `ST-LGN01-001-BE-12`: register DR-15 applied;  | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
