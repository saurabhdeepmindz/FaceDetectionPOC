# Test cases - EPIC-PLT-04 User Stories - EPIC-PLT-04 Platform administrators (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 16 |
| Acceptance criteria | 78 |
| Criteria with at least one proposed case | 78 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 225 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 8 |
| Functional cases added by S21: error and edge | 86 |
| Functional cases added by S21: contract | 7 |
| Functional cases added by S21: keyboard | 2 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 2, abuse 7, sweep 0, status matrix 0 | 9 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT04-001 - Super Administrator: list platform administrators with role, second factor and state

Type BE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-001-01 (AC-PLT-08-01) | Given a Super Administrator, when the page opens, then it lists every platform administrator with name and e-mail, role (Super Administrator or View-only Support), second factor (Registered or Not registered), state (Active, Locked or Invite pending) and the actions for that row. | TC-PLT04-001-J01 (unit), TC-PLT04-001-P01 (API) | Proposed |
| AC-US-PLT04-001-02 (AC-PLT-08-07) | Given an account that was locked by five wrong sign-in attempts, when the row is read, then the state is Locked and the action is Unlock. | TC-PLT04-001-J02 (unit), TC-PLT04-001-P02 (API) | Proposed |
| AC-US-PLT04-001-03 (AC-PLT-08-12) | Given the row of the signed-in person, when the table is read, then it shows 'You' and offers no Remove or Unlock for that row. | TC-PLT04-001-J03 (unit), TC-PLT04-001-P03 (API) | Proposed |
| AC-US-PLT04-001-04 (AC-PLT-08-13) | Given a View-only Support user, when they call the list, then they read it; every other platform user route refuses them (decision P-D7). | TC-PLT04-001-J04 (unit), TC-PLT04-001-P04 (API) | Proposed |
| AC-US-PLT04-001-05 (AC-SEC-PLT-08-09) | Given the list response, when it is read, then it holds name, e-mail, role and states only: no password hash, no second-factor secret, no link value, no session value; e-mail addresses are masked or left out of logs. | TC-PLT04-001-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-001-P05 | alternative flow | API | A locked Super Administrator does not count as active for the last-Super-Administrator rule. |
| TC-PLT04-001-P06 | alternative flow | API | An invitation that has passed its 7 days is still Invite pending with its dates; a state for 'expired' is not drawn (Appendix B item 15). |
| TC-PLT04-001-P07 | alternative flow | API | A tenant credential is refused. |
| TC-PLT04-001-P08 | alternative flow | API | E-mail addresses are masked in logs, not in the answer. |
| TC-PLT04-001-P09 | named error | API | ForbiddenError: Tenant credential or no role -> 403, audited |
| TC-PLT04-001-P10 | named error | API | Any other failure: Internal error -> Standard failure body |
| TC-PLT04-001-C01 | contract | contract | C-PLT04-01: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-002 - Super Administrator: add a platform administrator and send the invitation

Type BE | workflow W14 | screens PLT-08, PLT-08-add

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-002-01 (AC-PLT-08-03) | Given valid name, e-mail and role, when Send invitation is pressed, then the user is created with that role, a one-time invitation is sent, a message says the invitation is valid for 7 days, and the user appears as Invite pending with second factor Not registered. | TC-PLT04-002-J01 (unit), TC-PLT04-002-P01 (API) | Proposed |
| AC-US-PLT04-002-02 (AC-PLT-08-04) | Given an empty name, an empty or wrong e-mail or no role, when the call is made, then nothing is created and no e-mail is sent. | TC-PLT04-002-J02 (unit), TC-PLT04-002-P02 (API) | Proposed |
| AC-US-PLT04-002-03 (AC-PLT-08-14) | Given an e-mail that already belongs to a platform user, when the invitation is sent, then it is refused with a message and nothing is created. | TC-PLT04-002-J03 (unit), TC-PLT04-002-P03 (API) | Proposed |
| AC-US-PLT04-002-04 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call add directly on the API, then the server refuses with the standard error and writes an audit entry; the platform user routes are not reachable with tenant credentials. | TC-PLT04-002-S01 (security) | Proposed |
| AC-US-PLT04-002-05 (AC-SEC-PLT-08-05) | Given a name, an e-mail or a role with a wrong type, length or format, or an e-mail already in use, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved; markup, quote characters and line breaks stay plain text everywhere they are shown or placed in a header or e-mail. | TC-PLT04-002-S02 (security) | Proposed |
| AC-US-PLT04-002-06 (AC-SEC-PLT-08-06) | Given Send invitation pressed twice (double click, retry), when the second arrives, then there is no second user and only the newest link works. | TC-PLT04-002-S03 (security) | Proposed |
| AC-US-PLT04-002-07 (AC-SEC-PLT-08-07) | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after its validity, can be used only for the invited account, and nobody, including the Super Administrator, sees the link or sets another person's password. | TC-PLT04-002-S04 (security) | Proposed |
| AC-US-PLT04-002-08 (AC-SEC-PLT-08-10) | Given an add, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-002-S05 (security) | Proposed |
| AC-US-PLT04-002-09 (AC-SEC-PLT-08-11) | Given the invitation e-mail, when it is sent, then it goes only to the typed address, contains no password or secret, and a slow or failing mail service gives the standard answer without internal detail; retries wait longer each time and stop after a stated number. | TC-PLT04-002-S06 (security) | Proposed |
| AC-US-PLT04-002-10 (AC-SEC-PLT-08-13) | Given a failure part-way through add (for example the user is saved but the invitation cannot be sent), when it happens, then nothing is left half done and the administrator gets a clear result. | TC-PLT04-002-S07 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT04-002-V01 | name: text, 1 to 100 characters (suggested) -> 400 VALIDATION_FAILED naming `name` | Proposed |
| TC-PLT04-002-V02 | email: valid e-mail, at most 254 characters, not in use -> 400 VALIDATION_FAILED naming `email`, or 409 EMAIL_IN_USE | Proposed |
| TC-PLT04-002-V03 | role: `super_admin` or `view_only_support` -> 400 VALIDATION_FAILED naming `role` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-002-P04 | alternative flow | API | Empty name, wrong e-mail or no role: refused, nothing created, no e-mail. |
| TC-PLT04-002-P05 | alternative flow | API | E-mail already in use: refused, nothing created. |
| TC-PLT04-002-P06 | alternative flow | API | The same request twice (double click, retry): one user only. |
| TC-PLT04-002-P07 | alternative flow | API | The mail service is slow or down: the standard answer without internal detail; retries wait longer each time and stop after a stated number. |
| TC-PLT04-002-P08 | alternative flow | API | A role other than the two listed is refused. |
| TC-PLT04-002-P09 | named error | API | ForbiddenError: Not a Super Administrator -> 403, audited |
| TC-PLT04-002-P10 | named error | API | EmailInUseError: E-mail already used -> 409, nothing created |
| TC-PLT04-002-P11 | named error | API | MailUnavailableError: Invitation could not be sent -> 503, unit of work undone |
| TC-PLT04-002-C01 | contract | contract | C-PLT04-02: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-003 - Super Administrator: send the invitation again

Type BE | workflow W14 | screens PLT-08, PLT-08-pending

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-003-01 (AC-PLT-08-05) | Given an Invite pending row, when Send again is chosen, then the earlier link is cancelled, the new one-time link is valid for 7 days and the sent date is updated. The 7 days and the cancel rule copy the tenant invitation rule and are not confirmed for platform administrators. | TC-PLT04-003-J01 (unit), TC-PLT04-003-P01 (API) | Proposed |
| AC-US-PLT04-003-02 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator, when they call send again directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT04-003-S01 (security) | Proposed |
| AC-US-PLT04-003-03 (AC-SEC-PLT-08-06) | Given Send again pressed twice (double click, retry), when the second arrives, then only the newest link works; repeated resends are limited. | TC-PLT04-003-S02 (security) | Proposed |
| AC-US-PLT04-003-04 (AC-SEC-PLT-08-07) | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after its validity, can be used only for the invited account, and nobody, including the Super Administrator, sees the link. | TC-PLT04-003-S03 (security) | Proposed |
| AC-US-PLT04-003-05 (AC-SEC-PLT-08-10) | Given a resend, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-003-S04 (security) | Proposed |
| AC-US-PLT04-003-06 (AC-SEC-PLT-08-11) | Given the invitation e-mail, when it is sent, then it goes only to the stored address, contains no password or secret, and a slow or failing mail service gives the standard answer without internal detail. | TC-PLT04-003-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-003-P02 | alternative flow | API | The user is not Invite pending: 409 NOT_PENDING. |
| TC-PLT04-003-P03 | alternative flow | API | Send again is pressed repeatedly: only the newest link works and repeated resends are limited with 429. |
| TC-PLT04-003-P04 | alternative flow | API | No such user: 404. |
| TC-PLT04-003-P05 | named error | API | NotPendingError: User is not Invite pending -> 409 NOT_PENDING |
| TC-PLT04-003-P06 | named error | API | RateLimitedError: Too many resends -> 429 with Retry-After |
| TC-PLT04-003-P07 | named error | API | MailUnavailableError: E-mail service down -> 503, unit of work undone |
| TC-PLT04-003-C01 | contract | contract | C-PLT04-03: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-004 - Super Administrator: unlock a locked platform account

Type BE | workflow W14 | screens PLT-08, PLT-08-unlock

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-004-01 (AC-PLT-08-07) | Given an account that was locked by five wrong sign-in attempts, when the list is read, then the state is Locked and Unlock is allowed for it. | TC-PLT04-004-J01 (unit), TC-PLT04-004-P01 (API) | Proposed |
| AC-US-PLT04-004-02 (AC-PLT-08-08) | Given a Locked account, when the Super Administrator confirms Unlock, then the state becomes Active, the person can sign in with the same password and code, and the count of wrong attempts starts again at zero. | TC-PLT04-004-J02 (unit), TC-PLT04-004-P02 (API) | Proposed |
| AC-US-PLT04-004-03 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator, when they call unlock directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT04-004-S01 (security) | Proposed |
| AC-US-PLT04-004-04 (AC-SEC-PLT-08-08) | Given an unlock, when it is done, then the password and the second-factor secret are unchanged, the failed-attempt count is zero, an unlock of an account that is not locked has no effect, and the unlock is logged with who and when. | TC-PLT04-004-S02 (security) | Proposed |
| AC-US-PLT04-004-05 (AC-SEC-PLT-08-10) | Given an unlock, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-004-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-004-P03 | alternative flow | API | The account is not locked: nothing changes and the answer is 200. |
| TC-PLT04-004-P04 | alternative flow | API | The only Super Administrator is locked: nobody can unlock; the documented command-line recovery applies (Appendix B item 6, EPIC-LGN-01). |
| TC-PLT04-004-P05 | alternative flow | API | No such user: 404. |
| TC-PLT04-004-P06 | alternative flow | API | A Super Administrator unlocking themselves is refused (suggested). |
| TC-PLT04-004-P07 | named error | API | ForbiddenError: Not a Super Administrator -> 403, audited |
| TC-PLT04-004-P08 | named error | API | SelfChangeError: Own account -> 409 SELF_CHANGE |
| TC-PLT04-004-C01 | contract | contract | C-PLT04-04: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-005 - Super Administrator: change the role of another platform administrator

Type BE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-005-01 (AC-PLT-08-09) | Given the last active Super Administrator (locked accounts do not count), when someone tries to change their role to View-only Support, then the change is refused, the role goes back, and the answer says to make another administrator a Super Administrator first (decision P-D8). | TC-PLT04-005-J01 (unit), TC-PLT04-005-P01 (API) | Proposed |
| AC-US-PLT04-005-02 (AC-PLT-08-10) | Given a Super Administrator, when they change the role of another user and confirm, then the new role applies from that user's next request. | TC-PLT04-005-J02 (unit), TC-PLT04-005-P02 (API) | Proposed |
| AC-US-PLT04-005-03 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator, when they call change role directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT04-005-S01 (security) | Proposed |
| AC-US-PLT04-005-04 (AC-SEC-PLT-08-02) | Given a role change, when it is saved, then the user's very next request gets the new rights and an entry with who, what, when and result is written. | TC-PLT04-005-S02 (security) | Proposed |
| AC-US-PLT04-005-05 (AC-SEC-PLT-08-03) | Given two Super Administrators who each demote the other at the same moment, when both requests arrive, then at least one active Super Administrator remains and the other request is refused. | TC-PLT04-005-S03 (security) | Proposed |
| AC-US-PLT04-005-06 (AC-SEC-PLT-08-04) | Given a request that sets a role other than the two listed, or that carries a role for a different user than the one named, when it is sent, then it is refused; a user cannot raise their own role. | TC-PLT04-005-S04 (security) | Proposed |
| AC-US-PLT04-005-07 (AC-SEC-PLT-08-10) | Given a role change, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-005-S05 (security) | Proposed |
| AC-US-PLT04-005-08 (AC-SEC-PLT-08-12) | Given an error inside the role or last-Super-Administrator check, when a change is requested, then it is refused with the standard error, never allowed. | TC-PLT04-005-S06 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT04-005-V01 | user_id: UUID of a platform user -> 404 NOT_FOUND | Proposed |
| TC-PLT04-005-V02 | role: `super_admin` or `view_only_support` -> 400 VALIDATION_FAILED naming `role` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-005-P03 | alternative flow | API | The target is the last active Super Administrator (locked accounts do not count): refused with 409 LAST_SUPER_ADMIN and the role stays. |
| TC-PLT04-005-P04 | alternative flow | API | Two Super Administrators demote each other at once: one stays. |
| TC-PLT04-005-P05 | alternative flow | API | A role other than the two, or a role for a different user than the one in the path: refused. |
| TC-PLT04-005-P06 | alternative flow | API | A user changing their own role is refused (suggested). |
| TC-PLT04-005-P07 | alternative flow | API | An error inside the rule check refuses the change, never allows it. |
| TC-PLT04-005-P08 | named error | API | LastSuperAdminError: Would leave no active Super Administrator -> 409 LAST_SUPER_ADMIN, 'This change is not allowed' |
| TC-PLT04-005-P09 | named error | API | SelfChangeError: Own account -> 409 SELF_CHANGE |
| TC-PLT04-005-P10 | named error | API | ForbiddenError: Not a Super Administrator -> 403, audited |
| TC-PLT04-005-C01 | contract | contract | C-PLT04-05: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-006 - Super Administrator: remove a platform administrator

Type BE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-006-01 (AC-PLT-08-09) | Given the last active Super Administrator (locked accounts do not count), when someone tries to remove them, then the change is refused, and the answer says to make another administrator a Super Administrator first (decision P-D8). | TC-PLT04-006-J01 (unit), TC-PLT04-006-P01 (API) | Proposed |
| AC-US-PLT04-006-02 (AC-PLT-08-11) | Given a Super Administrator, when they remove another user and confirm, then that person can no longer sign in and their open sessions end. | TC-PLT04-006-J02 (unit), TC-PLT04-006-P02 (API) | Proposed |
| AC-US-PLT04-006-03 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator, when they call remove directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT04-006-S01 (security) | Proposed |
| AC-US-PLT04-006-04 (AC-SEC-PLT-08-02) | Given a removal, when it is saved, then a removed user's sessions and refresh values stop working at once, and an entry with who, what, when and result is written. | TC-PLT04-006-S02 (security) | Proposed |
| AC-US-PLT04-006-05 (AC-SEC-PLT-08-03) | Given two Super Administrators who each remove the other at the same moment, when both requests arrive, then at least one active Super Administrator remains and the other request is refused. | TC-PLT04-006-S03 (security) | Proposed |
| AC-US-PLT04-006-06 (AC-SEC-PLT-08-10) | Given a removal, or a refused attempt at it, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-006-S04 (security) | Proposed |
| AC-US-PLT04-006-07 (AC-SEC-PLT-08-12) | Given an error inside the last-Super-Administrator check, when a removal is requested, then it is refused with the standard error, never allowed. | TC-PLT04-006-S05 (security) | Proposed |
| AC-US-PLT04-006-08 (AC-SEC-PLT-08-13) | Given a failure part-way through remove, when it happens, then nothing is left half done and the administrator gets a clear result. | TC-PLT04-006-S06 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-006-P03 | alternative flow | API | The target is the last active Super Administrator: refused 409 LAST_SUPER_ADMIN. |
| TC-PLT04-006-P04 | alternative flow | API | The user is signed in: the session ends at once. |
| TC-PLT04-006-P05 | alternative flow | API | Two removals at once: at least one active Super Administrator remains. |
| TC-PLT04-006-P06 | alternative flow | API | A removal fails part-way: nothing is left half done. |
| TC-PLT04-006-P07 | alternative flow | API | A Super Administrator removing themselves is refused (suggested). |
| TC-PLT04-006-P08 | named error | API | LastSuperAdminError: Would leave no active Super Administrator -> 409 LAST_SUPER_ADMIN |
| TC-PLT04-006-P09 | named error | API | SelfChangeError: Own account -> 409 SELF_CHANGE |
| TC-PLT04-006-P10 | named error | API | ForbiddenError: Not a Super Administrator -> 403, audited |
| TC-PLT04-006-C01 | contract | contract | C-PLT04-06: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-007 - Super Administrator: every platform administrator action is recorded and can be read

Type BE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-007-01 (AC-PLT-08-15) | Given any action of a platform administrator (sign-in, add, send again, unlock, role change, remove, and the actions on the other platform screens such as create tenant, suspend, limits and export), when it happens, then it is recorded with the user, the time and the action. | TC-PLT04-007-J01 (unit), TC-PLT04-007-P01 (API) | Proposed |
| AC-US-PLT04-007-02 (AC-PLT-08-16) | Given the recorded actions, when the Super Administrator wants to read them, then an audit view is available. No screen for this is drawn; the screen set has none (Appendix B). | TC-PLT04-007-J02 (unit), TC-PLT04-007-P02 (API) | Proposed |
| AC-US-PLT04-007-03 (AC-SEC-PLT-08-10) | Given an add, resend, role change, removal or unlock, or a refused attempt at any of them, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-007-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-007-P03 | alternative flow | API | The audit writer fails: the action is refused rather than done unrecorded (shared rule). |
| TC-PLT04-007-P04 | alternative flow | API | Plain page views are not recorded; sign-ins, changes, exports and refusals are (suggested, Appendix B item 14). |
| TC-PLT04-007-P05 | alternative flow | API | No screen reads the record yet (Appendix B item 1): the read call is internal until ABC decides. |
| TC-PLT04-007-P06 | alternative flow | API | A removed user's name stays in older entries. |
| TC-PLT04-007-P07 | named error | API | ForbiddenError: Not a platform role -> 403, audited |
| TC-PLT04-007-P08 | named error | API | AuditWriteError: The entry could not be written -> The action is refused with the standard error |
| TC-PLT04-007-C01 | contract | contract | C-PLT04-07: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT04-008 - Super Administrator reads the table of platform administrators

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-008-01 (AC-PLT-08-01) | Given a Super Administrator, when the page opens, then it lists every platform administrator with name and e-mail, role (Super Administrator or View-only Support), second factor (Registered or Not registered), state (Active, Locked or Invite pending) and the actions for that row. | TC-PLT04-008-E01 (end-to-end), TC-PLT04-008-J01 (unit) | Proposed |
| AC-US-PLT04-008-02 (AC-PLT-08-07) | Given an account that was locked by five wrong sign-in attempts, when the row is read, then the state is Locked and the action is Unlock. | TC-PLT04-008-E02 (end-to-end), TC-PLT04-008-J02 (unit) | Proposed |
| AC-US-PLT04-008-03 (AC-PLT-08-12) | Given the row of the signed-in person, when the table is read, then it shows 'You' and offers no Remove or Unlock for that row. | TC-PLT04-008-E03 (end-to-end), TC-PLT04-008-J03 (unit) | Proposed |
| AC-US-PLT04-008-04 (AC-PLT-08-15) | Given any action of a platform administrator, when it happens, then it is recorded with the user, the time and the action, and the page states this. | TC-PLT04-008-E04 (end-to-end), TC-PLT04-008-J04 (unit) | Proposed |
| AC-US-PLT04-008-05 (AC-SEC-PLT-08-05) | Given a name or e-mail that holds markup, quote characters or line breaks, when it is shown in the table, then it stays plain text. | TC-PLT04-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-008-E05 | alternative flow | end-to-end | The call fails: the standard message is shown and no rows are drawn. |
| TC-PLT04-008-E06 | alternative flow | end-to-end | The session has ended: the page goes to sign-in. |
| TC-PLT04-008-E07 | alternative flow | end-to-end | A name or e-mail that holds markup or script is shown as text. |
| TC-PLT04-008-E08 | alternative flow | end-to-end | A role refused by the server (409) shows the message of the blocked-change state (US-PLT04-012, US-PLT04-013). |
| TC-PLT04-008-E09 | named error | end-to-end | 401 UNAUTHORIZED: Session ended -> Go to sign-in |
| TC-PLT04-008-E10 | named error | end-to-end | Any failure: Call fails -> Standard message |
| TC-PLT04-008-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Add platform administrator" (HF-PLT-08-platform-administrator-users.html) |

## US-PLT04-009 - Super Administrator adds a platform administrator

Type FE | workflow W14 | screens PLT-08, PLT-08-add

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-009-01 (AC-PLT-08-02) | Given the Add platform administrator button, when it is pressed, then a dialog asks for name, e-mail and role and explains that Super Administrator can change everything and View-only Support reads Overview, Tenant List, Usage Report and Limits and Features. | TC-PLT04-009-E01 (end-to-end), TC-PLT04-009-J01 (unit) | Proposed |
| AC-US-PLT04-009-02 (AC-PLT-08-03) | Given valid name, e-mail and role, when Send invitation is pressed, then the user is created with that role, a one-time invitation is sent, a message says the invitation is valid for 7 days, and the user appears as Invite pending with second factor Not registered. | TC-PLT04-009-E02 (end-to-end), TC-PLT04-009-J02 (unit) | Proposed |
| AC-US-PLT04-009-03 (AC-PLT-08-04) | Given the dialog with an empty name, an empty or wrong e-mail or no role, when Send invitation is pressed, then the fields are marked, nothing is created and no e-mail is sent. | TC-PLT04-009-E03 (end-to-end), TC-PLT04-009-J03 (unit) | Proposed |
| AC-US-PLT04-009-04 (AC-PLT-08-14) | Given an e-mail that already belongs to a platform user, when the invitation is sent, then it is refused with a message and nothing is created. | TC-PLT04-009-E04 (end-to-end), TC-PLT04-009-J04 (unit) | Proposed |
| AC-US-PLT04-009-05 (AC-SEC-PLT-08-05) | Given a name, an e-mail or a role with a wrong type, length or format, or an e-mail already in use, when the server refuses it, then the dialog shows the standard error naming the field and nothing is saved; markup, quote characters and line breaks stay plain text. | TC-PLT04-009-S01 (security) | Proposed |
| AC-US-PLT04-009-06 (AC-SEC-PLT-08-06) | Given Send invitation pressed twice (double click, retry), when the second arrives, then there is no second user. | TC-PLT04-009-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT04-009-V01 | Name: required, 1 to 100 characters -> Field marked | Proposed |
| TC-PLT04-009-V02 | E-mail: required, valid e-mail -> Field marked | Proposed |
| TC-PLT04-009-V03 | Role: required -> Field marked | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-009-E05 | alternative flow | end-to-end | Empty name, empty or wrong e-mail or no role: the fields are marked and nothing is sent or created. |
| TC-PLT04-009-E06 | alternative flow | end-to-end | E-mail already in use: the message of the server is shown and nothing is created (state not drawn, Appendix B item 15). |
| TC-PLT04-009-E07 | alternative flow | end-to-end | The server refuses or the mail service is down: the standard message is shown, the dialog stays open and no user appears. |
| TC-PLT04-009-E08 | alternative flow | end-to-end | Double click: one call only. |
| TC-PLT04-009-E09 | named error | end-to-end | 400 VALIDATION_FAILED: Wrong field -> Field marked with the server's message |
| TC-PLT04-009-E10 | named error | end-to-end | 409 EMAIL_IN_USE: Duplicate e-mail -> Message, nothing created |
| TC-PLT04-009-E11 | named error | end-to-end | 503 SERVICE_UNAVAILABLE: Mail service down -> Standard message |

## US-PLT04-010 - Super Administrator sees an invitation that is pending and sends it again

Type FE | workflow W14 | screens PLT-08, PLT-08-pending

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-010-01 (AC-PLT-08-05) | Given an Invite pending row, when it is read, then it shows the date the invitation was sent to the address and that the one-time link is valid for 7 days, and offers Send again; sending again cancels the earlier link. | TC-PLT04-010-E01 (end-to-end), TC-PLT04-010-J01 (unit) | Proposed |
| AC-US-PLT04-010-02 (AC-PLT-08-06) | Given the invited person completes the invitation (EPIC-LGN-01), when they have set the password and registered the second factor, then the row shows Registered and Active. | TC-PLT04-010-E02 (end-to-end), TC-PLT04-010-J02 (unit) | Proposed |
| AC-US-PLT04-010-03 (AC-SEC-PLT-08-06) | Given Send again pressed twice (double click, retry), when the second arrives, then only the newest link works; repeated resends are limited and the page shows the limit message. | TC-PLT04-010-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-010-E03 | alternative flow | end-to-end | Send again pressed repeatedly: one call at a time; a 429 shows the 'try again later' message. |
| TC-PLT04-010-E04 | alternative flow | end-to-end | The mail service is down: the standard message and the old date stay. |
| TC-PLT04-010-E05 | alternative flow | end-to-end | An invitation older than 7 days still shows its dates; an 'expired' state is not drawn (Appendix B item 15). |
| TC-PLT04-010-E06 | named error | end-to-end | 409 NOT_PENDING: User already joined -> Table refreshed |
| TC-PLT04-010-E07 | named error | end-to-end | 429 RATE_LIMITED: Too many resends -> Try again later message |
| TC-PLT04-010-E08 | named error | end-to-end | 503 SERVICE_UNAVAILABLE: Mail service down -> Standard message |

## US-PLT04-011 - Super Administrator unlocks a locked colleague

Type FE | workflow W14 | screens PLT-08, PLT-08-unlock

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-011-01 (AC-PLT-08-08) | Given a Locked account, when the Super Administrator chooses Unlock, then a dialog says that unlocking does not change the password or the second factor; when it is confirmed, then the state becomes Active, the person can sign in with the same password and code, and the count of wrong attempts starts again at zero; when it is cancelled, nothing changes. | TC-PLT04-011-E01 (end-to-end), TC-PLT04-011-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-011-E02 | alternative flow | end-to-end | The account is no longer locked: the table refreshes and shows the current state. |
| TC-PLT04-011-E03 | alternative flow | end-to-end | The server refuses: the standard message is shown and the row does not change. |
| TC-PLT04-011-E04 | named error | end-to-end | 403 FORBIDDEN: Role may not unlock -> Standard refusal message |
| TC-PLT04-011-E05 | named error | end-to-end | 404 NOT_FOUND: User gone -> Table refreshed |
| TC-PLT04-011-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Unlock account" (HF-PLT-08-platform-administrator-users.html) |

## US-PLT04-012 - Super Administrator changes the role of a colleague

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-012-01 (AC-PLT-08-09) | Given the last active Super Administrator (locked accounts do not count), when someone tries to change their role to View-only Support, then the change is refused, the role goes back, and the message 'This change is not allowed' says to make another administrator a Super Administrator first (decision P-D8). | TC-PLT04-012-E01 (end-to-end), TC-PLT04-012-J01 (unit) | Proposed |
| AC-US-PLT04-012-02 (AC-PLT-08-10) | Given a Super Administrator, when they change the role of another user in the table and confirm, then the new role applies from that user's next request. | TC-PLT04-012-E02 (end-to-end), TC-PLT04-012-J02 (unit) | Proposed |
| AC-US-PLT04-012-03 (AC-SEC-PLT-08-04) | Given a request that sets a role other than the two listed, or that carries a role for a different user than the one named, when the server refuses it, then the page shows the refusal and the role goes back; a user cannot raise their own role. | TC-PLT04-012-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-012-E03 | alternative flow | end-to-end | The server refuses another way: the standard message is shown and the role goes back. |
| TC-PLT04-012-E04 | alternative flow | end-to-end | The row of the signed-in person offers no role change (suggested). |
| TC-PLT04-012-E05 | alternative flow | end-to-end | A View-only Support user sees the role lists disabled (US-PLT04-014). |
| TC-PLT04-012-E06 | named error | end-to-end | 409 LAST_SUPER_ADMIN: Last active Super Administrator -> 'This change is not allowed' message, role goes back |
| TC-PLT04-012-E07 | named error | end-to-end | 409 SELF_CHANGE: Own account -> Standard message |
| TC-PLT04-012-E08 | named error | end-to-end | 403 FORBIDDEN: Role may not change roles -> Standard refusal message |

## US-PLT04-013 - Super Administrator removes a colleague

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-013-01 (AC-PLT-08-09) | Given the last active Super Administrator (locked accounts do not count), when someone tries to remove them, then the change is refused, and the message 'This change is not allowed' says to make another administrator a Super Administrator first (decision P-D8). | TC-PLT04-013-E01 (end-to-end), TC-PLT04-013-J01 (unit) | Proposed |
| AC-US-PLT04-013-02 (AC-PLT-08-11) | Given a Super Administrator, when they choose Remove for another user and confirm, then that person can no longer sign in and their open sessions end. | TC-PLT04-013-E02 (end-to-end), TC-PLT04-013-J02 (unit) | Proposed |
| AC-US-PLT04-013-03 (AC-SEC-PLT-08-02) | Given a removal, when it is saved, then the removed user's very next request is refused and they are taken to sign-in. | TC-PLT04-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-013-E03 | alternative flow | end-to-end | The server refuses: the standard message is shown and the row stays. |
| TC-PLT04-013-E04 | alternative flow | end-to-end | No Remove on the row of the signed-in person ('You'). |
| TC-PLT04-013-E05 | named error | end-to-end | 409 LAST_SUPER_ADMIN: Last active Super Administrator -> 'This change is not allowed' message |
| TC-PLT04-013-E06 | named error | end-to-end | 403 FORBIDDEN: Role may not remove -> Standard refusal message |

## US-PLT04-014 - Platform View-only Support reads the list but cannot manage administrators

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-014-01 (AC-PLT-08-13) | Given a View-only Support user, when they open the page, then they see the list and a note that adding, unlocking and changing administrators are not available to their role; Add platform administrator, Unlock, Remove and Send again are not shown and the role lists are disabled (decision P-D7). | TC-PLT04-014-E01 (end-to-end), TC-PLT04-014-J01 (unit) | Proposed |
| AC-US-PLT04-014-02 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator, when they call add, send again, unlock, change role or remove directly, then the server refuses and the page shows the standard refusal message; the hidden button is not the control. | TC-PLT04-014-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-014-E02 | alternative flow | end-to-end | A direct call to a change is refused by the server and the page shows the standard refusal message. |
| TC-PLT04-014-E03 | alternative flow | end-to-end | Whether Support should see this page at all is open (Appendix B item 8). |

## US-PLT04-015 - Invited and unlocked administrators complete sign-in through EPIC-LGN-01

Type INT | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-015-01 (AC-PLT-08-06) | Given the invited person completes the invitation (EPIC-LGN-01), when they have set the password and registered the second factor, then the row shows Registered and Active. | TC-PLT04-015-E01 (end-to-end), TC-PLT04-015-P01 (API) | Proposed |
| AC-US-PLT04-015-02 (AC-PLT-08-08) | Given a Locked account that is unlocked, when the person signs in, then they can sign in with the same password and code and the count of wrong attempts starts again at zero. | TC-PLT04-015-E02 (end-to-end), TC-PLT04-015-P02 (API) | Proposed |
| AC-US-PLT04-015-03 (AC-SEC-PLT-08-07) | Given an invitation link, when it is used, then it works once, only for the invited account, and an earlier link stops working after Send again. | TC-PLT04-015-S01 (security) | Proposed |
| AC-US-PLT04-015-04 (AC-SEC-PLT-08-08) | Given an unlock, when it is done, then the password and the second-factor secret are unchanged. | TC-PLT04-015-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-015-P03 | alternative flow | API | The link is opened twice: the second time fails. |
| TC-PLT04-015-P04 | alternative flow | API | The link is used for another account: it fails. |

## US-PLT04-016 - Test pack: platform user routes, last Super Administrator and ended sessions

Type INT | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-016-01 (AC-PLT-08-09) | Given the last active Super Administrator, when someone tries to remove them or change their role to View-only Support, then the change is refused and the role goes back. | TC-PLT04-016-E01 (end-to-end), TC-PLT04-016-P01 (API) | Proposed |
| AC-US-PLT04-016-02 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call add, send again, unlock, change role or remove directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT04-016-S01 (security) | Proposed |
| AC-US-PLT04-016-03 (AC-SEC-PLT-08-02) | Given a role change or a removal, when it is saved, then the user's very next request gets the new rights and a removed user's sessions and refresh values stop working at once. | TC-PLT04-016-S02 (security) | Proposed |
| AC-US-PLT04-016-04 (AC-SEC-PLT-08-03) | Given two Super Administrators who each demote or remove the other at the same moment, when both requests arrive, then at least one active Super Administrator remains and the other request is refused. | TC-PLT04-016-S03 (security) | Proposed |
| AC-US-PLT04-016-05 (AC-SEC-PLT-08-04) | Given a request that sets a role other than the two listed, or a role for a different user than the one named, when it is sent, then it is refused; a user cannot raise their own role. | TC-PLT04-016-S04 (security) | Proposed |
| AC-US-PLT04-016-06 (AC-SEC-PLT-08-12) | Given an error inside the role or last-Super-Administrator check, when a change is requested, then it is refused with the standard error, never allowed. | TC-PLT04-016-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT04-016-P02 | alternative flow | API | The audit writer is down: the action is refused. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-PLT04-016-S06 | A06: No new library and no change to a default setting beyond EPIC-SEC-01 |  | `@owasp A06   (No new library and no change to a default setting beyond EPIC-SEC-01)` |
| TC-PLT04-016-S07 | A08: No file upload, no update path; the audit tamper detection is the AuditService of EPIC-SEC-01 |  | `@owasp A08   (No file upload, no update path; the audit tamper detection is the Audi)` |

#### Abuse cases for the routes of this epic

Routes: C-PLT04-01 GET /admin/v1/platform-users; C-PLT04-02 POST /admin/v1/platform-users; C-PLT04-03 POST /admin/v1/platform-users/{user_id}/resend-invitation; C-PLT04-04 POST /admin/v1/platform-users/{user_id}/unlock; C-PLT04-05 PATCH /admin/v1/platform-users/{user_id}; C-PLT04-06 DELETE /admin/v1/platform-users/{user_id}; C-PLT04-07 GET /admin/v1/platform-audit

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-PLT04-016-S08 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-PLT04-016-S09 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-PLT04-016-S10 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-PLT04-016-S11 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-PLT04-016-S12 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-PLT04-016-S13 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-PLT04-016-S14 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes | AC-SEC-PLT-08-01 | TC-PLT04-002-S01, TC-PLT04-003-S01, TC-PLT04-004-S01, TC-PLT04-005-S01, TC-PLT04-006-S01, TC-PLT04-014-S01, TC-PLT04-016-S01 | `@owasp A01 AC-SEC-PLT-08-01  (Only a Super Administrator may add, resend, unlock)` |
| A09 | The refusal of the same calls writes an audit entry (route, caller, result) | AC-SEC-PLT-08-01 | TC-PLT04-002-S01, TC-PLT04-003-S01, TC-PLT04-004-S01, TC-PLT04-005-S01, TC-PLT04-006-S01, TC-PLT04-014-S01, TC-PLT04-016-S01 | `@owasp A09 AC-SEC-PLT-08-01  (The refusal of the same calls writes an audit entr)` |
| A01 | A role change applies from the very next request; the role is read from the store every time | AC-SEC-PLT-08-02 | TC-PLT04-005-S02, TC-PLT04-006-S02, TC-PLT04-013-S01, TC-PLT04-016-S02 | `@owasp A01 AC-SEC-PLT-08-02  (A role change applies from the very next request; )` |
| A07 | A removed user sessions and refresh values stop working at once | AC-SEC-PLT-08-02 | TC-PLT04-005-S02, TC-PLT04-006-S02, TC-PLT04-013-S01, TC-PLT04-016-S02 | `@owasp A07 AC-SEC-PLT-08-02  (A removed user sessions and refresh values stop wo)` |
| A09 | Role change writes who, what, when, result | AC-SEC-PLT-08-02 | TC-PLT04-005-S02, TC-PLT04-006-S02, TC-PLT04-013-S01, TC-PLT04-016-S02 | `@owasp A09 AC-SEC-PLT-08-02  (Role change writes who, what, when, result)` |
| A04 | Two Super Administrators demoting or removing each other at once: rows locked, one active always remains | AC-SEC-PLT-08-03 | TC-PLT04-005-S03, TC-PLT04-006-S03, TC-PLT04-016-S03 | `@owasp A04 AC-SEC-PLT-08-03  (Two Super Administrators demoting or removing each)` |
| A01 | The last-Super-Administrator rule itself (locked accounts do not count) | AC-SEC-PLT-08-03 | TC-PLT04-005-S03, TC-PLT04-006-S03, TC-PLT04-016-S03 | `@owasp A01 AC-SEC-PLT-08-03  (The last-Super-Administrator rule itself (locked a)` |
| A01 | Role limited to the two values; the role body is for the user named in the path; nobody raises their own role | AC-SEC-PLT-08-04 | TC-PLT04-005-S04, TC-PLT04-012-S01, TC-PLT04-016-S04 | `@owasp A01 AC-SEC-PLT-08-04  (Role limited to the two values; the role body is f)` |
| A03 | Name, e-mail and role checked by type, length, format; used e-mail refused; plain text everywhere | AC-SEC-PLT-08-05 | TC-PLT04-002-S02, TC-PLT04-008-S01, TC-PLT04-009-S01 | `@owasp A03 AC-SEC-PLT-08-05  (Name, e-mail and role checked by type, length, for)` |
| A03 | Name and e-mail with markup, quotes or line breaks shown as text in the table | AC-SEC-PLT-08-05 | TC-PLT04-002-S02, TC-PLT04-008-S01, TC-PLT04-009-S01 | `@owasp A03 AC-SEC-PLT-08-05  (Name and e-mail with markup, quotes or line breaks)` |
| A04 | A double click or retry of Send invitation makes one user; repeated resends are limited | AC-SEC-PLT-08-06 | TC-PLT04-002-S03, TC-PLT04-003-S02, TC-PLT04-009-S02, TC-PLT04-010-S01 | `@owasp A04 AC-SEC-PLT-08-06  (A double click or retry of Send invitation makes o)` |
| A07 | Invitation is one-time, unguessable, expires, works only for the invited account (hash stored) | AC-SEC-PLT-08-07 | TC-PLT04-002-S04, TC-PLT04-003-S03, TC-PLT04-015-S01 | `@owasp A07 AC-SEC-PLT-08-07  (Invitation is one-time, unguessable, expires, work)` |
| A02 | Nobody, including the Super Administrator, sees the link or sets another password; the reply never carries it | AC-SEC-PLT-08-07 | TC-PLT04-002-S04, TC-PLT04-003-S03, TC-PLT04-015-S01 | `@owasp A02 AC-SEC-PLT-08-07  (Nobody, including the Super Administrator, sees th)` |
| A07 | Unlock leaves password and second factor unchanged, resets the failed count; unlocking a non-locked account has no effect | AC-SEC-PLT-08-08 | TC-PLT04-004-S02, TC-PLT04-015-S02 | `@owasp A07 AC-SEC-PLT-08-08  (Unlock leaves password and second factor unchanged)` |
| A09 | The unlock is logged with who and when | AC-SEC-PLT-08-08 | TC-PLT04-004-S02, TC-PLT04-015-S02 | `@owasp A09 AC-SEC-PLT-08-08  (The unlock is logged with who and when)` |
| A02 | The list holds name, e-mail, role and states only; e-mail masked in logs | AC-SEC-PLT-08-09 | TC-PLT04-001-S01 | `@owasp A02 AC-SEC-PLT-08-09  (The list holds name, e-mail, role and states only;)` |
| A09 | Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen | AC-SEC-PLT-08-10 | TC-PLT04-002-S05, TC-PLT04-003-S04, TC-PLT04-004-S03, TC-PLT04-005-S05, TC-PLT04-006-S04, TC-PLT04-007-S01 | `@owasp A09 AC-SEC-PLT-08-10  (Every add, resend, role change, removal, unlock an)` |
| A10 | The e-mail goes only to the typed address, with timeout and retries that wait longer and stop | AC-SEC-PLT-08-11 | TC-PLT04-002-S06, TC-PLT04-003-S05 | `@owasp A10 AC-SEC-PLT-08-11  (The e-mail goes only to the typed address, with ti)` |
| A05 | A slow or failing mail service gives the standard answer (503) without internal detail; the e-mail holds no password or secret | AC-SEC-PLT-08-11 | TC-PLT04-002-S06, TC-PLT04-003-S05 | `@owasp A05 AC-SEC-PLT-08-11  (A slow or failing mail service gives the standard )` |
| A04 | An error inside the role or last-Super-Administrator check refuses the change (never allows) | AC-SEC-PLT-08-12 | TC-PLT04-005-S06, TC-PLT04-006-S05, TC-PLT04-016-S05 | `@owasp A04 AC-SEC-PLT-08-12  (An error inside the role or last-Super-Administrat)` |
| A04 | A failure part-way through add or remove leaves nothing half done (one unit of work) | AC-SEC-PLT-08-13 | TC-PLT04-002-S07, TC-PLT04-006-S06 | `@owasp A04 AC-SEC-PLT-08-13  (A failure part-way through add or remove leaves no)` |
| A06 | No new library and no change to a default setting beyond EPIC-SEC-01 |  | TC-PLT04-016-S06 | `@owasp A06   (No new library and no change to a default setting )` |
| A08 | No file upload, no update path; the audit tamper detection is the AuditService of EPIC-SEC-01 |  | TC-PLT04-016-S07 | `@owasp A08   (No file upload, no update path; the audit tamper d)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| US-PLT04-008 | Add platform administrator (HF-PLT-08-platform-administrator-users.html) | TC-PLT04-008-K01 |
| US-PLT04-011 | Unlock account (HF-PLT-08-platform-administrator-users.html) | TC-PLT04-011-K01 |

