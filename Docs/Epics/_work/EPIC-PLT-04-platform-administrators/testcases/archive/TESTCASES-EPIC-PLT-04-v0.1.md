# Test cases - EPIC-PLT-04 User Stories - EPIC-PLT-04 Platform administrators (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 16 |
| Acceptance criteria | 78 |
| Criteria with at least one proposed case | 78 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 121 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 8 |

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

## US-PLT04-007 - Super Administrator: every platform administrator action is recorded and can be read

Type BE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-007-01 (AC-PLT-08-15) | Given any action of a platform administrator (sign-in, add, send again, unlock, role change, remove, and the actions on the other platform screens such as create tenant, suspend, limits and export), when it happens, then it is recorded with the user, the time and the action. | TC-PLT04-007-J01 (unit), TC-PLT04-007-P01 (API) | Proposed |
| AC-US-PLT04-007-02 (AC-PLT-08-16) | Given the recorded actions, when the Super Administrator wants to read them, then an audit view is available. No screen for this is drawn; the screen set has none (Appendix B). | TC-PLT04-007-J02 (unit), TC-PLT04-007-P02 (API) | Proposed |
| AC-US-PLT04-007-03 (AC-SEC-PLT-08-10) | Given an add, resend, role change, removal or unlock, or a refused attempt at any of them, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | TC-PLT04-007-S01 (security) | Proposed |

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

## US-PLT04-010 - Super Administrator sees an invitation that is pending and sends it again

Type FE | workflow W14 | screens PLT-08, PLT-08-pending

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-010-01 (AC-PLT-08-05) | Given an Invite pending row, when it is read, then it shows the date the invitation was sent to the address and that the one-time link is valid for 7 days, and offers Send again; sending again cancels the earlier link. | TC-PLT04-010-E01 (end-to-end), TC-PLT04-010-J01 (unit) | Proposed |
| AC-US-PLT04-010-02 (AC-PLT-08-06) | Given the invited person completes the invitation (EPIC-LGN-01), when they have set the password and registered the second factor, then the row shows Registered and Active. | TC-PLT04-010-E02 (end-to-end), TC-PLT04-010-J02 (unit) | Proposed |
| AC-US-PLT04-010-03 (AC-SEC-PLT-08-06) | Given Send again pressed twice (double click, retry), when the second arrives, then only the newest link works; repeated resends are limited and the page shows the limit message. | TC-PLT04-010-S01 (security) | Proposed |

## US-PLT04-011 - Super Administrator unlocks a locked colleague

Type FE | workflow W14 | screens PLT-08, PLT-08-unlock

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-011-01 (AC-PLT-08-08) | Given a Locked account, when the Super Administrator chooses Unlock, then a dialog says that unlocking does not change the password or the second factor; when it is confirmed, then the state becomes Active, the person can sign in with the same password and code, and the count of wrong attempts starts again at zero; when it is cancelled, nothing changes. | TC-PLT04-011-E01 (end-to-end), TC-PLT04-011-J01 (unit) | Proposed |

## US-PLT04-012 - Super Administrator changes the role of a colleague

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-012-01 (AC-PLT-08-09) | Given the last active Super Administrator (locked accounts do not count), when someone tries to change their role to View-only Support, then the change is refused, the role goes back, and the message 'This change is not allowed' says to make another administrator a Super Administrator first (decision P-D8). | TC-PLT04-012-E01 (end-to-end), TC-PLT04-012-J01 (unit) | Proposed |
| AC-US-PLT04-012-02 (AC-PLT-08-10) | Given a Super Administrator, when they change the role of another user in the table and confirm, then the new role applies from that user's next request. | TC-PLT04-012-E02 (end-to-end), TC-PLT04-012-J02 (unit) | Proposed |
| AC-US-PLT04-012-03 (AC-SEC-PLT-08-04) | Given a request that sets a role other than the two listed, or that carries a role for a different user than the one named, when the server refuses it, then the page shows the refusal and the role goes back; a user cannot raise their own role. | TC-PLT04-012-S01 (security) | Proposed |

## US-PLT04-013 - Super Administrator removes a colleague

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-013-01 (AC-PLT-08-09) | Given the last active Super Administrator (locked accounts do not count), when someone tries to remove them, then the change is refused, and the message 'This change is not allowed' says to make another administrator a Super Administrator first (decision P-D8). | TC-PLT04-013-E01 (end-to-end), TC-PLT04-013-J01 (unit) | Proposed |
| AC-US-PLT04-013-02 (AC-PLT-08-11) | Given a Super Administrator, when they choose Remove for another user and confirm, then that person can no longer sign in and their open sessions end. | TC-PLT04-013-E02 (end-to-end), TC-PLT04-013-J02 (unit) | Proposed |
| AC-US-PLT04-013-03 (AC-SEC-PLT-08-02) | Given a removal, when it is saved, then the removed user's very next request is refused and they are taken to sign-in. | TC-PLT04-013-S01 (security) | Proposed |

## US-PLT04-014 - Platform View-only Support reads the list but cannot manage administrators

Type FE | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-014-01 (AC-PLT-08-13) | Given a View-only Support user, when they open the page, then they see the list and a note that adding, unlocking and changing administrators are not available to their role; Add platform administrator, Unlock, Remove and Send again are not shown and the role lists are disabled (decision P-D7). | TC-PLT04-014-E01 (end-to-end), TC-PLT04-014-J01 (unit) | Proposed |
| AC-US-PLT04-014-02 (AC-SEC-PLT-08-01) | Given a user who is not a Platform Super Administrator, when they call add, send again, unlock, change role or remove directly, then the server refuses and the page shows the standard refusal message; the hidden button is not the control. | TC-PLT04-014-S01 (security) | Proposed |

## US-PLT04-015 - Invited and unlocked administrators complete sign-in through EPIC-LGN-01

Type INT | workflow W14 | screens PLT-08

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT04-015-01 (AC-PLT-08-06) | Given the invited person completes the invitation (EPIC-LGN-01), when they have set the password and registered the second factor, then the row shows Registered and Active. | TC-PLT04-015-E01 (end-to-end), TC-PLT04-015-P01 (API) | Proposed |
| AC-US-PLT04-015-02 (AC-PLT-08-08) | Given a Locked account that is unlocked, when the person signs in, then they can sign in with the same password and code and the count of wrong attempts starts again at zero. | TC-PLT04-015-E02 (end-to-end), TC-PLT04-015-P02 (API) | Proposed |
| AC-US-PLT04-015-03 (AC-SEC-PLT-08-07) | Given an invitation link, when it is used, then it works once, only for the invited account, and an earlier link stops working after Send again. | TC-PLT04-015-S01 (security) | Proposed |
| AC-US-PLT04-015-04 (AC-SEC-PLT-08-08) | Given an unlock, when it is done, then the password and the second-factor secret are unchanged. | TC-PLT04-015-S02 (security) | Proposed |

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

