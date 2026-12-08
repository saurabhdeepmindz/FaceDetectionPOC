# Test cases - EPIC-TEN-09 EPIC-TEN-09 Tenant users and roles - User stories (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 86 |
| Criteria with at least one proposed case | 86 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 135 |
| of which not tied to one criterion | 13 |
| of which proposed validation cases | 11 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN09-001 - List the users of the tenant

Type BE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-001.1 (AC-TEN-16-01) | Given an administrator, when the list is called, then each user of the tenant is returned with name, e-mail, role (Administrator or Viewer) and second-factor state (registered, not registered yet or pending). | TC-TEN09-001-J01 (unit), TC-TEN09-001-P01 (API) | Proposed |
| TEN09-001.2 (AC-TEN-16-08) | Given a signed-in user of tenant A, when the user list is returned, then it holds users of tenant A only. | TC-TEN09-001-J02 (unit), TC-TEN09-001-P02 (API) | Proposed |
| TEN09-001.3 (AC-TEN-16-09) | Given a user of tenant A who changes the address or an identifier to reach tenant B's page or user, when the request arrives, then nothing of tenant B is returned and the attempt is recorded. | TC-TEN09-001-J03 (unit), TC-TEN09-001-P03 (API) | Proposed |
| TEN09-001.4 (AC-SEC-TEN-16-01) | Given a signed-in user of tenant A, when they call the list with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-001-S01 (security) | Proposed |
| TEN09-001.5 (AC-SEC-TEN-16-03) | Given a Platform Super Admin or Platform Support user, when they call the list, then the server refuses them; platform users are managed through the platform routes only. | TC-TEN09-001-S02 (security) | Proposed |
| TEN09-001.6 (AC-SEC-TEN-16-14) | Given any reply or log of the list, when it is read, then it holds no password, no hash, no second-factor secret, no invitation link and no token; names and e-mails go only to users of the same tenant; the reply tells browsers not to store it. | TC-TEN09-001-S03 (security) | Proposed |
| TEN09-001.7 (AC-SEC-TEN-16-17) | Given any failure of the list, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN09-001-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-001-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-001-V01 | limit: 1 to 200 -> INVALID_REQUEST naming `limit` | Proposed |
| TC-TEN09-001-V02 | cursor: Opaque value issued by the server -> INVALID_REQUEST naming `cursor` | Proposed |

## US-TEN09-002 - Invite a colleague with a role

Type BE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-002.1 (AC-TEN-16-02) | Given a valid e-mail and a role, when the Administrator sends the invitation, then an invitation is sent by e-mail with a one-time link valid for 7 days and the reply gives the pending state with the end date. | TC-TEN09-002-J01 (unit), TC-TEN09-002-P01 (API) | Proposed |
| TEN09-002.2 (AC-TEN-16-03) | Given an e-mail that is empty or not an e-mail address, or a role that is missing, when it is sent to the server, then the server refuses it with a message naming the field and nothing is sent. | TC-TEN09-002-J02 (unit), TC-TEN09-002-P02 (API) | Proposed |
| TEN09-002.3 (AC-TEN-16-04) | Given the role value, when it is checked, then only Administrator and Viewer are accepted. | TC-TEN09-002-J03 (unit), TC-TEN09-002-P03 (API) | Proposed |
| TEN09-002.4 (AC-SEC-TEN-16-01) | Given a signed-in user of tenant A, when they call the invitation with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-002-S01 (security) | Proposed |
| TEN09-002.5 (AC-SEC-TEN-16-02) | Given a Viewer, when they call the invitation directly on the API (buttons hidden or not), then the server refuses it, nothing changes and the refusal is recorded. | TC-TEN09-002-S02 (security) | Proposed |
| TEN09-002.6 (AC-SEC-TEN-16-03) | Given a Platform Super Admin or Platform Support user, when they call the invitation, then the server refuses them; platform users are managed through the platform routes only. | TC-TEN09-002-S03 (security) | Proposed |
| TEN09-002.7 (AC-SEC-TEN-16-04) | Given an invitation, when the role is set, then only Administrator or Viewer of the inviter's own tenant can be set; a platform role, another tenant or any other value is refused by the server. | TC-TEN09-002-S04 (security) | Proposed |
| TEN09-002.8 (AC-SEC-TEN-16-05) | Given a user of the tenant, when they try to raise their own role or send an invitation with a role higher than their own, then the server refuses it. | TC-TEN09-002-S05 (security) | Proposed |
| TEN09-002.9 (AC-SEC-TEN-16-08) | Given an invitation link is produced, when it is stored, then it cannot be guessed (random and long), the stored form is a hash and not the link itself, and the link is written to no log and no reply. | TC-TEN09-002-S06 (security) | Proposed |
| TEN09-002.10 (AC-SEC-TEN-16-10) | Given an e-mail address that already has an account in another tenant, when an invitation is sent, then the reply to the Administrator is the same as for a new address and does not reveal whether the account exists elsewhere. | TC-TEN09-002-S07 (security) | Proposed |
| TEN09-002.11 (AC-SEC-TEN-16-11) | Given repeated invitations above the stated rate, when they are sent, then they are limited with the standard error and the wait time. | TC-TEN09-002-S08 (security) | Proposed |
| TEN09-002.12 (AC-SEC-TEN-16-12) | Given an e-mail with wrong format, over 254 characters, line-break characters, markup or hostile strings, or a role not on the list, when it is sent to the server, then it is refused with the standard error naming the field, nothing is saved and no e-mail leaves. | TC-TEN09-002-S09 (security) | Proposed |
| TEN09-002.13 (AC-SEC-TEN-16-13) | Given Send invitation replayed or pressed twice, when the second request arrives, then only one invitation is valid and one e-mail is sent. If any step fails, no user row, invitation row or audit entry of this call remains (rollback test). | TC-TEN09-002-S10 (security) | Proposed |
| TEN09-002.14 (AC-SEC-TEN-16-14) | Given any reply or log of the invitation, when it is read, then it holds no password, no hash, no second-factor secret, no invitation link and no token. | TC-TEN09-002-S11 (security) | Proposed |
| TEN09-002.15 (AC-SEC-TEN-16-15) | Given an invitation or a refused access, when it happens, then an audit entry records who, what, which user, when and result, and it cannot be changed by tenant users. | TC-TEN09-002-S12 (security) | Proposed |
| TEN09-002.16 (AC-SEC-TEN-16-16) | Given the e-mail service is slow or failing, when an invitation is sent, then the call times out, the Administrator is told it was not sent, no half invitation remains and no internal detail is returned. | TC-TEN09-002-S13 (security) | Proposed |
| TEN09-002.17 (AC-SEC-TEN-16-17) | Given any failure of the invitation route, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN09-002-S14 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-002-C02 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-002-V01 | email: Required; e-mail format; 1 to 254 characters; no line breaks; no markup -> INVALID_REQUEST naming `email` | Proposed |
| TC-TEN09-002-V02 | role: Required; Administrator or Viewer -> INVALID_REQUEST naming `role` | Proposed |
| TC-TEN09-002-V03 | any text: Plain text only -> Refused as invalid | Proposed |

## US-TEN09-003 - Send an invitation again

Type BE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-003.1 (AC-TEN-16-05) | Given a pending invitation, when the Administrator presses Send again, then a new link is sent and the earlier link no longer works. | TC-TEN09-003-J01 (unit), TC-TEN09-003-P01 (API) | Proposed |
| TEN09-003.2 (AC-SEC-TEN-16-01) | Given a signed-in user of tenant A, when they call the resend with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-003-S01 (security) | Proposed |
| TEN09-003.3 (AC-SEC-TEN-16-02) | Given a Viewer, when they call the resend directly on the API (buttons hidden or not), then the server refuses it, nothing changes and the refusal is recorded. | TC-TEN09-003-S02 (security) | Proposed |
| TEN09-003.4 (AC-SEC-TEN-16-03) | Given a Platform Super Admin or Platform Support user, when they call the resend, then the server refuses them; platform users are managed through the platform routes only. | TC-TEN09-003-S03 (security) | Proposed |
| TEN09-003.5 (AC-SEC-TEN-16-07) | Given an invitation link, when it is used after a newer link was sent, then it is refused with one message that does not say which case applies; a valid link works once only. | TC-TEN09-003-S04 (security) | Proposed |
| TEN09-003.6 (AC-SEC-TEN-16-11) | Given repeated resends above the stated rate, when they are sent, then they are limited with the standard error and the wait time. | TC-TEN09-003-S05 (security) | Proposed |
| TEN09-003.7 (AC-SEC-TEN-16-13) | Given Send again pressed twice or replayed, when the second request arrives, then only one new link is valid and one e-mail is sent; a cancelled or used invitation cannot be made valid again. If any step fails the earlier link stays and nothing changes (rollback test). | TC-TEN09-003-S06 (security) | Proposed |
| TEN09-003.8 (AC-SEC-TEN-16-14) | Given any reply or log of the resend, when it is read, then it holds no invitation link, no token and no hash. | TC-TEN09-003-S07 (security) | Proposed |
| TEN09-003.9 (AC-SEC-TEN-16-15) | Given a resend or a refused access, when it happens, then an audit entry records who, what, which user, when and result. | TC-TEN09-003-S08 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-003-C03 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-003-V01 | id (path): A user of the caller's tenant with a pending invitation -> NOT_FOUND or INVALID_REQUEST | Proposed |

## US-TEN09-004 - Cancel an invitation

Type BE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-004.1 (AC-TEN-16-06) | Given a pending invitation, when the Administrator presses Cancel invitation, then the link no longer works and the pending row goes. | TC-TEN09-004-J01 (unit), TC-TEN09-004-P01 (API) | Proposed |
| TEN09-004.2 (AC-SEC-TEN-16-01) | Given a signed-in user of tenant A, when they call the cancel with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is returned or changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. Uses `tenant_scope_service.py`. | TC-TEN09-004-S01 (security) | Proposed |
| TEN09-004.3 (AC-SEC-TEN-16-02) | Given a Viewer, when they call the cancel directly on the API (buttons hidden or not), then the server refuses it, nothing changes and the refusal is recorded. | TC-TEN09-004-S02 (security) | Proposed |
| TEN09-004.4 (AC-SEC-TEN-16-03) | Given a Platform Super Admin or Platform Support user, when they call the cancel, then the server refuses them; platform users are managed through the platform routes only. | TC-TEN09-004-S03 (security) | Proposed |
| TEN09-004.5 (AC-SEC-TEN-16-13) | Given Cancel invitation pressed twice or replayed, when the second request arrives, then the result is the same and a cancelled invitation cannot be made valid again. | TC-TEN09-004-S04 (security) | Proposed |
| TEN09-004.6 (AC-SEC-TEN-16-15) | Given a cancel or a refused access, when it happens, then an audit entry records who, what, which user, when and result. | TC-TEN09-004-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-004-C04 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-004-V01 | id (path): A user of the caller's tenant with a pending invitation -> NOT_FOUND or INVALID_REQUEST | Proposed |

## US-TEN09-005 - Approve a second-factor re-registration

Type BE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-005.1 (AC-TEN-16-10) | Given a named user of the tenant, when an Administrator of the same tenant calls the reset, then the user's current authenticator stops working at once and the user sets up the authenticator again at the next sign-in (the reset itself is FR-006.4 of EPIC-LGN-01). | TC-TEN09-005-J01 (unit), TC-TEN09-005-P01 (API) | Proposed |
| TEN09-005.2 (AC-SEC-TEN-16-01) | Given a signed-in user of tenant A, when they call the reset with another tenant's user identifier or tenant identifier in the request, then nothing of tenant B is changed, the standard error is returned and the attempt is recorded; the tenant is always taken from the session. | TC-TEN09-005-S01 (security) | Proposed |
| TEN09-005.3 (AC-SEC-TEN-16-06) | Given a re-registration of a second factor, when it is requested by a Viewer, by a user of another tenant or by a platform user, then it is refused; only an Administrator of the same tenant can approve it. | TC-TEN09-005-S02 (security) | Proposed |
| TEN09-005.4 (AC-SEC-TEN-16-09) | Given an approved reset, when the user then signs in with the old authenticator code or an old session, then the old second factor is refused at once and the user must register again. If any step fails the old factor stays and nothing changes (rollback test). | TC-TEN09-005-S03 (security) | Proposed |
| TEN09-005.5 (AC-SEC-TEN-16-11) | Given repeated resets above the stated rate, when they are sent, then they are limited with the standard error and the wait time. | TC-TEN09-005-S04 (security) | Proposed |
| TEN09-005.6 (AC-SEC-TEN-16-14) | Given any reply or log of the reset, when it is read, then it holds no second-factor secret, no hash and no token. | TC-TEN09-005-S05 (security) | Proposed |
| TEN09-005.7 (AC-SEC-TEN-16-15) | Given an approved reset or a refused access, when it happens, then an audit entry records who, what, which user, when and result. | TC-TEN09-005-S06 (security) | Proposed |
| TEN09-005.8 (AC-SEC-TEN-16-17) | Given any failure of the reset route, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN09-005-S07 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-005-C05 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-005-V01 | id (path): A user of the caller's tenant -> NOT_FOUND | Proposed |

## US-TEN09-006 - Use an invitation link once

Type BE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-006.1 (AC-TEN-16-07) | Given an invited person who opens the link in time, when they redeem it and then set a password and register the second factor, then their row shows Registered and they have the role the Administrator chose. | TC-TEN09-006-J01 (unit), TC-TEN09-006-P01 (API) | Proposed |
| TEN09-006.2 (AC-SEC-TEN-16-07) | Given an invitation link, when it is used a second time, after 7 days (clock test), after being cancelled or after a newer link was sent, then it is refused with one message that does not say which case applies; a valid link works once only. | TC-TEN09-006-S01 (security) | Proposed |
| TEN09-006.3 (AC-SEC-TEN-16-08) | Given an invitation link is checked, when the token arrives, then it is compared by its hash, it is never written to a log or a reply, and a guessed token is refused with the same one message. | TC-TEN09-006-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-006-C06 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-006-V01 | token: Required; length as issued; plain text -> The one message INVALID_LINK | Proposed |

## US-TEN09-007 - Invitation e-mail through the e-mail service

Type INT | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-007.1 (AC-TEN-16-02) | Given a valid invitation, when it is sent, then the e-mail with the one-time link valid for 7 days leaves through the e-mail service and the link appears in no log. | TC-TEN09-007-E01 (end-to-end), TC-TEN09-007-P01 (API) | Proposed |
| TEN09-007.2 (AC-SEC-TEN-16-16) | Given the e-mail service is slow or failing, when an invitation is sent, then the call times out, the Administrator is told it was not sent, no half invitation remains and no internal detail is returned. | TC-TEN09-007-S01 (security) | Proposed |

## US-TEN09-008 - First sign-in from the invitation and effect of the reset

Type INT | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-008.1 (AC-TEN-16-07) | Given an invited person who opens the link in time, when they set a password and register the second factor on the sign-in screen, then their row shows Registered and they have the role the Administrator chose. | TC-TEN09-008-E01 (end-to-end), TC-TEN09-008-P01 (API) | Proposed |
| TEN09-008.2 (AC-TEN-16-10) | Given the Re-register second factor dialog was approved for a named user, when the user next signs in, then the old authenticator is refused and the user sets up the authenticator again. | TC-TEN09-008-E02 (end-to-end), TC-TEN09-008-P02 (API) | Proposed |
| TEN09-008.3 (AC-SEC-TEN-16-07) | Given an invitation link, when it is used a second time after the first sign-in, then it is refused with one message. | TC-TEN09-008-S01 (security) | Proposed |
| TEN09-008.4 (AC-SEC-TEN-16-09) | Given an approved reset, when the user signs in with the old authenticator code or an old session, then it is refused at once and the user must register again. | TC-TEN09-008-S02 (security) | Proposed |

## US-TEN09-009 - Users and roles test pack: tenant isolation and role matrix

Type INT | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-009.1 (AC-TEN-16-11) | Given a Viewer, when they use the console, then they read Dashboard, Usage, Audit log and Accuracy and speed and change nothing; the other menu items, including this page, are hidden (T-D9). | TC-TEN09-009-E01 (end-to-end), TC-TEN09-009-P01 (API) | Proposed |
| TEN09-009.2 (AC-SEC-TEN-16-01) | Given users of two tenants, when each calls the list, invite, resend, cancel and reset with the other tenant's identifiers, then nothing of the other tenant is returned or changed and every attempt is recorded. | TC-TEN09-009-S01 (security) | Proposed |
| TEN09-009.3 (AC-SEC-TEN-16-02) | Given a Viewer, when every write route of this epic is called directly, then every call is refused and nothing changes. | TC-TEN09-009-S02 (security) | Proposed |
| TEN09-009.4 (AC-SEC-TEN-16-03) | Given a Platform Super Admin and a Platform Support user, when they call every tenant user route, then every call is refused. | TC-TEN09-009-S03 (security) | Proposed |
| TEN09-009.5 (AC-SEC-TEN-16-05) | Given an Administrator and a Viewer, when each tries to raise their own role or invite a platform role, then the server refuses it. | TC-TEN09-009-S04 (security) | Proposed |
| TEN09-009.6 (AC-SEC-TEN-16-18) | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; this epic adds no new library. | TC-TEN09-009-S05 (security) | Proposed |

## US-TEN09-010 - User table with role and second-factor state

Type FE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens TEN-16 Tenant Users and Roles (HF-TEN-16-tenant-users-and-roles.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-010.1 (AC-TEN-16-01) | Given an administrator, when they open Tenant Users and Roles, then the table lists each user of the tenant with name, e-mail, role (Administrator or Viewer) and second-factor state (Registered, Not registered yet or Pending). | TC-TEN09-010-E01 (end-to-end), TC-TEN09-010-J01 (unit) | Proposed |
| TEN09-010.2 (AC-TEN-16-08) | Given a signed-in user of tenant A, when the user table is shown, then it lists users of tenant A only. | TC-TEN09-010-E02 (end-to-end), TC-TEN09-010-J02 (unit) | Proposed |
| TEN09-010.3 (AC-TEN-16-09) | Given a user of tenant A who changes the address or an identifier to reach tenant B's page or user, when the server refuses it, then the page shows nothing of tenant B and a plain message. | TC-TEN09-010-E03 (end-to-end), TC-TEN09-010-J03 (unit) | Proposed |
| TEN09-010.4 (AC-SEC-TEN-16-12) | Given names and e-mails from the server, when they are shown, then they are shown as text and never as markup. | TC-TEN09-010-S01 (security) | Proposed |
| TEN09-010.5 (AC-SEC-TEN-16-17) | Given any failure of the list, when the page shows it, then only the plain message and the request id are shown, never a stack, query or path. | TC-TEN09-010-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-010-C01 | contract | Proposed |

## US-TEN09-011 - Invite a colleague dialog

Type FE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens TEN-16 Tenant Users and Roles (HF-TEN-16-tenant-users-and-roles.html, state dialog Invite a colleague)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-011.1 (AC-TEN-16-02) | Given the Invite a colleague dialog, when the administrator enters a valid e-mail, chooses a role and presses Send invitation, then the page shows the pending state naming the invited person and the end date. | TC-TEN09-011-E01 (end-to-end), TC-TEN09-011-J01 (unit) | Proposed |
| TEN09-011.2 (AC-TEN-16-03) | Given the dialog, when the e-mail is empty or not an e-mail address, or the role is not chosen, then the dialog shows a message beside the field and nothing is sent. | TC-TEN09-011-E02 (end-to-end), TC-TEN09-011-J02 (unit) | Proposed |
| TEN09-011.3 (AC-TEN-16-04) | Given the role list, when the administrator opens it, then only Administrator and Viewer are offered, and Viewer is preselected. | TC-TEN09-011-E03 (end-to-end), TC-TEN09-011-J03 (unit) | Proposed |
| TEN09-011.4 (AC-SEC-TEN-16-10) | Given an e-mail that has an account in another tenant, when the invitation is sent, then the page shows the same message as for a new e-mail and says nothing about other tenants. | TC-TEN09-011-S01 (security) | Proposed |
| TEN09-011.5 (AC-SEC-TEN-16-11) | Given repeated invitations above the rate, when the server limits them, then the dialog shows the standard message with the wait time and Send invitation stays off until it ends. | TC-TEN09-011-S02 (security) | Proposed |
| TEN09-011.6 (AC-SEC-TEN-16-12) | Given an e-mail with line breaks, markup or hostile text, when the server refuses it, then the dialog shows the message naming the field and shows what was typed as text only. | TC-TEN09-011-S03 (security) | Proposed |
| TEN09-011.7 (AC-SEC-TEN-16-13) | Given Send invitation pressed twice, when the first call is running, then the button is off and one call only is sent. | TC-TEN09-011-S04 (security) | Proposed |
| TEN09-011.8 (AC-SEC-TEN-16-16) | Given the e-mail service failed, when the server answers, then the dialog says the invitation was not sent, shows no internal detail and the Administrator may try again. | TC-TEN09-011-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-011-C02 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN09-011-V01 | E-mail: Required, e-mail format, 254 characters (comfort check; the server checks again) -> Message beside the field | Proposed |
| TC-TEN09-011-V02 | Role: Required, one of the two -> Message beside the field | Proposed |

## US-TEN09-012 - Pending invitation: banner, Send again, Cancel invitation

Type FE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens TEN-16 Tenant Users and Roles (HF-TEN-16-tenant-users-and-roles.html, state invite pending)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-012.1 (AC-TEN-16-05) | Given a pending invitation, when the administrator presses Send again, then the page says a new link was sent and the earlier link no longer works. | TC-TEN09-012-E01 (end-to-end), TC-TEN09-012-J01 (unit) | Proposed |
| TEN09-012.2 (AC-TEN-16-06) | Given a pending invitation, when the administrator presses Cancel invitation, then the pending row goes and the banner goes. | TC-TEN09-012-E02 (end-to-end), TC-TEN09-012-J02 (unit) | Proposed |
| TEN09-012.3 (AC-SEC-TEN-16-11) | Given repeated Send again presses above the rate, when the server limits them, then the page shows the standard message with the wait time. | TC-TEN09-012-S01 (security) | Proposed |
| TEN09-012.4 (AC-SEC-TEN-16-13) | Given Send again or Cancel invitation pressed twice, when the first call is running, then the buttons are off and one call only is sent. | TC-TEN09-012-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-012-C01 | contract | Proposed |
| TC-TEN09-012-C03 | contract | Proposed |
| TC-TEN09-012-C04 | contract | Proposed |

## US-TEN09-013 - Re-register second factor dialog

Type FE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens TEN-16 Tenant Users and Roles (HF-TEN-16-tenant-users-and-roles.html, state dialog Re-register second factor)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-013.1 (AC-TEN-16-10) | Given the Re-register second factor dialog for a named user, when an Administrator of the same tenant presses Approve reset, then the page says the user's current authenticator stops working at once and the user sets up the authenticator again at the next sign-in. | TC-TEN09-013-E01 (end-to-end), TC-TEN09-013-J01 (unit) | Proposed |
| TEN09-013.2 (AC-SEC-TEN-16-06) | Given the server refuses the reset (Viewer, user of another tenant or platform user), when the dialog receives the refusal, then it shows a plain message and nothing changes in the table. | TC-TEN09-013-S01 (security) | Proposed |
| TEN09-013.3 (AC-SEC-TEN-16-11) | Given repeated resets above the rate, when the server limits them, then the dialog shows the standard message with the wait time. | TC-TEN09-013-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-013-C05 | contract | Proposed |

## US-TEN09-014 - Roles note, read-only view for a Viewer and end of session

Type FE | workflow W16 Invite colleagues and read the dashboard (with W3 step 2, first sign-in) | screens TEN-16 Tenant Users and Roles (HF-TEN-16-tenant-users-and-roles.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN09-014.1 (AC-TEN-16-11) | Given a Viewer who reaches the page, when it is shown, then the notice You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9). is shown and the buttons Invite user, Re-register second factor, Send again and Cancel invitation are hidden; the menu hides this page. | TC-TEN09-014-E01 (end-to-end), TC-TEN09-014-J01 (unit) | Proposed |
| TEN09-014.2 (AC-TEN-16-12) | Given the roles note on the page, when it is read, then it says: Administrator changes settings. Viewer reads Dashboard, Usage, Audit log and Accuracy and speed, and changes nothing; the other menu items are hidden for a Viewer (T-D9). | TC-TEN09-014-E02 (end-to-end), TC-TEN09-014-J02 (unit) | Proposed |
| TEN09-014.3 (AC-SEC-TEN-16-02) | Given a Viewer whose direct call to an action is refused by the server, when the page receives the refusal, then it shows a plain message and nothing changes. | TC-TEN09-014-S01 (security) | Proposed |
| TEN09-014.4 (AC-SEC-TEN-16-03) | Given a platform user reaches the page, when the server refuses the calls, then the page shows a plain message that platform users are managed on the platform pages, and no tenant user. | TC-TEN09-014-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN09-014-C01 | contract | Proposed |

