# Test cases - EPIC-LGN-01 User Stories · EPIC-LGN-01 Administrator sign-in and recovery (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 23 |
| Acceptance criteria | 69 |
| Criteria with at least one proposed case | 69 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 303 |
| of which not tied to one criterion | 1 |
| of which proposed validation cases | 17 |
| Functional cases added by S21: error and edge | 106 |
| Functional cases added by S21: contract | 11 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 2, abuse 7, sweep 0, status matrix 54 | 63 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-LGN01-001 - Administrator's username and password are checked (step 1)

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-001-01 (AC-LGN-01-03) | Given a wrong username or a wrong password, when C-LGN01-01 is called, then the answer is one message ('The username or password is not right') that does not say which was wrong, together with the attempts left before the lock (decision L-D2). | TC-LGN01-001-J01 (unit), TC-LGN01-001-P01 (API) | Proposed |
| AC-US-LGN01-001-02 (AC-SEC-LGN-01-02) | Given a username that does not exist and a username that exists with a wrong password, when each is submitted, then the text, the HTTP status and the shape of the answer are the same, and the attempts-left figure does not reveal whether the account exists. | TC-LGN01-001-S01 (security) | Proposed |
| AC-US-LGN01-001-03 (AC-SEC-LGN-01-03) | Given repeated sign-in requests from one source, when the limit is passed, then further requests are limited with the standard error, and the answer does not say whether the account exists. | TC-LGN01-001-S02 (security) | Proposed |
| AC-US-LGN01-001-04 (AC-SEC-LGN-01-13) | Given a username or password with a wrong type, length or format (for example a very long text), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved; markup or quote characters stay plain text. | TC-LGN01-001-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-001-V01 | username: 1 to 254 characters, plain text -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-LGN01-001-V02 | password: 1 to 128 characters -> 400 VALIDATION_FAILED naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-001-P02 | alternative flow | API | Unknown username: the same answer as a wrong password; the attempts-left figure is a stand-in that does not reveal that the account does not exist. |
| TC-LGN01-001-P03 | alternative flow | API | Account already locked: the same generic reply as a wrong password, status 401 (DR-15; see US-LGN01-003). |
| TC-LGN01-001-P04 | alternative flow | API | Rate limit passed: 429 with the standard error. |
| TC-LGN01-001-P05 | alternative flow | API | Session store or a check fails: refused with the standard error, never allowed (US-LGN01-013). |
| TC-LGN01-001-P06 | alternative flow | API | A call arrives after the person chose to leave the page: harmless, the step-1 value expires unused. |
| TC-LGN01-001-P07 | named error | API | InvalidCredentialsException: Wrong pair -> 401 with attempts_left |
| TC-LGN01-001-P08 | named error | API | AccountLockedException (internal signal): Locked -> Translated to the generic 401 invalid-credentials reply |
| TC-LGN01-001-P09 | named error | API | RateLimited: Limit passed -> 429 standard error |
| TC-LGN01-001-C01 | contract | contract | C-LGN01-01: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-002 - Administrator's six-digit code is checked and the session is issued (step 2)

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-002-01 (AC-LGN-01-01) | Given an administrator with an account and a registered authenticator app, when the right password and then the right six-digit code are sent, then a session is issued and the answer carries the menu of the role (platform roles the platform menu, tenant roles the tenant menu); the role comes from the account, never from anything typed. | TC-LGN01-002-J01 (unit), TC-LGN01-002-P01 (API) | Proposed |
| AC-US-LGN01-002-02 (AC-LGN-01-05) | Given step 2, when the code is wrong, then the answer is 'That code is not right' with the attempts left, and it does not say whether the password was right (decision L-D2). | TC-LGN01-002-J02 (unit), TC-LGN01-002-P02 (API) | Proposed |
| AC-US-LGN01-002-03 (AC-SEC-LGN-01-04) | Given a person who has passed step 1 only, when they call any protected page or route, then it is refused: a session is issued only after the correct code, for both administrator roles, at every sign-in. | TC-LGN01-002-S01 (security) | Proposed |
| AC-US-LGN01-002-04 (AC-SEC-LGN-01-05) | Given a six-digit code that was already accepted once, when it is sent again within its time window, then it is refused. | TC-LGN01-002-S02 (security) | Proposed |
| AC-US-LGN01-002-05 (AC-SEC-LGN-01-08) | Given a successful sign-in, when the session is issued, then a new session value is used and any earlier one is invalid; the cookie cannot be read by page scripts, is sent only over secure transport and is not sent on cross-site requests. | TC-LGN01-002-S03 (security) | Proposed |
| AC-US-LGN01-002-06 (AC-SEC-LGN-01-12) | Given the page to return to after sign-in, when it points outside the console or to a page the role may not open, then it is ignored and the landing page of the role is used. | TC-LGN01-002-S04 (security) | Proposed |
| AC-US-LGN01-002-07 (AC-SEC-LGN-01-13) | Given a code that is not six digits or a very long return page, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-LGN01-002-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-002-V01 | code: exactly six digits -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-LGN01-002-V02 | return_to: console path of the role, at most 200 characters -> Ignored (landing page used) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-002-P03 | alternative flow | API | No step-1 value, expired or used: refused as unauthorised; the person starts again at step 1. |
| TC-LGN01-002-P04 | alternative flow | API | Account locked meanwhile: refused with the same generic invalid-credentials reply (401) even with the right code (US-LGN01-003). |
| TC-LGN01-002-P05 | alternative flow | API | Phone clock slightly wrong: the code is refused with the wrong-code message and the counter goes up. |
| TC-LGN01-002-P06 | alternative flow | API | return_to points outside the console or at a page the role may not open: ignored; the landing page of the role is used. |
| TC-LGN01-002-P07 | alternative flow | API | A call arrives after the person chose to end the session: the step-1 value is gone, so nothing happens. |
| TC-LGN01-002-P08 | named error | API | InvalidCodeException: Wrong or reused code -> 401 with attempts_left |
| TC-LGN01-002-P09 | named error | API | Unauthorized: No step-1 value -> 401 |
| TC-LGN01-002-P10 | named error | API | AccountLockedException (internal signal): Locked -> Translated to the generic 401 invalid-credentials reply |
| TC-LGN01-002-C01 | contract | contract | C-LGN01-02: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-003 - Account is locked after five wrong attempts and unlocked only by an administrator

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-003-01 (AC-LGN-01-06) | Given an account with four wrong attempts, when the fifth wrong attempt is made, the account is locked and the reply is the same generic 'The username or password is not right' reply as for a wrong password (status 401, no sign that the account is locked); the account stays locked until an administrator unlocks it (no waiting time), and the owner is told by a mailed recovery notice. | TC-LGN01-003-J01 (unit), TC-LGN01-003-P01 (API) | Proposed |
| AC-US-LGN01-003-02 (AC-LGN-01-07) | Given a locked account, when the owner sends the right password and the right code, sign-in is refused with the same generic 'The username or password is not right' reply as for a wrong password (status 401) and no session is issued. | TC-LGN01-003-J02 (unit), TC-LGN01-003-P02 (API) | Proposed |
| AC-US-LGN01-003-03 (AC-LGN-01-08) | Given a locked account, when the named administrator unlocks it through C-LGN01-03, then the owner signs in again with the same password and second factor, and the count of wrong attempts starts again at zero. | TC-LGN01-003-J03 (unit), TC-LGN01-003-P03 (API) | Proposed |
| AC-US-LGN01-003-04 (AC-SEC-LGN-01-01) | Given a user with four wrong attempts (passwords and codes count together), when a fifth is tried, then the account is locked until an administrator unlocks it, a correct password and code are refused while it is locked, and the lock is written to the audit log. | TC-LGN01-003-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-003-P04 | alternative flow | API | The owner has a page open when the lock happens: the next request is refused and sign-in is needed. |
| TC-LGN01-003-P05 | alternative flow | API | Two unlock calls arrive: the second changes nothing. |
| TC-LGN01-003-P06 | alternative flow | API | A caller who is not the named approver (another tenant's Administrator, View-only Support, Tenant Viewer): refused and logged. |
| TC-LGN01-003-P07 | alternative flow | API | The only Super Administrator is locked: nobody can unlock; documented command-line recovery (Appendix B point 8, TBD-LGN01-08). |
| TC-LGN01-003-P08 | alternative flow | API | A successful sign-in sets the counter to zero (Appendix B point 2, suggested). |
| TC-LGN01-003-P09 | named error | API | AccountLockedException (internal signal): Locked -> Translated to the generic 401 reply; never shown as a locked answer |
| TC-LGN01-003-P10 | named error | API | Forbidden: Caller is not the named approver -> 403 and an audit entry |
| TC-LGN01-003-C01 | contract | contract | C-LGN01-03: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-004 - Session is refreshed, ended after idle time and ended at sign-out

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-004-01 (AC-LGN-01-10) | Given a signed-in administrator who does nothing for the idle limit, when they next act, then the server refuses the request as an ended session and states the idle time, so that the page shows 'Your session ended' and signing in again returns them to the page they were on (decision L-D5). | TC-LGN01-004-J01 (unit), TC-LGN01-004-P01 (API) | Proposed |
| AC-US-LGN01-004-02 (AC-SEC-LGN-01-09) | Given an idle session or a signed-out session, when a request arrives after the idle limit or after sign-out, then it is refused on the server; refresh values are replaced on every use. | TC-LGN01-004-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-004-P02 | alternative flow | API | The refresh value is used twice: the second use is refused and the session ends (value replaced on every use). |
| TC-LGN01-004-P03 | alternative flow | API | The account was locked, the user removed or the tenant offboarded meanwhile: refused on the next request (Appendix B point 20). |
| TC-LGN01-004-P04 | alternative flow | API | A call arrives after the person chose to sign out: refused, nothing resurrects the session. |
| TC-LGN01-004-P05 | alternative flow | API | The session store is down: refused with the standard error, never allowed. |
| TC-LGN01-004-P06 | named error | API | Unauthorized: Idle, signed out, replaced -> 401 with idle_minutes when idle |
| TC-LGN01-004-P07 | named error | API | Forbidden: User removed or tenant offboarded -> 403 |
| TC-LGN01-004-C01 | contract | contract | C-LGN01-04: request and response shape (fields, types, status codes); extra fields refused |
| TC-LGN01-004-C02 | contract | contract | C-LGN01-05: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-005 - Platform owner changes the lock limit and the idle limit without a code change

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-005-01 (AC-LGN-01-11) | Given the idle limit (15 minutes, decision T-D2) and the lock limit (5), when the platform owner changes either setting without a code change, then the new value applies to the next session or the next sign-in. | TC-LGN01-005-J01 (unit), TC-LGN01-005-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-005-P02 | alternative flow | API | A value outside a sane range (for example zero): refused at start-up with a clear message. |
| TC-LGN01-005-P03 | alternative flow | API | A session already open keeps its idle period until its next refresh. |

## US-LGN01-006 - Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-006-01 (AC-SEC-LGN-01-16) | Given a sign-in success or failure, a lock, an unlock, a reset request, an approval, a password set or a second-factor registration, when it happens, then an entry with who, what, when and result is written; the entry never holds a password or code; a past entry cannot be changed unseen. | TC-LGN01-006-S01 (security) | Proposed |
| AC-US-LGN01-006-02 (AC-SEC-LGN-01-17) | Given failed sign-ins above a threshold in a short time, when it is passed, then an alert goes to the named operations owner. The threshold is a suggestion. | TC-LGN01-006-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-006-P01 | alternative flow | API | The audit write fails: the request is refused with the standard error rather than allowed unlogged (suggested; confirm with EPIC-SEC-01). |
| TC-LGN01-006-P02 | alternative flow | API | Sign-in events of platform users are not readable in the tenant Audit Log Viewer (EPIC-TEN-07). |

## US-LGN01-007 - Invitation and reset links are created, checked and used once

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-007-01 (AC-LGN-01-14) | Given an invitation link that is used, expired or replaced by a newer one, when it is opened, then a plain message says the link is no longer valid and to ask an administrator to send it again; nothing is changed. The wording is not drawn yet. | TC-LGN01-007-J01 (unit), TC-LGN01-007-P01 (API) | Proposed |
| AC-US-LGN01-007-02 (AC-LGN-01-19) | Given the approved reset link, when it is used once or after its validity (suggested 7 days, same as the invitation), then it no longer works. | TC-LGN01-007-J02 (unit), TC-LGN01-007-P02 (API) | Proposed |
| AC-US-LGN01-007-03 (AC-SEC-LGN-01-07) | Given an invitation or reset link, when it is created, then it is one-time, cannot be guessed, expires after its validity, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing. | TC-LGN01-007-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-007-V01 | token: string, fixed length range -> 400 VALIDATION_FAILED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-007-P03 | alternative flow | API | Link used, expired (7 days) or cancelled: the plain message and no change. |
| TC-LGN01-007-P04 | alternative flow | API | Two reset requests for the same user: only the newest approved link works. |
| TC-LGN01-007-P05 | alternative flow | API | Someone guesses values: rate-limited, all refused the same way. |
| TC-LGN01-007-P06 | alternative flow | API | A person is removed or the tenant offboarded: the link is refused. |
| TC-LGN01-007-P07 | named error | API | LinkInvalidException: Used, expired, cancelled -> 410 plain message, nothing changed |
| TC-LGN01-007-C01 | contract | contract | C-LGN01-06: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-008 - Person sets a new password from an invitation or an approved reset

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-008-01 (AC-LGN-01-13) | Given an invited person with a valid one-time link (valid 7 days, decision T-D8), when the new password and the repeat are sent, then the server accepts only a password of at least 12 characters with a letter and a digit that is the same in both fields, and then the next step is second-factor set-up. | TC-LGN01-008-J01 (unit), TC-LGN01-008-P01 (API) | Proposed |
| AC-US-LGN01-008-02 (AC-LGN-01-18) | Given an approved reset, when the person sets a new password through the one-time link and, if the second factor was reset, registers the app again before they are signed in, then the earlier password and app no longer work. | TC-LGN01-008-J02 (unit), TC-LGN01-008-P02 (API) | Proposed |
| AC-US-LGN01-008-03 (AC-SEC-LGN-01-06) | Given a new password that is shorter than 12 characters, lacks a letter or a digit, repeats one of the last five, or is on the list of common passwords, when it is set, then it is refused with the rule stated and the old password stays. | TC-LGN01-008-S01 (security) | Proposed |
| AC-US-LGN01-008-04 (AC-SEC-LGN-01-14) | Given a password or link value, when a response, a log line or an address is produced, then the value is not in it; the set-password response tells the browser not to store it. | TC-LGN01-008-S02 (security) | Proposed |
| AC-US-LGN01-008-05 (AC-SEC-LGN-01-13) | Given a password with a wrong type or length (for example a very long text), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-LGN01-008-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-008-V01 | new_password: 12 to 128 characters, a letter and a digit -> 422 PASSWORD_REJECTED stating the rule | Proposed |
| TC-LGN01-008-V02 | repeat_password: equal to new_password -> 422 PASSWORD_REJECTED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-008-P03 | alternative flow | API | Rule broken: refused with the rule stated; the old password stays. |
| TC-LGN01-008-P04 | alternative flow | API | Flow value expired or link used: refused as an invalid link. |
| TC-LGN01-008-P05 | alternative flow | API | Reset of the app as well: the person must register the app again before sign-in (US-LGN01-009). |
| TC-LGN01-008-P06 | alternative flow | API | The password write and the link use-up fail halfway: both are undone (rollback). |
| TC-LGN01-008-P07 | named error | API | PasswordRejectedException: Rule broken -> 422 with the rule |
| TC-LGN01-008-P08 | named error | API | LinkInvalidException: Flow ended -> 410 |
| TC-LGN01-008-C01 | contract | contract | C-LGN01-07: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-009 - Person registers the authenticator app and the first code signs them in

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-009-01 (AC-LGN-01-15) | Given the first-time second-factor set-up, when the person enters the first six-digit code from the app, then only a correct code completes set-up and signs them in; a wrong code keeps them on the page with the wrong-code message. | TC-LGN01-009-J01 (unit), TC-LGN01-009-P01 (API) | Proposed |
| AC-US-LGN01-009-02 (AC-SEC-LGN-01-14) | Given a second-factor secret, when a response, a log line or an address is produced, then the value is not in it; set-up responses tell the browser not to store them; the second-factor secret is shown only on the set-up page. | TC-LGN01-009-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-009-V01 | code: exactly six digits -> 400 VALIDATION_FAILED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-009-P02 | alternative flow | API | Wrong code: the person stays on the page and gets the wrong-code message; the secret is unchanged. |
| TC-LGN01-009-P03 | alternative flow | API | The page is reloaded: the secret is not shown again; set-up starts over (Appendix B point 13, TBD-LGN01-13). |
| TC-LGN01-009-P04 | alternative flow | API | Flow expired: the link-invalid message. |
| TC-LGN01-009-P05 | alternative flow | API | Registration and session issue fail halfway: both are undone. |
| TC-LGN01-009-P06 | named error | API | InvalidCodeException: Wrong first code -> 401 wrong-code message |
| TC-LGN01-009-C01 | contract | contract | C-LGN01-08: request and response shape (fields, types, status codes); extra fields refused |
| TC-LGN01-009-C02 | contract | contract | C-LGN01-09: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-010 - Person asks for an administrator-approved reset of the password or the app

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-010-01 (AC-LGN-01-16) | Given a reset request, when the person sends a username, then a request goes to the approver named by rule L-D3 and the answer says that the approver was asked; the person receives a link only once the request is approved. | TC-LGN01-010-J01 (unit), TC-LGN01-010-P01 (API) | Proposed |
| AC-US-LGN01-010-02 (AC-LGN-01-17) | Given the person cannot use their app, when they ask for the second factor to be registered again, then the request reaches the same administrator-approved route; no text message or recovery code is offered. The wording of that request is not drawn yet. | TC-LGN01-010-J02 (unit), TC-LGN01-010-P02 (API) | Proposed |
| AC-US-LGN01-010-03 (AC-SEC-LGN-01-03) | Given repeated reset requests from one source, when the limit is passed, then further requests are limited with the standard error, and the answer does not say whether the account exists. | TC-LGN01-010-S01 (security) | Proposed |
| AC-US-LGN01-010-04 (AC-SEC-LGN-01-13) | Given a username-for-reset value with a wrong type, length or format, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-LGN01-010-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-010-V01 | username: 1 to 254 characters, plain text -> 400 VALIDATION_FAILED | Proposed |
| TC-LGN01-010-V02 | kind: password, second_factor or both -> 400 VALIDATION_FAILED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-010-P03 | alternative flow | API | Unknown username: the same answer, nothing recorded. |
| TC-LGN01-010-P04 | alternative flow | API | Many requests from one source: limited, same answer. |
| TC-LGN01-010-P05 | alternative flow | API | The person is locked: the request is allowed (a reset does not unlock). |
| TC-LGN01-010-P06 | alternative flow | API | Request for the app only or both: recorded with the kind (Appendix B point 5). |
| TC-LGN01-010-P07 | named error | API | RateLimited: Limit passed -> 429 |
| TC-LGN01-010-C01 | contract | contract | C-LGN01-10: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-011 - Named approver approves a reset and the one-time link is sent

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-011-01 (AC-SEC-LGN-01-10) | Given a reset request, when someone approves it, then only the approver named by rule L-D3 for that user is accepted (same tenant Administrator, Platform Super Administrator, another Super Administrator); any other user, including an Administrator of another tenant, is refused on the server and the refusal is logged. | TC-LGN01-011-S01 (security) | Proposed |
| AC-US-LGN01-011-02 (AC-SEC-LGN-01-11) | Given an approval sent twice (double click or retry), when the second arrives, then it has no second effect and only one link is created. | TC-LGN01-011-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-011-P01 | alternative flow | API | Approval sent twice (double click or retry): no second effect; one link only. |
| TC-LGN01-011-P02 | alternative flow | API | An Administrator of another tenant, a View-only user or a Tenant Viewer calls it: refused on the server and logged. |
| TC-LGN01-011-P03 | alternative flow | API | Mail service slow or down: standard answer, no internal detail; the request stays open. |
| TC-LGN01-011-P04 | alternative flow | API | Request already replaced by a newer one: refused as already decided. |
| TC-LGN01-011-P05 | named error | API | Forbidden: Not the named approver -> 403 and audit entry |
| TC-LGN01-011-P06 | named error | API | AlreadyDecided: Request approved or replaced -> 409 |
| TC-LGN01-011-C01 | contract | contract | C-LGN01-11: request and response shape (fields, types, status codes); extra fields refused |

## US-LGN01-012 - Invitation and reset e-mails go only to the address on the account

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-012-01 (AC-SEC-LGN-01-15) | Given an invitation or reset e-mail, when it is sent, then it goes only to the address held on the account (never to an address typed on the forgot-password page), contains no password or secret, and a slow or failed mail service gives the standard answer without internal detail. | TC-LGN01-012-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-012-P01 | alternative flow | API | The mail relay for on-premise delivery is not contracted (HLD 7.8; Appendix B). |
| TC-LGN01-012-P02 | alternative flow | API | Line breaks in a name or address are removed so no extra header or recipient appears. |

## US-LGN01-013 - Server refuses every protected request without a session, and any check that fails

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-013-01 (AC-SEC-LGN-01-04) | Given a person who has passed step 1 only, when they call any protected page or route, then it is refused: a session is issued only after the correct code, for both administrator roles, at every sign-in. | TC-LGN01-013-S01 (security) | Proposed |
| AC-US-LGN01-013-02 (AC-SEC-LGN-01-19) | Given an error inside a security check (for example the session store is down), when a request is handled, then it is refused with the standard error, never allowed. | TC-LGN01-013-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-013-P01 | alternative flow | API | Cookies of an ended session: refused. |
| TC-LGN01-013-P02 | alternative flow | API | An error inside the guard: refused, never allowed. |

## US-LGN01-014 - First Super Administrator is created by a command, with no default credentials

Type BE | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-014-01 (AC-SEC-LGN-01-18) | Given the production system, when it is inspected, then there are no demo accounts, no demo codes and no default credentials, and the first Super Administrator was created by the command and holds no preset password. | TC-LGN01-014-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-014-P01 | alternative flow | API | The command is run twice for the same e-mail: refused, one account. |
| TC-LGN01-014-P02 | alternative flow | API | Recovery when the only Super Administrator is locked is documented here (Appendix B point 8, TBD-LGN01-08). |

## US-LGN01-015 - Administrator enters username and password on the sign-in page

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#main, LGN-01 · HF-LGN-01-admin-login.html#sign-in-error

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-015-01 (AC-LGN-01-02) | Given the sign-in page, when the username or the password is empty and Continue is pressed, then the page does not go to step 2 and marks the empty field as required. | TC-LGN01-015-E01 (end-to-end), TC-LGN01-015-J01 (unit) | Proposed |
| AC-US-LGN01-015-02 (AC-LGN-01-03) | Given a wrong username or a wrong password, when Continue is pressed, then the page shows one message, 'The username or password is not right', that does not say which one was wrong, together with the attempts left before the lock (decision L-D2). | TC-LGN01-015-E02 (end-to-end), TC-LGN01-015-J02 (unit) | Proposed |
| AC-US-LGN01-015-03 (AC-LGN-01-20) | Given the review page of the mock-up, when the product is built, then the Demo accounts panel and the demo codes do not exist on the sign-in page. | TC-LGN01-015-E03 (end-to-end), TC-LGN01-015-J03 (unit) | Proposed |
| AC-US-LGN01-015-04 (AC-SEC-LGN-01-02) | Given a username that does not exist and a username that exists with a wrong password, when each is submitted, then the page shows the same text and the same layout, and the attempts-left figure does not reveal whether the account exists. | TC-LGN01-015-S01 (security) | Proposed |
| AC-US-LGN01-015-05 (AC-SEC-LGN-01-13) | Given a username or password with markup or quote characters, when it is typed and sent, then the page sends it as plain text, shows a server refusal naming the field, and markup stays plain text everywhere it is shown. | TC-LGN01-015-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-015-V01 | Username: not empty -> Marked required | Proposed |
| TC-LGN01-015-V02 | Password: not empty -> Marked required | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-015-E04 | alternative flow | end-to-end | Rate limit (429): the page shows the standard message and keeps the username. |
| TC-LGN01-015-E05 | alternative flow | end-to-end | Network error: banner; fields keep their values except the password, which is cleared. |
| TC-LGN01-015-E06 | alternative flow | end-to-end | Forgot password? opens the reset request page (US-LGN01-020). |
| TC-LGN01-015-E07 | alternative flow | end-to-end | Markup or quote characters typed in a field stay plain text everywhere they are shown. |
| TC-LGN01-015-E08 | named error | end-to-end | INVALID_CREDENTIALS: Wrong pair -> 'The username or password is not right' with attempts left |
| TC-LGN01-015-E09 | named error | end-to-end | RATE_LIMITED: Too many calls -> Standard message |

## US-LGN01-016 - Administrator enters the six-digit code and signs in

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#code-step

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-016-01 (AC-LGN-01-01) | Given an administrator with a registered app, when they enter the right username and password and then the right six-digit code, then they are signed in and see the menu of their role (platform roles the platform menu, tenant roles the tenant menu). | TC-LGN01-016-E01 (end-to-end), TC-LGN01-016-J01 (unit) | Proposed |
| AC-US-LGN01-016-02 (AC-LGN-01-04) | Given step 2 is shown, when the person looks at it, then it asks for a six-digit code from the authenticator app, offers Sign in, Back and I cannot use my app, and offers no text message and no recovery codes (decision L-D4). | TC-LGN01-016-E02 (end-to-end), TC-LGN01-016-J02 (unit) | Proposed |
| AC-US-LGN01-016-03 (AC-LGN-01-05) | Given step 2, when the code is wrong, then the message 'That code is not right' is shown with the attempts left, and it does not say whether the password was right (decision L-D2). | TC-LGN01-016-E03 (end-to-end), TC-LGN01-016-J03 (unit) | Proposed |
| AC-US-LGN01-016-04 (AC-LGN-01-12) | Given step 2, when the person presses Back, then they return to step 1 and the password must be entered again. | TC-LGN01-016-E04 (end-to-end), TC-LGN01-016-J04 (unit) | Proposed |
| AC-US-LGN01-016-05 (AC-SEC-LGN-01-04) | Given a person who has passed step 1 only, when they open any console page directly, then the page sends them to sign-in because the server refuses the request; the menu of the role is shown only after the correct code. | TC-LGN01-016-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-016-V01 | Six-digit code: exactly six digits -> Field marked; server answer shown | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-016-E05 | alternative flow | end-to-end | Not six digits: the field is marked; the server refuses it anyway. |
| TC-LGN01-016-E06 | alternative flow | end-to-end | The account was locked meanwhile: the same generic wrong-pair message (DR-15); no locked page. |
| TC-LGN01-016-E07 | alternative flow | end-to-end | Step-1 value expired: the page returns to step 1 with a message. |
| TC-LGN01-016-E08 | alternative flow | end-to-end | The page offers no text message and no recovery codes. |
| TC-LGN01-016-E09 | named error | end-to-end | INVALID_CODE: Wrong or reused code -> 'That code is not right' with attempts left |
| TC-LGN01-016-E10 | named error | end-to-end | UNAUTHORIZED: Step 1 not passed or expired -> Back to step 1 |
| TC-LGN01-016-E11 | named error | end-to-end | INVALID_CREDENTIALS: Locked account (same reply as a wrong pair) -> Same message as a wrong code; no locked page |

## US-LGN01-017 - Locked administrator sees who unlocks the account on the recovery notice

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#account-locked

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-017-01 (AC-LGN-01-06) | Given an account with four wrong attempts, when the fifth wrong attempt is made, then the reply is the same generic 'The username or password is not right' reply as for a wrong password (status 401), the account stays locked until an administrator unlocks it (no waiting time), and the owner is told by a mailed recovery notice whose link opens this page. | TC-LGN01-017-E01 (end-to-end), TC-LGN01-017-J01 (unit) | Proposed |
| AC-US-LGN01-017-02 (AC-LGN-01-07) | Given a locked account, when the owner enters the right password and the right code, then sign-in is refused with the same generic 'The username or password is not right' reply as for a wrong password (status 401) and no session is issued. | TC-LGN01-017-E02 (end-to-end), TC-LGN01-017-J02 (unit) | Proposed |
| AC-US-LGN01-017-03 (AC-LGN-01-09) | Given the recovery notice page opened from the mailed link, when it is read, then it names who unlocks: a tenant user is reset by an Administrator of the same tenant, a tenant Administrator by a Platform Super Administrator, a platform user by another Super Administrator (decision L-D3). | TC-LGN01-017-E03 (end-to-end), TC-LGN01-017-J03 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-017-E04 | alternative flow | end-to-end | The right password and code are entered on a locked account at sign-in: the generic wrong-pair reply appears and no session starts; this page is not shown. |
| TC-LGN01-017-E05 | alternative flow | end-to-end | A stranger cannot reach the page from the sign-in form (Appendix B point 4 decided, DR-15; TBD-LGN01-04 kept as the traceable id). |
| TC-LGN01-017-E06 | named error | end-to-end | LINK_INVALID: Mailed link used or expired (name suggested) -> Show the standard link-expired message |

## US-LGN01-018 - Invited person sets a password from the one-time link

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#set-password

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-018-01 (AC-LGN-01-13) | Given an invited person with a valid one-time link (valid 7 days, decision T-D8), when they open it, then the 'Set your password' page asks for a new password and a repeat, accepts only a password of at least 12 characters with a letter and a digit that is the same in both fields, and then continues to second-factor set-up. | TC-LGN01-018-E01 (end-to-end), TC-LGN01-018-J01 (unit) | Proposed |
| AC-US-LGN01-018-02 (AC-LGN-01-14) | Given an invitation link that is used, expired or replaced by a newer one, when it is opened, then a plain message says the link is no longer valid and to ask an administrator to send it again; nothing is changed. The wording is not drawn yet. | TC-LGN01-018-E02 (end-to-end), TC-LGN01-018-J02 (unit) | Proposed |
| AC-US-LGN01-018-03 (AC-LGN-01-18) | Given an approved reset, when the person opens the one-time link, then they set a new password and, if the second factor was reset, register the app again before they are signed in; the earlier password and app no longer work. | TC-LGN01-018-E03 (end-to-end), TC-LGN01-018-J03 (unit) | Proposed |
| AC-US-LGN01-018-04 (AC-SEC-LGN-01-06) | Given a new password that is shorter than 12 characters, lacks a letter or a digit, repeats one of the last five, or is on the list of common passwords, when it is set, then the page shows the rule stated and the old password stays. | TC-LGN01-018-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-018-V01 | New password: 12 to 128 characters, a letter and a digit -> Rule shown | Proposed |
| TC-LGN01-018-V02 | Repeat the new password: same as New password -> Fields marked | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-018-E04 | alternative flow | end-to-end | Passwords differ or break the rule: the rule is shown and the fields are marked. |
| TC-LGN01-018-E05 | alternative flow | end-to-end | Link already used: the same plain message. |
| TC-LGN01-018-E06 | alternative flow | end-to-end | Markup in a password stays plain text. |
| TC-LGN01-018-E07 | named error | end-to-end | LINK_INVALID: Link used, expired or cancelled -> Plain message to ask an administrator again |
| TC-LGN01-018-E08 | named error | end-to-end | PASSWORD_REJECTED: Rule broken -> Rule shown; old password stays |

## US-LGN01-019 - Person registers the authenticator app on the second-factor set-up page

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#first-time-second-factor-set-up

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-019-01 (AC-LGN-01-15) | Given the first-time second-factor set-up page, when the person enters the first six-digit code from the app, then only a correct code completes set-up and signs them in; a wrong code keeps them on the page with the wrong-code message. | TC-LGN01-019-E01 (end-to-end), TC-LGN01-019-J01 (unit) | Proposed |
| AC-US-LGN01-019-02 (AC-SEC-LGN-01-14) | Given a second-factor secret, when the page is shown, then the secret appears only on this set-up page, is not placed in the address or kept by the browser, and is gone after the page is left. | TC-LGN01-019-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-019-V01 | Six-digit code from the app: exactly six digits -> Field marked; server answer shown | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-019-E02 | alternative flow | end-to-end | Page reloaded: a new secret is issued and the old pending one is dropped. |
| TC-LGN01-019-E03 | alternative flow | end-to-end | Flow expired: the link-invalid message. |
| TC-LGN01-019-E04 | alternative flow | end-to-end | The secret is never shown again after the page is left. |
| TC-LGN01-019-E05 | named error | end-to-end | INVALID_CODE: Wrong first code -> Stay on page with the wrong-code message |
| TC-LGN01-019-E06 | named error | end-to-end | LINK_INVALID: Flow ended -> Link-invalid message |

## US-LGN01-020 - Person asks for a password or app reset on the forgot-password page

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#forgot-password

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-020-01 (AC-LGN-01-16) | Given Forgot your password, when the person enters their username and asks for a reset, then a request goes to the approver named by rule L-D3 and the person is told that the approver was asked; the person receives a link only once the request is approved. | TC-LGN01-020-E01 (end-to-end), TC-LGN01-020-J01 (unit) | Proposed |
| AC-US-LGN01-020-02 (AC-LGN-01-17) | Given the person cannot use their app, when they choose I cannot use my app, then they reach the same administrator-approved route and can ask for the second factor to be registered again; no text message or recovery code is offered. The wording of that request is not drawn yet; the page now speaks only of a password. | TC-LGN01-020-E02 (end-to-end), TC-LGN01-020-J02 (unit) | Proposed |
| AC-US-LGN01-020-03 (AC-SEC-LGN-01-03) | Given repeated reset requests from one source, when the limit is passed, then the page shows the standard limit message, and it does not say whether the account exists. | TC-LGN01-020-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-LGN01-020-V01 | Username: not empty -> Marked required | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-020-E03 | alternative flow | end-to-end | Many requests: the standard limit message, without saying whether the account exists. |
| TC-LGN01-020-E04 | alternative flow | end-to-end | Unknown username: the same confirmation as a known one. |
| TC-LGN01-020-E05 | alternative flow | end-to-end | Empty username: the field is marked required. |
| TC-LGN01-020-E06 | alternative flow | end-to-end | A choice for password, app or both is suggested when the wording is drawn (Appendix B point 5). |
| TC-LGN01-020-E07 | named error | end-to-end | RATE_LIMITED: Too many requests -> Standard limit message |

## US-LGN01-021 - Signed-out administrator sees the Session ended page and returns to the same page

Type FE | workflow W13 | screens LGN-01 · HF-LGN-01-admin-login.html#session-expired

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-021-01 (AC-LGN-01-10) | Given a signed-in administrator who does nothing for the idle limit, when they next act, then the 'Your session ended' page is shown with the idle time, and signing in again returns them to the page they were on (decision L-D5). | TC-LGN01-021-E01 (end-to-end), TC-LGN01-021-J01 (unit) | Proposed |
| AC-US-LGN01-021-02 (AC-SEC-LGN-01-12) | Given the page to return to after sign-in, when it points outside the console or to a page the role may not open, then it is ignored and the landing page of the role is used. | TC-LGN01-021-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-LGN01-021-E02 | end-to-end | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-021-E03 | alternative flow | end-to-end | Unsaved input on the page that was open is lost; the page says so (Appendix B point 11, TBD-LGN01-11). |
| TC-LGN01-021-E04 | alternative flow | end-to-end | The return page is outside the console or not allowed to the role: ignored. |
| TC-LGN01-021-E05 | alternative flow | end-to-end | Signing out by choice shows no Session ended page and returns to sign-in. |
| TC-LGN01-021-E06 | alternative flow | end-to-end | A call arrives after the person chose to end the session: refused on the server. |
| TC-LGN01-021-E07 | named error | end-to-end | UNAUTHORIZED: Idle end -> Show Session ended |

## US-LGN01-022 - Both consoles work end to end: invitation, sign-in, lock and unlock, reset and landing pages

Type INT | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-022-01 (AC-LGN-01-01) | Given an administrator with an account and a registered app, when they sign in, then the platform roles see the platform menu and the tenant roles the tenant menu, and the role comes from the account. | TC-LGN01-022-E01 (end-to-end), TC-LGN01-022-P01 (API) | Proposed |
| AC-US-LGN01-022-02 (AC-LGN-01-08) | Given a locked account, when the named administrator unlocks it from PLT-08 or TEN-16, then the owner signs in again with the same password and second factor, and the count starts at zero. | TC-LGN01-022-E02 (end-to-end), TC-LGN01-022-P02 (API) | Proposed |
| AC-US-LGN01-022-03 (AC-SEC-LGN-01-10) | Given a reset request of a tenant user, when an Administrator of another tenant tries to approve it, then the server refuses it and the refusal is logged. | TC-LGN01-022-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-022-P03 | alternative flow | API | EPIC-PLT-04 and EPIC-TEN-09 have not yet built the unlock and approve actions: the check runs against C-LGN01-03 and C-LGN01-11 directly. |
| TC-LGN01-022-P04 | alternative flow | API | An Administrator of another tenant tries to approve: refused. |
| TC-LGN01-022-P05 | alternative flow | API | Single sign-on is not tested (TBD-LGN01-16). |

### Journey W13 added by S22 (TC-LGN01-022-E03)

Case TC-LGN01-022-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey W13 - Sign in to the administrator console.** Trigger: An administrator opens the console. Precondition: The administrator has an account and a registered phone app. Outcome: The administrator is signed in and sees the menu of the role.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Enters username and password (person acts) | Admin Login | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | the FDAPI platform | Checks the password and asks for the second code (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Enters the code from the phone app (person acts) | Admin Login | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | the FDAPI platform | Opens the menu of the role and records the sign-in (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | Administrator | Signed in and on the landing page (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: Five wrong attempts lock the account until an administrator unlocks it (FR-005.3).

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-03 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-LGN01-023 - Sign-in security test pack: no demo accounts, no unguarded route

Type INT | workflow W13 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-LGN01-023-01 (AC-LGN-01-20) | Given the review page of the mock-up, when the product is built, then the Demo accounts panel and the demo codes do not exist in the product. | TC-LGN01-023-E01 (end-to-end), TC-LGN01-023-P01 (API) | Proposed |
| AC-US-LGN01-023-02 (AC-SEC-LGN-01-18) | Given the production system, when it is inspected, then there are no demo accounts, no demo codes and no default credentials, and the sign-in routes are the only routes open without a session besides the health check and the set-password, forgot-password and second-factor routes. | TC-LGN01-023-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-LGN01-023-P02 | alternative flow | API | A route is added without a guard: the route inventory test fails the build. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-LGN01-023-S02 | A06: N/A |  | `@owasp A06   (N/A)` |
| TC-LGN01-023-S03 | A08: N/A |  | `@owasp A08   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-LGN01-01 POST /admin/v1/auth/login; C-LGN01-02 POST /admin/v1/auth/mfa; C-LGN01-03 POST /admin/v1/accounts/{user_id}/unlock; C-LGN01-04 POST /admin/v1/auth/refresh; C-LGN01-05 POST /admin/v1/auth/logout; C-LGN01-06 POST /admin/v1/auth/links/check; C-LGN01-07 POST /admin/v1/auth/set-password; C-LGN01-08 POST /admin/v1/auth/mfa/setup; C-LGN01-09 POST /admin/v1/auth/mfa/register; C-LGN01-10 POST /admin/v1/auth/reset-requests; C-LGN01-11 POST /admin/v1/auth/reset-requests/{request_id}/approve

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-LGN01-023-S04 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-LGN01-023-S05 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-LGN01-023-S06 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-LGN01-023-S07 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-LGN01-023-S08 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-LGN01-023-S09 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-LGN01-023-S10 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


#### Status matrix for the sign-in paths (one case in every cell)

One row per path that signs a user in or changes or resets a password; one column per user state of the product. The expected answer is written in the cell. Answers marked Suggested are for the owner to confirm.

| Path | Active (ACC-T1 Meena Iyer) | Locked (ACC-S1 Lata Menon) | Invited, no password yet (ACC-S2 Dev Patil) | Password set, second factor pending (ACC-S3 Nita Rao) | Tenant suspended (ACC-S4 Omar Khan) | Deactivated (removed) (Suggested ACC-S5, to add to the test data (PLT-04 removal)) |
|---|---|---|---|---|---|---|
| Sign-in step 1 (C-LGN01-01) | TC-LGN01-023-S11: Password right -> step 2 is asked for; counter cleared | TC-LGN01-023-S12: same reply as a wrong password (DR-15); counter and lock unchanged; audit entry; no session | TC-LGN01-023-S13: same reply as a wrong password; nothing is created | TC-LGN01-023-S14: Password right -> the authenticator set-up page is offered; no session | TC-LGN01-023-S15: same reply as a wrong password (Suggested: confirm) | TC-LGN01-023-S16: same reply as a wrong password |
| Sign-in step 2 (C-LGN01-02) | TC-LGN01-023-S17: Code right -> session issued with a new session value | TC-LGN01-023-S18: Refused as step 1 failed; a direct call is refused 401 | TC-LGN01-023-S19: Refused 401; step 1 was never passed | TC-LGN01-023-S20: Refused: no app is registered; set-up must be completed first | TC-LGN01-023-S21: Refused 401; no session for a suspended tenant | TC-LGN01-023-S22: Refused 401 |
| Refresh (C-LGN01-04) | TC-LGN01-023-S23: New access value; refresh value rotated; the old one is dead | TC-LGN01-023-S24: Refused 401; the session ended at the lock (test_locked_meanwhile_401) | TC-LGN01-023-S25: Refused 401; no session exists | TC-LGN01-023-S26: Refused 401; no session exists | TC-LGN01-023-S27: Refused 401 and the session is ended (Suggested: confirm) | TC-LGN01-023-S28: Refused 401; sessions were ended at removal (PLT-04) |
| Link check (C-LGN01-06) | TC-LGN01-023-S29: Approved reset link valid -> form shown; used or expired link -> LINK_INVALID text, nothing changed | TC-LGN01-023-S30: Link valid; checking it does not clear the lock | TC-LGN01-023-S31: Invitation valid -> set-password form shown | TC-LGN01-023-S32: A link already used -> LINK_INVALID text, nothing changed | TC-LGN01-023-S33: Refused with the LINK_INVALID text (no hint of the suspension) | TC-LGN01-023-S34: Refused with the LINK_INVALID text |
| Set a new password (C-LGN01-07) | TC-LGN01-023-S35: Password accepted; old password and app no longer work after an approved reset | TC-LGN01-023-S36: Password accepted and the lock stays until an administrator unlocks (Suggested: confirm) | TC-LGN01-023-S37: Password accepted; the account moves to second factor pending | TC-LGN01-023-S38: Password accepted through an approved reset only | TC-LGN01-023-S39: Refused 403 with the standard body | TC-LGN01-023-S40: Refused with the LINK_INVALID text |
| Register the authenticator app (C-LGN01-08 and C-LGN01-09) | TC-LGN01-023-S41: Allowed only after an approved app reset | TC-LGN01-023-S42: Refused; the account is locked | TC-LGN01-023-S43: Refused until a password is set | TC-LGN01-023-S44: First code accepted -> signed in; setup secret never shown again | TC-LGN01-023-S45: Refused 403 | TC-LGN01-023-S46: Refused 401 |
| Ask for a reset (C-LGN01-10) | TC-LGN01-023-S47: Request created; one fixed reply for any username | TC-LGN01-023-S48: Request created; the reply is the same fixed reply | TC-LGN01-023-S49: Same fixed reply; the administrator is told to resend the invitation (Suggested) | TC-LGN01-023-S50: Request created; same fixed reply | TC-LGN01-023-S51: Same fixed reply; no request is created (Suggested: confirm) | TC-LGN01-023-S52: Same fixed reply; no request is created |
| Approve a reset (state of the approver) (C-LGN01-11) | TC-LGN01-023-S53: Approver of the right role -> one link is created; a second click has no second effect; self-approval refused | TC-LGN01-023-S54: Refused 401; the approver session ended at the lock | TC-LGN01-023-S55: Refused 401; no session | TC-LGN01-023-S56: Refused 401; no session | TC-LGN01-023-S57: Refused 401; no session | TC-LGN01-023-S58: Refused 401; sessions were ended at removal |
| Unlock (state of the target) (C-LGN01-03) | TC-LGN01-023-S59: Refused 409 CONFLICT: nothing to unlock; nothing changed | TC-LGN01-023-S60: Unlocked: failed_attempts back to 0, locked_at cleared, audit entry, notice mailed | TC-LGN01-023-S61: Refused 409 CONFLICT | TC-LGN01-023-S62: Refused 409 CONFLICT | TC-LGN01-023-S63: Refused 409 CONFLICT or by the suspension rule (Suggested) | TC-LGN01-023-S64: Refused 404 or 409 as the story says (Suggested) |

#### Fields written by each method that changes a password or a lock

| Method | Fields it writes | Fields it leaves alone |
|---|---|---|
| Set a new password (C-LGN01-07) | password_hash, password_changed_at, password_history (add; keep the last 5), the one-time link (used_at), earlier sessions and refresh values (ended) | failed_attempts and locked_at are not touched: only an unlock clears a lock (Suggested: confirm). Two defects of an earlier project came from a reset that cleared a lock. |
| Unlock (C-LGN01-03) | failed_attempts = 0, locked_at = null, audit entry, mailed recovery notice | No password field is written. |
| Approve a reset (C-LGN01-11) | one new link (any earlier link cancelled), the request row (approved_by, approved_at), audit entry | No password or lock field is written. |
| Register the authenticator app (C-LGN01-09) | the app secret (stored encrypted), the registered flag, the used-code record | No password or lock field is written. |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Only the approver named by rule L-D3 may approve a reset; any other user, including an Administrator of another tenant, is refused on the server and the refusal is logged | AC-SEC-LGN-01-10 | TC-LGN01-011-S01, TC-LGN01-022-S01 | `@owasp A01 AC-SEC-LGN-01-10  (Only the approver named by rule L-D3 may approve a)` |
| A01 | The same rule decides who may unlock an account; a caller of another tenant, View-only Support and a Tenant Viewer get 403 and an audit entry | AC-SEC-LGN-01-10 | TC-LGN01-011-S01, TC-LGN01-022-S01 | `@owasp A01 AC-SEC-LGN-01-10  (The same rule decides who may unlock an account; a)` |
| A01 | The tenant of an account or request comes from the session of the caller, not from the path or body; another tenant's id gives 404 | AC-SEC-LGN-01-10 | TC-LGN01-011-S01, TC-LGN01-022-S01 | `@owasp A01 AC-SEC-LGN-01-10  (The tenant of an account or request comes from the)` |
| A01 | A person who passed step 1 only is refused on every protected route; the session exists only after the right code | AC-SEC-LGN-01-04 | TC-LGN01-002-S01, TC-LGN01-013-S01, TC-LGN01-016-S01 | `@owasp A01 AC-SEC-LGN-01-04  (A person who passed step 1 only is refused on ever)` |
| A01 | Every route is on the written public list or needs a session; a route added without a guard fails the build | AC-SEC-LGN-01-18 | TC-LGN01-014-S01, TC-LGN01-023-S01 | `@owasp A01 AC-SEC-LGN-01-18  (Every route is on the written public list or needs)` |
| A01 | The page to return to is used only if it is a console page the role may open; otherwise the landing page of the role | AC-SEC-LGN-01-12 | TC-LGN01-002-S04, TC-LGN01-021-S01 | `@owasp A01 AC-SEC-LGN-01-12  (The page to return to is used only if it is a cons)` |
| A01 | The browser sends a person with step 1 only to sign-in; the menu of a role shows only after the right code (the server refuses anyway) | AC-SEC-LGN-01-04 | TC-LGN01-002-S01, TC-LGN01-013-S01, TC-LGN01-016-S01 | `@owasp A01 AC-SEC-LGN-01-04  (The browser sends a person with step 1 only to sig)` |
| A01 | The return page kept by the ended-session page is a console path only; the server decides whether it is used | AC-SEC-LGN-01-12 | TC-LGN01-002-S04, TC-LGN01-021-S01 | `@owasp A01 AC-SEC-LGN-01-12  (The return page kept by the ended-session page is )` |
| A02 | A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it | AC-SEC-LGN-01-07 | TC-LGN01-007-S01 | `@owasp A02 AC-SEC-LGN-01-07  (A link is stored as a hash only and the value is d)` |
| A02 | A password or link value is in no response, log line or address; the set-password reply is not stored by the browser | AC-SEC-LGN-01-14 | TC-LGN01-008-S02, TC-LGN01-009-S01, TC-LGN01-019-S01 | `@owasp A02 AC-SEC-LGN-01-14  (A password or link value is in no response, log li)` |
| A02 | The app secret is stored encrypted, shown once, and kept out of logs and addresses; set-up replies are not stored by the browser | AC-SEC-LGN-01-14 | TC-LGN01-008-S02, TC-LGN01-009-S01, TC-LGN01-019-S01 | `@owasp A02 AC-SEC-LGN-01-14  (The app secret is stored encrypted, shown once, an)` |
| A02 | The set-up page shows the secret only on that page; it is not kept in storage or address and is gone when the page is left | AC-SEC-LGN-01-14 | TC-LGN01-008-S02, TC-LGN01-009-S01, TC-LGN01-019-S01 | `@owasp A02 AC-SEC-LGN-01-14  (The set-up page shows the secret only on that page)` |
| A03 | Username and password are checked for type and length; markup and quotes stay plain text; the field is named in the refusal | AC-SEC-LGN-01-13 | TC-LGN01-001-S03, TC-LGN01-002-S05, TC-LGN01-008-S03, TC-LGN01-010-S02, TC-LGN01-015-S02 | `@owasp A03 AC-SEC-LGN-01-13  (Username and password are checked for type and len)` |
| A03 | The code is exactly six digits and the return page has a sane type and length | AC-SEC-LGN-01-13 | TC-LGN01-001-S03, TC-LGN01-002-S05, TC-LGN01-008-S03, TC-LGN01-010-S02, TC-LGN01-015-S02 | `@owasp A03 AC-SEC-LGN-01-13  (The code is exactly six digits and the return page)` |
| A03 | New and repeat password are checked for type and length; a very long text is refused and nothing is saved | AC-SEC-LGN-01-13 | TC-LGN01-001-S03, TC-LGN01-002-S05, TC-LGN01-008-S03, TC-LGN01-010-S02, TC-LGN01-015-S02 | `@owasp A03 AC-SEC-LGN-01-13  (New and repeat password are checked for type and l)` |
| A03 | The reset username and kind are checked; a wrong type, length or format names the field | AC-SEC-LGN-01-13 | TC-LGN01-001-S03, TC-LGN01-002-S05, TC-LGN01-008-S03, TC-LGN01-010-S02, TC-LGN01-015-S02 | `@owasp A03 AC-SEC-LGN-01-13  (The reset username and kind are checked; a wrong t)` |
| A03 | The sign-in form sends markup and quote characters as plain text and shows them as text | AC-SEC-LGN-01-13 | TC-LGN01-001-S03, TC-LGN01-002-S05, TC-LGN01-008-S03, TC-LGN01-010-S02, TC-LGN01-015-S02 | `@owasp A03 AC-SEC-LGN-01-13  (The sign-in form sends markup and quote characters)` |
| A04 | An approval sent twice (double click or retry) has no second effect and only one link is made | AC-SEC-LGN-01-11 | TC-LGN01-011-S02 | `@owasp A04 AC-SEC-LGN-01-11  (An approval sent twice (double click or retry) has)` |
| A04 | A failure in any security check (for example the session store is down) refuses the request, never allows it | AC-SEC-LGN-01-19 | TC-LGN01-013-S02 | `@owasp A04 AC-SEC-LGN-01-19  (A failure in any security check (for example the s)` |
| A04 | Link use-up and password write, or factor and session write, are one unit of work; a failure leaves nothing half-written | AC-SEC-LGN-01-14 | TC-LGN01-008-S02, TC-LGN01-009-S01, TC-LGN01-019-S01 | `@owasp A04 AC-SEC-LGN-01-14  (Link use-up and password write, or factor and sess)` |
| A05 | A slow or failing mail service gives the standard answer with no internal detail; no stack, query or path in a failure body | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `@owasp A05 AC-SEC-LGN-01-15  (A slow or failing mail service gives the standard )` |
| A05 | The production system has no demo account, no demo code and no default credential; the first Super Administrator holds no preset password | AC-SEC-LGN-01-18 | TC-LGN01-014-S01, TC-LGN01-023-S01 | `@owasp A05 AC-SEC-LGN-01-18  (The production system has no demo account, no demo)` |
| A05 | The product build has no Demo accounts panel and does not load the demo scripts of the HF pages | AC-SEC-LGN-01-18 | TC-LGN01-014-S01, TC-LGN01-023-S01 | `@owasp A05 AC-SEC-LGN-01-18  (The product build has no Demo accounts panel and d)` |
| A06 | N/A |  | TC-LGN01-023-S02 | `@owasp A06   (N/A)` |
| A07 | The fifth wrong attempt locks the account until an administrator unlocks it; passwords and codes count together; the right values are refused while locked; the lock is audited | AC-SEC-LGN-01-01 | TC-LGN01-003-S01 | `@owasp A07 AC-SEC-LGN-01-01  (The fifth wrong attempt locks the account until an)` |
| A07 | A wrong username and a wrong password give the same text, status and shape; the attempts-left figure does not show whether the account exists | AC-SEC-LGN-01-02 | TC-LGN01-001-S01, TC-LGN01-015-S01 | `@owasp A07 AC-SEC-LGN-01-02  (A wrong username and a wrong password give the sam)` |
| A07 | Repeated sign-in calls from one source are limited and the answer does not say whether the account exists | AC-SEC-LGN-01-03 | TC-LGN01-001-S02, TC-LGN01-010-S01, TC-LGN01-020-S01 | `@owasp A07 AC-SEC-LGN-01-03  (Repeated sign-in calls from one source are limited)` |
| A07 | Repeated reset requests from one source are limited; the answer is the same for every username | AC-SEC-LGN-01-03 | TC-LGN01-001-S02, TC-LGN01-010-S01, TC-LGN01-020-S01 | `@owasp A07 AC-SEC-LGN-01-03  (Repeated reset requests from one source are limite)` |
| A07 | The reset page shows the standard limit message and never says whether the account exists | AC-SEC-LGN-01-03 | TC-LGN01-001-S02, TC-LGN01-010-S01, TC-LGN01-020-S01 | `@owasp A07 AC-SEC-LGN-01-03  (The reset page shows the standard limit message an)` |
| A07 | A session is issued only after the right code, for both administrator roles, at every sign-in | AC-SEC-LGN-01-04 | TC-LGN01-002-S01, TC-LGN01-013-S01, TC-LGN01-016-S01 | `@owasp A07 AC-SEC-LGN-01-04  (A session is issued only after the right code, for)` |
| A07 | A code already accepted once is refused again within its time window | AC-SEC-LGN-01-05 | TC-LGN01-002-S02 | `@owasp A07 AC-SEC-LGN-01-05  (A code already accepted once is refused again with)` |
| A07 | A password under 12 characters, without a letter or a digit, in the last five, or on the common list is refused with the rule stated | AC-SEC-LGN-01-06 | TC-LGN01-008-S01, TC-LGN01-018-S01 | `@owasp A07 AC-SEC-LGN-01-06  (A password under 12 characters, without a letter o)` |
| A07 | The set-password page shows the rule and keeps the old password when the server refuses | AC-SEC-LGN-01-06 | TC-LGN01-008-S01, TC-LGN01-018-S01 | `@owasp A07 AC-SEC-LGN-01-06  (The set-password page shows the rule and keeps the)` |
| A07 | A link is one-time, cannot be guessed, expires, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing | AC-SEC-LGN-01-07 | TC-LGN01-007-S01 | `@owasp A07 AC-SEC-LGN-01-07  (A link is one-time, cannot be guessed, expires, an)` |
| A07 | A new session value replaces any earlier one; the cookie is HTTP-only, secure and same-site | AC-SEC-LGN-01-08 | TC-LGN01-002-S03 | `@owasp A07 AC-SEC-LGN-01-08  (A new session value replaces any earlier one; the )` |
| A07 | An idle or signed-out session is refused on the server; the refresh value is replaced on every use | AC-SEC-LGN-01-09 | TC-LGN01-004-S01 | `@owasp A07 AC-SEC-LGN-01-09  (An idle or signed-out session is refused on the se)` |
| A07 | The page shows one message for a wrong pair and the same layout for an unknown name | AC-SEC-LGN-01-02 | TC-LGN01-001-S01, TC-LGN01-015-S01 | `@owasp A07 AC-SEC-LGN-01-02  (The page shows one message for a wrong pair and th)` |
| A08 | N/A |  | TC-LGN01-023-S03 | `@owasp A08   (N/A)` |
| A09 | Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code | AC-SEC-LGN-01-16 | TC-LGN01-006-S01 | `@owasp A09 AC-SEC-LGN-01-16  (Every sign-in, lock, unlock, reset request, approv)` |
| A09 | Secret fields are stripped before an entry is written | AC-SEC-LGN-01-16 | TC-LGN01-006-S01 | `@owasp A09 AC-SEC-LGN-01-16  (Secret fields are stripped before an entry is writ)` |
| A09 | Failed sign-ins above a threshold in a short time raise an alert to the named operations owner | AC-SEC-LGN-01-17 | TC-LGN01-006-S02 | `@owasp A09 AC-SEC-LGN-01-17  (Failed sign-ins above a threshold in a short time )` |
| A10 | Invitation and reset e-mail goes only to the address held on the account, with a time limit, growing retries and a stop | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `@owasp A10 AC-SEC-LGN-01-15  (Invitation and reset e-mail goes only to the addre)` |
| A10 | Line breaks are removed from every value placed in a mail header or subject | AC-SEC-LGN-01-15 | TC-LGN01-012-S01 | `@owasp A10 AC-SEC-LGN-01-15  (Line breaks are removed from every value placed in)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

