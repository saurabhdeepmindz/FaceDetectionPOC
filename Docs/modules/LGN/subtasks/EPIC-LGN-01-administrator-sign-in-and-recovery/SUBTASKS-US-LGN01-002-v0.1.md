# Sub-tasks US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S1), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 16 |
| Criteria | 7 (5 security) |
| Story size (from the story) | High |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-002-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-002-01 | AC-LGN-01-01 | Given an administrator with an account and a registered authenticator app, when the right password and then the right six-digit code are sent, then a session is issued and the answer carries the menu of the role (platform roles the platform menu, tenant roles the tenant menu); the role comes from the account, never from anything typed. | TC-LGN01-002-J01 (J); TC-LGN01-002-P01 (P) | J: unit tests of `auth_router`, `CodeStepService`, `SessionIssueService`, `ReturnPathPolicy`, `ConsoleRoutes`, `AdminSessionRepository`, `MfaFactorRepository`, `AuthCookieUtil`, `AuthPresenter`, `MfaService`; P: `test_right_code_issues_session` in `backend/tests/api/test_code_step_api.py` | `ST-LGN01-002-BE-01`, `ST-LGN01-002-BE-03`, `ST-LGN01-002-BE-05`, `ST-LGN01-002-BE-06`, `ST-LGN01-002-BE-07`, `ST-LGN01-002-BE-09`, `ST-LGN01-002-BE-10`, `ST-LGN01-002-BE-11`, `ST-LGN01-002-BE-12`, `ST-LGN01-002-BE-13`, `ST-LGN01-002-BE-14`, `ST-LGN01-002-BE-15`, `ST-LGN01-002-BE-16` (test pack) |
| AC-US-LGN01-002-02 | AC-LGN-01-05 | Given step 2, when the code is wrong, then the answer is 'That code is not right' with the attempts left, and it does not say whether the password was right (decision L-D2). | TC-LGN01-002-J02 (J); TC-LGN01-002-P02 (P) | J: unit tests of `CodeStepService`, `MfaService`; P: `test_wrong_code_own_message` in `backend/tests/api/test_code_step_api.py` | `ST-LGN01-002-BE-03`, `ST-LGN01-002-BE-08`, `ST-LGN01-002-BE-15`, `ST-LGN01-002-BE-16` (test pack) |
| AC-US-LGN01-002-03 | AC-SEC-LGN-01-04 | Given a person who has passed step 1 only, when they call any protected page or route, then it is refused: a session is issued only after the correct code, for both administrator roles, at every sign-in. | TC-LGN01-002-S01 (S) | `test_ac_sec_lgn_01_04` in `backend/tests/security/test_sign_in_controls.py`; also: `test_no_step_one_401` | `ST-LGN01-002-BE-01`, `ST-LGN01-002-BE-03`, `ST-LGN01-002-BE-16` (test pack) |
| {blue}AC-US-LGN01-002-04{/blue} | AC-SEC-LGN-01-05 | {blue}Given a six-digit code that was already accepted once, when it is sent again within its time window, then it is refused.{/blue} | TC-LGN01-002-S02 (S) | `test_ac_sec_lgn_01_05` in `backend/tests/security/test_sign_in_controls.py`; also: `test_used_code_refused` | `ST-LGN01-002-BE-04`, `ST-LGN01-002-BE-16` (test pack) |
| AC-US-LGN01-002-05 | AC-SEC-LGN-01-08 | Given a successful sign-in, when the session is issued, then a new session value is used and any earlier one is invalid; the cookie cannot be read by page scripts, is sent only over secure transport and is not sent on cross-site requests. | TC-LGN01-002-S03 (S) | `test_ac_sec_lgn_01_08` in `backend/tests/security/test_sign_in_controls.py`; also: `test_cookie_flags`, `test_new_session_replaces_old` | `ST-LGN01-002-BE-05`, `ST-LGN01-002-BE-13`, `ST-LGN01-002-BE-16` (test pack) |
| {blue}AC-US-LGN01-002-06{/blue} | AC-SEC-LGN-01-12 | {blue}Given the page to return to after sign-in, when it points outside the console or to a page the role may not open, then it is ignored and the landing page of the role is used.{/blue} | TC-LGN01-002-S04 (S) | `test_ac_sec_lgn_01_12` in `backend/tests/security/test_sign_in_controls.py`; also: `test_return_to_outside_console_ignored` | `ST-LGN01-002-BE-06`, `ST-LGN01-002-BE-07`, `ST-LGN01-002-BE-16` (test pack) |
| AC-US-LGN01-002-07 | AC-SEC-LGN-01-13 | Given a code that is not six digits or a very long return page, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-LGN01-002-S05 (S) | `test_ac_sec_lgn_01_13` in `backend/tests/security/test_sign_in_controls.py`; also: `test_bad_code_400` | `ST-LGN01-002-BE-01`, `ST-LGN01-002-BE-02`, `ST-LGN01-002-BE-16` (test pack) |

The test-pack card of this story is `ST-LGN01-002-BE-16`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `RateLimitService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-001: `ST-LGN01-001-BE-05`, `ST-LGN01-001-BE-08`, `ST-LGN01-001-BE-12` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-003: `ST-LGN01-003-BE-01` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-002-BE-16` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-002-BE-10` | Unit test of the card; TC-LGN01-002-J01 | admin_session_model.py |
| 2 | `ST-LGN01-002-BE-12` | Unit test of the card; TC-LGN01-002-J01 | mfa_factor_model.py |
| 3 | `ST-LGN01-002-BE-08` | Unit test of the card; TC-LGN01-002-J02 | invalid_code_exception.py |
| 4 | `ST-LGN01-002-BE-09` | Unit test of the card; TC-LGN01-002-J01 | AdminSessionRepository.create ... |
| 5 | `ST-LGN01-002-BE-11` | Unit test of the card; TC-LGN01-002-J01 | MfaFactorRepository.get_active ... |
| 6 | `ST-LGN01-002-BE-07` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-S04 | ConsoleRoutes.landing_for ... |
| 7 | `ST-LGN01-002-BE-13` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-S03 | AuthCookieUtil.set_step_one ... |
| 8 | `ST-LGN01-002-BE-06` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-S04 | ReturnPathPolicy.choose_redirect ... |
| 9 | `ST-LGN01-002-BE-02` | Unit test of the card; TC-LGN01-002-S05 | CodeRequestSchema.validate_code ... |
| 10 | `ST-LGN01-002-BE-03` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-J02, TC-LGN01-002-S01 | CodeStepService.verify_and_sign_in ... |
| 11 | `ST-LGN01-002-BE-04` | Unit test of the card; TC-LGN01-002-S02 | AcceptedCodeService.was_used ... |
| 12 | `ST-LGN01-002-BE-05` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-S03 | SessionIssueService.issue_session |
| 13 | `ST-LGN01-002-BE-15` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-J02 | MfaService.verify_code |
| 14 | `ST-LGN01-002-BE-14` | Unit test of the card; TC-LGN01-002-J01 | AuthPresenter.present_signed_in |
| 15 | `ST-LGN01-002-BE-01` | Unit test of the card; TC-LGN01-002-J01, TC-LGN01-002-S01, TC-LGN01-002-S05 | auth_router.submit_code |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-002-BE-01 auth_router.submit_code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/auth/auth_router.py` : Extend (same file) |
| Classes and methods | auth_router: submit_code |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-002-BE-02 (CodeRequestSchema); ST-LGN01-002-BE-03 (CodeStepService); ST-LGN01-002-BE-04 (AcceptedCodeService); ST-LGN01-002-BE-05 (SessionIssueService); ST-LGN01-002-BE-14 (AuthPresenter); ST-LGN01-002-BE-15 (MfaService) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_auth_router.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S01, TC-LGN01-002-S05; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-02 CodeRequestSchema.validate_code ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/auth/code_request_schema.py` : New |
| Classes and methods | CodeRequestSchema: validate_code, validate_return_to (exactly six digits; return_to at most 200 characters) |
| What to do | Write the request schema with the validators named. Check type, length and format; the refusal names the field and uses the standard error. Markup and quote characters stay plain text. One schema per file.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>2. Check the code is six digits and the return page has a sane type and length (control step for AC-SEC-LGN-01-13).<br>Rules from the LLD: exactly six digits; return_to at most 200 characters. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_code_request_schema.py` (G7); test cases it helps pass: TC-LGN01-002-S05; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| OWASP | A03 · AC-SEC-LGN-01-13 · The code is exactly six digits and the return page has a sane type and length |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S05 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-03 CodeStepService.verify_and_sign_in ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/accounts/services/code_step_service.py` : New |
| Classes and methods | CodeStepService: verify_and_sign_in, fail_code |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'), all of them:<br>1. Limit the call; check the step-1 value is present, open and unused, then mark it used; otherwise 401 UNAUTHORIZED.<br>2. Check the code is six digits and the return page has a sane type and length (control step for AC-SEC-LGN-01-13).<br>3. If the account is locked, refuse with the locked answer even for the right code.<br>4. Refuse a code accepted once already, then verify with one step of tolerance; a wrong code adds one to the shared counter and answers with attempts left (control step for AC-SEC-LGN-01-05).<br>5. On success remember the code, make a new session (any earlier one ends) and set the cookies (control step for AC-SEC-LGN-01-08).<br>6. Read the role from the account; the return page is accepted only if the role may open it (control step for AC-SEC-LGN-01-12).<br>7. Write the audit entry and answer with role and `redirect_to`. |
| Depends on | ST-LGN01-001-BE-12 (Reuse RateLimitService (EPIC-SEC-01)); ST-LGN01-001-BE-05 (StepOneTokenService); ST-LGN01-002-BE-02 (CodeRequestSchema); ST-LGN01-001-BE-08 (AdminUserRepository); ST-LGN01-002-BE-04 (AcceptedCodeService); ST-LGN01-002-BE-15 (MfaService); ST-LGN01-003-BE-01 (FailedAttemptService); ST-LGN01-002-BE-05 (SessionIssueService); ST-LGN01-002-BE-13 (AuthCookieUtil); ST-LGN01-002-BE-06 (ReturnPathPolicy); ST-LGN01-002-BE-07 (ConsoleRoutes); ST-LGN01-006-BE-01 (AuthAuditService); ST-LGN01-002-BE-14 (AuthPresenter); ST-LGN01-002-BE-08 (invalid_code_exception.py); ST-LGN01-002-BE-09 (AdminSessionRepository); ST-LGN01-002-BE-10 (admin_session_model.py); ST-LGN01-002-BE-11 (MfaFactorRepository); ST-LGN01-002-BE-12 (mfa_factor_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_code_step_service.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-J02, TC-LGN01-002-P02, TC-LGN01-002-S01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| OWASP | A07 · AC-SEC-LGN-01-04 · A session is issued only after the right code, for both administrator roles, at every sign-in |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S01 of `AC-SEC-LGN-01-04` passes, and `@owasp A07 AC-SEC-LGN-01-04` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-04 AcceptedCodeService.was_used ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/accepted_code_service.py` : New |
| Classes and methods | AcceptedCodeService: was_used, remember (cache entry that lives as long as the time window; a code works once) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>4. Refuse a code accepted once already, then verify with one step of tolerance; a wrong code adds one to the shared counter and answers with attempts left (control step for AC-SEC-LGN-01-05).<br>5. On success remember the code, make a new session (any earlier one ends) and set the cookies (control step for AC-SEC-LGN-01-08).<br>Rules from the LLD: cache entry that lives as long as the time window; a code works once. |
| Depends on | ST-LGN01-002-BE-08 (invalid_code_exception.py); ST-LGN01-002-BE-09 (AdminSessionRepository); ST-LGN01-002-BE-10 (admin_session_model.py); ST-LGN01-002-BE-11 (MfaFactorRepository); ST-LGN01-002-BE-12 (mfa_factor_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_accepted_code_service.py` (G7); test cases it helps pass: TC-LGN01-002-S02; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| OWASP | A07 · AC-SEC-LGN-01-05 · A code already accepted once is refused again within its time window |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S02 of `AC-SEC-LGN-01-05` passes, and `@owasp A07 AC-SEC-LGN-01-05` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-05 SessionIssueService.issue_session

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/session_issue_service.py` : New<br>**Register DR-15:** The session is opaque and server-side: no signed token, no JWT_SECRET. LLD does not say it. |
| Classes and methods | SessionIssueService: issue_session (the only door that makes a session; a later single sign-on route would call it too (TBD-LGN01-16)) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>5. On success remember the code, make a new session (any earlier one ends) and set the cookies (control step for AC-SEC-LGN-01-08).<br>Rules from the LLD: the only door that makes a session; a later single sign-on route would call it too (TBD-LGN01-16). |
| Depends on | ST-LGN01-002-BE-08 (invalid_code_exception.py); ST-LGN01-002-BE-09 (AdminSessionRepository); ST-LGN01-002-BE-10 (admin_session_model.py); ST-LGN01-002-BE-11 (MfaFactorRepository); ST-LGN01-002-BE-12 (mfa_factor_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_session_issue_service.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S03; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| OWASP | A07 · AC-SEC-LGN-01-08 · A new session value replaces any earlier one; the cookie is HTTP-only, secure and same-site |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S03 of `AC-SEC-LGN-01-08` passes, and `@owasp A07 AC-SEC-LGN-01-08` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: making the new session and ending the earlier one are one unit; a forced failure of the second write leaves the earlier session valid and issues no cookie (supporting test beside test_new_session_replaces_old). Not applicable: date rule, path identifier, form. |

### ST-LGN01-002-BE-06 ReturnPathPolicy.choose_redirect ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/return_path_policy.py` : New |
| Classes and methods | ReturnPathPolicy: choose_redirect, is_console_path (landing page of the role unless return_to is a console page the role may open) |
| What to do | Write the policy method(s) named as small pure functions over the inputs given; no database call.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>6. Read the role from the account; the return page is accepted only if the role may open it (control step for AC-SEC-LGN-01-12).<br>Rules from the LLD: landing page of the role unless return_to is a console page the role may open. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/policies/test_return_path_policy.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S04; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| OWASP | A01 · AC-SEC-LGN-01-12 · The page to return to is used only if it is a console page the role may open; otherwise the landing page of the role |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S04 of `AC-SEC-LGN-01-12` passes, and `@owasp A01 AC-SEC-LGN-01-12` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-07 ConsoleRoutes.landing_for ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/console_routes.py` : New |
| Classes and methods | ConsoleRoutes: landing_for, pages_for (a test compares it with the front-end address map) |
| What to do | Write the settings class(es) named. Values are read from the environment; an out-of-range value stops the start.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>6. Read the role from the account; the return page is accepted only if the role may open it (control step for AC-SEC-LGN-01-12).<br>Rules from the LLD: a test compares it with the front-end address map. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/config/test_console_routes.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S04; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-08 invalid_code_exception.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/errors/invalid_code_exception.py` : New |
| Classes and methods | InvalidCodeException (401 INVALID_CODE (Suggested)) |
| What to do | Write the exception class named, carrying its HTTP status and reason code. It holds one plain message and no internal detail.<br>Rules from the LLD: 401 INVALID_CODE (Suggested). |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/errors/test_invalid_code_exception.py` (G7); test cases it helps pass: TC-LGN01-002-J02, TC-LGN01-002-P02; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-09 AdminSessionRepository.create ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/admin_session/` : New (folder with contract.py, database.py, __init__.py) (named in structure) |
| Classes and methods | AdminSessionRepository: create, end_all_for_user, find_by_refresh_hash, rotate_refresh, mark_ended, touch_last_action (contract.py, database.py, __init__.py) |
| What to do | Write the repository folder (contract.py, database.py, __init__.py) with the methods named. Bound parameters only; no string-built queries. The contract file holds the interface, database.py the SQL.<br>Rules from the LLD: contract.py, database.py, __init__.py. |
| Depends on | ST-LGN01-002-BE-10 (admin_session_model.py); ST-LGN01-002-BE-12 (mfa_factor_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/repositories/admin_session/test_admin_session.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-09 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-10 admin_session_model.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/admin_session_model.py` : New (table from Annex C)<br>**Register DR-11:** Table admin_sessions comes from migration 0001 (EPIC-SEC-01), the session is opaque and server-side (DR-15). LLD says revision lgn01_auth_tables. |
| Classes and methods | AdminSessionModel |
| What to do | Write the model class for the table named. Map every column the LLD notes; a secret or hash column holds only the hashed or encrypted value. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/models/test_admin_session_model.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-10 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-11 MfaFactorRepository.get_active ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/repositories/mfa_factor/` : New (folder with contract.py, database.py, __init__.py) |
| Classes and methods | MfaFactorRepository: get_active, replace_factor (contract.py, database.py, __init__.py) |
| What to do | Write the repository folder (contract.py, database.py, __init__.py) with the methods named. Bound parameters only; no string-built queries. The contract file holds the interface, database.py the SQL.<br>Rules from the LLD: contract.py, database.py, __init__.py. |
| Depends on | ST-LGN01-002-BE-10 (admin_session_model.py); ST-LGN01-002-BE-12 (mfa_factor_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/repositories/mfa_factor/test_mfa_factor.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-11 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-12 mfa_factor_model.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/mfa_factor_model.py` : New (table from Annex C)<br>**Register DR-11:** Table mfa_factors comes from migration 0001 (EPIC-SEC-01). LLD says revision lgn01_auth_tables. |
| Classes and methods | MfaFactorModel (secret column is encrypted text) |
| What to do | Write the model class for the table named. Map every column the LLD notes; a secret or hash column holds only the hashed or encrypted value.<br>Rules from the LLD: secret column is encrypted text. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/models/test_mfa_factor_model.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-12 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-13 AuthCookieUtil.set_step_one ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/utils/auth_cookie_util.py` : New |
| Classes and methods | AuthCookieUtil: set_step_one, set_session, set_flow, clear_session (HTTP-only, secure, same-site; attributes read from settings) |
| What to do | Write the helper method(s) named as small pure functions.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>5. On success remember the code, make a new session (any earlier one ends) and set the cookies (control step for AC-SEC-LGN-01-08).<br>Rules from the LLD: HTTP-only, secure, same-site; attributes read from settings. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/utils/test_auth_cookie_util.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S03; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-14 AuthPresenter.present_signed_in

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/auth/auth_presenter.py` : Extend (same file) |
| Classes and methods | AuthPresenter: present_signed_in |
| What to do | Write the presenter method(s) named. They shape the answer only; no rule and no database call. Never put a password, a code, a link value or a secret in a body.<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>7. Write the audit entry and answer with role and `redirect_to`. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/presenters/auth/test_auth_presenter.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-15 MfaService.verify_code

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/mfa_service.py` : New (LLD: EPIC-SEC-01) - call and test)<br>**Register DR-05:** MfaService is owned and built here (flow class); the six-digit rule helpers come from EPIC-SEC-01. LLD says Reuse (EPIC-SEC-01). |
| Classes and methods | MfaService: verify_code (one time step either side; method name Suggested) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Build it in this epic (see Register note in Files).<br>Your part of the steps (LLD S1, 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)'):<br>4. Refuse a code accepted once already, then verify with one step of tolerance; a wrong code adds one to the shared counter and answers with attempts left (control step for AC-SEC-LGN-01-05).<br>Rules from the LLD: one time step either side; method name Suggested. |
| Depends on | ST-LGN01-002-BE-08 (invalid_code_exception.py); ST-LGN01-002-BE-09 (AdminSessionRepository); ST-LGN01-002-BE-10 (admin_session_model.py); ST-LGN01-002-BE-11 (MfaFactorRepository); ST-LGN01-002-BE-12 (mfa_factor_model.py) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_mfa_service.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-J02, TC-LGN01-002-P02; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: CodeStepService.verify_and_sign_in (US-LGN01-002)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-002-BE-16 test_code_step_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_code_step_api.py` : New |
| Classes and methods | test_right_code_issues_session, test_wrong_code_own_message, test_no_step_one_401, test_used_code_refused, test_locked_refused_with_right_code, test_new_session_replaces_old, test_return_to_outside_console_ignored, test_cookie_flags, test_bad_code_400 |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_right_code_issues_session`; `test_wrong_code_own_message`; `test_no_step_one_401`; `test_used_code_refused`; `test_locked_refused_with_right_code`; `test_new_session_replaces_old`; `test_return_to_outside_console_ignored`; `test_cookie_flags`; `test_bad_code_400`.<br>Security tests: S01 (`test_ac_sec_lgn_01_04`), S02 (`test_ac_sec_lgn_01_05`), S03 (`test_ac_sec_lgn_01_08`), S04 (`test_ac_sec_lgn_01_12`), S05 (`test_ac_sec_lgn_01_13`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_code_step_api.py`: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-J02, TC-LGN01-002-P02, TC-LGN01-002-S01, TC-LGN01-002-S02, TC-LGN01-002-S03, TC-LGN01-002-S04, TC-LGN01-002-S05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, file table row ST-LGN01-002-BE-16 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-002-BE-01` | AC-LGN-01-01, AC-SEC-LGN-01-04, AC-SEC-LGN-01-13 | TC-LGN01-002-J01, TC-LGN01-002-S01, TC-LGN01-002-S05 | `backend/apps/admin_api/routers/auth/auth_router.py` | LLD S1 |
| `ST-LGN01-002-BE-02` | AC-SEC-LGN-01-13 | TC-LGN01-002-S05 | `backend/apps/admin_api/schemas/auth/code_request_schema.py` | LLD S1 |
| `ST-LGN01-002-BE-03` | AC-LGN-01-01, AC-LGN-01-05, AC-SEC-LGN-01-04 | TC-LGN01-002-J01, TC-LGN01-002-J02, TC-LGN01-002-S01 | `backend/libs/accounts/services/code_step_service.py` | LLD S1 |
| `ST-LGN01-002-BE-04` | AC-SEC-LGN-01-05 | TC-LGN01-002-S02 | `backend/libs/accounts/services/accepted_code_service.py` | LLD S1 |
| `ST-LGN01-002-BE-05` | AC-LGN-01-01, AC-SEC-LGN-01-08 | TC-LGN01-002-J01, TC-LGN01-002-S03 | `backend/libs/accounts/services/session_issue_service.py` | LLD S1 |
| `ST-LGN01-002-BE-06` | AC-LGN-01-01, AC-SEC-LGN-01-12 | TC-LGN01-002-J01, TC-LGN01-002-S04 | `backend/libs/accounts/policies/return_path_policy.py` | LLD S1 |
| `ST-LGN01-002-BE-07` | AC-LGN-01-01, AC-SEC-LGN-01-12 | TC-LGN01-002-J01, TC-LGN01-002-S04 | `backend/config/console_routes.py` | LLD S1 |
| `ST-LGN01-002-BE-08` | AC-LGN-01-05 | TC-LGN01-002-J02 | `backend/libs/accounts/errors/invalid_code_exception.py` | LLD S1 |
| `ST-LGN01-002-BE-09` | AC-LGN-01-01 | TC-LGN01-002-J01 | `backend/libs/accounts/repositories/admin_session/` | LLD S1 |
| `ST-LGN01-002-BE-10` | AC-LGN-01-01 | TC-LGN01-002-J01 | `backend/libs/accounts/models/admin_session_model.py` | LLD S1 |
| `ST-LGN01-002-BE-11` | AC-LGN-01-01 | TC-LGN01-002-J01 | `backend/libs/accounts/repositories/mfa_factor/` | LLD S1 |
| `ST-LGN01-002-BE-12` | AC-LGN-01-01 | TC-LGN01-002-J01 | `backend/libs/accounts/models/mfa_factor_model.py` | LLD S1 |
| `ST-LGN01-002-BE-13` | AC-LGN-01-01, AC-SEC-LGN-01-08 | TC-LGN01-002-J01, TC-LGN01-002-S03 | `backend/apps/admin_api/utils/auth_cookie_util.py` | LLD S1 |
| `ST-LGN01-002-BE-14` | AC-LGN-01-01 | TC-LGN01-002-J01 | `backend/apps/admin_api/presenters/auth/auth_presenter.py` | LLD S1 |
| `ST-LGN01-002-BE-15` | AC-LGN-01-01, AC-LGN-01-05 | TC-LGN01-002-J01, TC-LGN01-002-J02 | `backend/libs/accounts/services/mfa_service.py` | LLD S1 |
| `ST-LGN01-002-BE-16` | all | all | `backend/tests/api/test_code_step_api.py` | LLD S1 |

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
| 1 | TBD-LGN01-03: Single submit or two calls; Back behaviour | {blue}Two calls as in Annex D; Back drops the step-1 value{/blue} | Open |
| 2 | TBD-LGN01-16: Single sign-on (Q-IAM-01) | {blue}Not built; `SessionIssueService.issue_session` is the one door{/blue} | Open |
| 3 | DR-15: second factor is required for all four console roles (setting, on by default). LLD says both administrator roles in places. | {blue}All four roles; the setting is in AuthSettings (ST-LGN01-005-BE-01){/blue} | Open |
| 4 | DR-05: MfaService is built here. | {blue}As the register states{/blue} | Open |
| 5 | `ST-LGN01-002-BE-05`: register DR-15 applied; does not say it. | {blue}Card follows the register{/blue} | Decided by register |
| 6 | `ST-LGN01-002-BE-10`: register DR-11 applied; says revision lgn01_auth_tables. | {blue}Card follows the register{/blue} | Decided by register |
| 7 | `ST-LGN01-002-BE-12`: register DR-11 applied; says revision lgn01_auth_tables. | {blue}Card follows the register{/blue} | Decided by register |
| 8 | `ST-LGN01-002-BE-15`: register DR-05 applied; says Reuse (EPIC-SEC-01). | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
