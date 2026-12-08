# Test cases - EPIC-PLT-01 User Stories · EPIC-PLT-01 Tenant onboarding and lifecycle (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 79 |
| Criteria with at least one proposed case | 79 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 142 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 17 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT01-001 - Platform administrator reads the tenant list with search and status filter

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-001-01 (AC-PLT-04-01) | Given tenants exist, when a platform user calls the list, then every tenant is returned with name, code, delivery type, status (Active, Suspended or Offboarded) and last activity. | TC-PLT01-001-J01 (unit), TC-PLT01-001-P01 (API) | Proposed |
| AC-US-PLT01-001-02 (AC-PLT-04-02) | Given the list, when q holds part of a name or code, or status is given, then only matching tenants are returned; when nothing matches, the answer is an empty list. | TC-PLT01-001-J02 (unit), TC-PLT01-001-P02 (API) | Proposed |
| AC-US-PLT01-001-03 (AC-PLT-04-13) | Given a View-only Support user, when they call the list, then they can read it; the answer is the same list. | TC-PLT01-001-J03 (unit), TC-PLT01-001-P03 (API) | Proposed |
| AC-US-PLT01-001-04 (AC-PLT-04-15) | Given the Last activity field, when it is returned, then it holds the time of the tenant's most recent check or sign-in. The meaning is not defined in the FRD. | TC-PLT01-001-J04 (unit), TC-PLT01-001-P04 (API) | Proposed |
| AC-US-PLT01-001-05 (AC-PLT-05-09) | Given a new tenant, when the list is called, then it appears with status Active. | TC-PLT01-001-J05 (unit), TC-PLT01-001-P05 (API) | Proposed |
| AC-US-PLT01-001-06 (AC-SEC-PLT-04-09) | Given a search text or a status name that is not on the list, when it is sent, then the status is refused and the search text is treated as plain text (hostile strings do not change the query). | TC-PLT01-001-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-001-V01 | status: active, suspended or offboarded -> 400 VALIDATION_FAILED | Proposed |
| TC-PLT01-001-V02 | q: at most 100 characters -> 400 VALIDATION_FAILED | Proposed |

## US-PLT01-002 - Platform administrator creates a tenant with limits and a first administrator

Type BE | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-002-01 (AC-PLT-05-03) | Given a required field is empty or wrong, when the create call is sent, then the answer is a validation error that names every wrong field, and the tenant is not created. | TC-PLT01-002-J01 (unit), TC-PLT01-002-P01 (API) | Proposed |
| AC-US-PLT01-002-02 (AC-PLT-05-04) | Given a short code already used by another tenant, when the create call is sent, then the answer names that tenant and asks for another code; nothing is created (workflow W1). | TC-PLT01-002-J02 (unit), TC-PLT01-002-P02 (API) | Proposed |
| AC-US-PLT01-002-03 (AC-PLT-05-05) | Given valid values, when the create call is sent, then the tenant is created with the limits entered, the server issues a unique tenant identifier, creates the first administrator and sends the one-time invitation (valid 7 days) to the e-mail entered. | TC-PLT01-002-J03 (unit), TC-PLT01-002-P03 (API) | Proposed |
| AC-US-PLT01-002-04 (AC-PLT-05-10) | Given the starting limits, when they are saved, then they can be changed later on Tenant Limits and Features, and the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT01-002-J04 (unit), TC-PLT01-002-P04 (API) | Proposed |
| AC-US-PLT01-002-05 (AC-PLT-05-11) | Given a View-only Support user, when they send a create call directly, then it is refused (decision P-D7). | TC-PLT01-002-J05 (unit), TC-PLT01-002-P05 (API) | Proposed |
| AC-US-PLT01-002-06 (AC-SEC-PLT-05-01) | Given a user who is not a Platform Super Administrator, when they call create tenant directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT01-002-S01 (security) | Proposed |
| AC-US-PLT01-002-07 (AC-SEC-PLT-05-02) | Given a company name, contact, e-mail, short code, limits, deployment type or region with a wrong type, length, format or range (short code not letters and digits or longer than 8; limits not whole positive numbers; a region not on the list; a region sent for an on-premise tenant), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-PLT01-002-S02 (security) | Proposed |
| AC-US-PLT01-002-08 (AC-SEC-PLT-05-03) | Given hostile strings (quote, comment, markup) in any field, when they are saved, then they are kept as plain text, no query is altered, and they show as text in the list, on the result page and in the invitation. | TC-PLT01-002-S03 (security) | Proposed |
| AC-US-PLT01-002-09 (AC-SEC-PLT-05-04) | Given Create tenant sent twice (double click, retry, replay), when the second arrives, then it has no second effect: one tenant, one first administrator, one invitation; and when two requests with the same short code arrive together, only one succeeds. | TC-PLT01-002-S04 (security) | Proposed |
| AC-US-PLT01-002-10 (AC-SEC-PLT-05-05) | Given a creation in which a step fails (for example the first administrator cannot be created), when the failure happens, then the tenant and its limits are not left behind half-created and the administrator gets the standard error. | TC-PLT01-002-S05 (security) | Proposed |
| AC-US-PLT01-002-11 (AC-SEC-PLT-05-07) | Given the first administrator's name and e-mail, when they are stored, shown or logged, then they are shown only to platform roles and are masked or left out of logs; the invitation e-mail holds no password or secret. | TC-PLT01-002-S06 (security) | Proposed |
| AC-US-PLT01-002-12 (AC-SEC-PLT-05-10) | Given a tenant is created, when the action is complete, then an entry with who, when, the tenant identifier, the delivery type, the starting limits and the invitation result is written. | TC-PLT01-002-S07 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-002-V01 | short_code: letters and digits, 1 to 8 -> VALIDATION_FAILED naming the field | Proposed |
| TC-PLT01-002-V02 | region: required for cloud_hosted, absent for on_premise -> VALIDATION_FAILED | Proposed |
| TC-PLT01-002-V03 | requests_per_minute, monthly_allowance: whole positive numbers -> VALIDATION_FAILED | Proposed |
| TC-PLT01-002-V04 | first_admin_email: e-mail format, line breaks removed -> VALIDATION_FAILED | Proposed |

## US-PLT01-003 - First administrator's invitation is sent and can be sent again

Type BE | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-003-01 (AC-PLT-05-12) | Given the invitation cannot be sent, when the tenant is created, then the result says that the invitation was not sent and Send again is available through C-PLT01-06. This state is not drawn. | TC-PLT01-003-J01 (unit), TC-PLT01-003-P01 (API) | Proposed |
| AC-US-PLT01-003-02 (AC-SEC-PLT-05-06) | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after 7 days, can be used only for the invited account, and the Super Administrator never sees a password or link. | TC-PLT01-003-S01 (security) | Proposed |
| AC-US-PLT01-003-03 (AC-SEC-PLT-05-08) | Given the invitation e-mail, when it is sent, then it goes only to the address typed in the form with line breaks removed, a slow or failing mail service ends in a clear result without internal detail, and retries wait longer each time and stop after a stated number. | TC-PLT01-003-S02 (security) | Proposed |

## US-PLT01-004 - Platform administrator suspends and reactivates a tenant with a reason

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-004-01 (AC-PLT-04-03) | Given an Active tenant, when the Super Administrator confirms Suspend with a reason, then the status becomes Suspended and no data is deleted; the tenant's keys are refused at once with TENANT_SUSPENDED (checked end to end in US-PLT01-012). | TC-PLT01-004-J01 (unit), TC-PLT01-004-P01 (API) | Proposed |
| AC-US-PLT01-004-02 (AC-PLT-04-05) | Given a Suspended tenant, when the Super Administrator confirms Reactivate with a reason, then the status becomes Active and all employees and data are as they were. | TC-PLT01-004-J02 (unit), TC-PLT01-004-P02 (API) | Proposed |
| AC-US-PLT01-004-03 (AC-PLT-04-06) | Given a Suspend or Reactivate call with an empty reason, when it is sent, then it is refused with a validation error naming the reason and nothing changes. | TC-PLT01-004-J03 (unit), TC-PLT01-004-P03 (API) | Proposed |
| AC-US-PLT01-004-04 (AC-PLT-04-13) | Given a View-only Support user, when they call Suspend or Reactivate directly, then it is refused (decision P-D7). | TC-PLT01-004-J04 (unit), TC-PLT01-004-P04 (API) | Proposed |
| AC-US-PLT01-004-05 (AC-SEC-PLT-04-01) | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call suspend or reactivate directly on the API, then the server refuses with the standard error and writes an audit entry; hiding the buttons is not the control. | TC-PLT01-004-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-004-V01 | reason: 5 to 500 characters, plain text -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-PLT01-004-V02 | tenant_id: identifier format -> 404 NOT_FOUND | Proposed |

## US-PLT01-005 - Platform administrator offboards a tenant after a confirmation

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-005-01 (AC-PLT-04-08) | Given a reason and a confirm code equal to the tenant code, when the offboard call is sent, then the face templates and API keys of the tenant are deleted, the status becomes Offboarded, and the tenant's API calls are refused. | TC-PLT01-005-J01 (unit), TC-PLT01-005-P01 (API) | Proposed |
| AC-US-PLT01-005-02 (AC-PLT-04-09) | Given an offboard call whose confirm code does not match, when it is sent, then nothing is deleted and the status does not change (workflow W2). | TC-PLT01-005-J02 (unit), TC-PLT01-005-P02 (API) | Proposed |
| AC-US-PLT01-005-03 (AC-PLT-04-10) | Given an Offboarded tenant, when any status call is sent for it, then it is refused: no Suspend, Reactivate or Offboard is possible. | TC-PLT01-005-J03 (unit), TC-PLT01-005-P03 (API) | Proposed |
| AC-US-PLT01-005-04 (AC-PLT-04-11) | Given offboarding, when it completes, then the usage record of the tenant is kept for 12 months after offboarding (decision P-D5; ABC to confirm, Q-016). | TC-PLT01-005-J04 (unit), TC-PLT01-005-P04 (API) | Proposed |
| AC-US-PLT01-005-05 (AC-SEC-PLT-04-04) | Given an offboard request without a reason or without the matching tenant code, when it reaches the server, then it is refused and nothing is deleted, whatever the screen did. | TC-PLT01-005-S01 (security) | Proposed |
| AC-US-PLT01-005-06 (AC-SEC-PLT-04-05) | Given an offboarding in which one step fails (for example the key deletion), when the failure happens, then every earlier deletion of that action is undone, the status is not changed and the administrator gets the standard error. | TC-PLT01-005-S02 (security) | Proposed |
| AC-US-PLT01-005-07 (AC-SEC-PLT-04-07) | Given an offboarded tenant, when any role calls any route for its templates or keys, then nothing is returned; the face templates and keys no longer exist. | TC-PLT01-005-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-005-V01 | reason: 5 to 500 characters -> 400 VALIDATION_FAILED | Proposed |
| TC-PLT01-005-V02 | confirm_code: equal to the tenant code -> 400 VALIDATION_FAILED, nothing deleted | Proposed |

## US-PLT01-006 - Every status change follows the allowed steps and is recorded once

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-006-01 (AC-PLT-04-12) | Given any status change, when it is saved, then the change is recorded with who made it, when, the reason and the old and new status. | TC-PLT01-006-J01 (unit), TC-PLT01-006-P01 (API) | Proposed |
| AC-US-PLT01-006-02 (AC-SEC-PLT-04-02) | Given a tenant in any status, when a change that is not an allowed step is requested (Active to Suspended, Suspended to Active, Active or Suspended to Offboarded are allowed), then it is refused and the status is unchanged; an Offboarded tenant cannot be changed. | TC-PLT01-006-S01 (security) | Proposed |
| AC-US-PLT01-006-03 (AC-SEC-PLT-04-03) | Given a suspend or offboard sent twice (double click, retry), when the second arrives, then it has no second effect: one status change, one record, one deletion run. | TC-PLT01-006-S02 (security) | Proposed |
| AC-US-PLT01-006-04 (AC-SEC-PLT-04-06) | Given a tenant that was suspended or offboarded, when a call arrives with any of its keys, including a key held in the cache, then it is refused with the suspended reply from the next request on, for every key of the tenant. | TC-PLT01-006-S03 (security) | Proposed |
| AC-US-PLT01-006-05 (AC-SEC-PLT-04-08) | Given a reason with markup, quote characters or a very long text, when it is sent, then over-long or empty values are refused with the standard error, and what is accepted is shown only as text wherever it appears. | TC-PLT01-006-S04 (security) | Proposed |
| AC-US-PLT01-006-06 (AC-SEC-PLT-04-10) | Given a status change, when it happens or is refused, then an entry with who, what, when, the tenant, the old and new status, the reason and the result is written; the entry cannot be changed unseen. | TC-PLT01-006-S05 (security) | Proposed |
| AC-US-PLT01-006-07 (AC-SEC-PLT-04-11) | Given a tenant identifier that does not exist, when an action is sent for it, then the reply is the standard not-found error and no status changes. | TC-PLT01-006-S06 (security) | Proposed |
| AC-US-PLT01-006-08 (AC-SEC-PLT-04-12) | Given any failure of an action, when the server answers, then the body is the standard failure body without stack, query or path. | TC-PLT01-006-S07 (security) | Proposed |

## US-PLT01-007 - Platform user reads, searches and filters the tenant list

Type FE | workflow W2 | screens PLT-04 · HF-PLT-04-tenant-list-and-status.html#main, PLT-04 · HF-PLT-04-tenant-list-and-status.html#empty-list

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-007-01 (AC-PLT-04-01) | Given tenants exist, when the Super Administrator opens the list, then every tenant is shown with name, code, delivery type, status (Active, Suspended or Offboarded) and last activity. | TC-PLT01-007-E01 (end-to-end), TC-PLT01-007-J01 (unit) | Proposed |
| AC-US-PLT01-007-02 (AC-PLT-04-02) | Given the list, when the administrator types part of a name or code, or picks a status, then only matching tenants are shown; when nothing matches, the page says 'No tenants found' and offers Clear filter. | TC-PLT01-007-E02 (end-to-end), TC-PLT01-007-J02 (unit) | Proposed |
| AC-US-PLT01-007-03 (AC-PLT-04-10) | Given an Offboarded tenant, when the list is read, then it shows 'Data deleted' and offers no Suspend, Reactivate or Offboard for that tenant. | TC-PLT01-007-E03 (end-to-end), TC-PLT01-007-J03 (unit) | Proposed |
| AC-US-PLT01-007-04 (AC-PLT-04-13) | Given a View-only Support user, when they open the list, then they can read it and open Limits; Create tenant, Suspend, Reactivate and Offboard are not shown (decision P-D7). | TC-PLT01-007-E04 (end-to-end), TC-PLT01-007-J04 (unit) | Proposed |
| AC-US-PLT01-007-05 (AC-PLT-04-14) | Given a row, when the administrator chooses Limits, then Tenant Limits and Features opens for that tenant (decision P-D2). | TC-PLT01-007-E05 (end-to-end), TC-PLT01-007-J05 (unit) | Proposed |
| AC-US-PLT01-007-06 (AC-PLT-04-15) | Given the Last activity column, when it is shown, then it holds the time of the tenant's most recent check or sign-in. The meaning is not defined in the FRD. | TC-PLT01-007-E06 (end-to-end), TC-PLT01-007-J06 (unit) | Proposed |
| AC-US-PLT01-007-07 (AC-SEC-PLT-04-08) | Given a tenant name or reason that holds markup or quote characters, when it is shown anywhere on the page, then it is shown as text and nothing runs. | TC-PLT01-007-S01 (security) | Proposed |
| AC-US-PLT01-007-08 (AC-SEC-PLT-04-09) | Given a search text with quote, comment or markup characters, when it is typed, then it is sent as plain text and the list shows only matching tenants or 'No tenants found'. | TC-PLT01-007-S02 (security) | Proposed |

## US-PLT01-008 - Platform administrator suspends or reactivates a tenant in a reason dialog

Type FE | workflow W2 | screens PLT-04 · HF-PLT-04-tenant-list-and-status.html#suspend-dialog, PLT-04 · HF-PLT-04-tenant-list-and-status.html#main

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-008-01 (AC-PLT-04-03) | Given an Active tenant, when the Super Administrator chooses Suspend, gives a reason and confirms, then the status becomes Suspended and the row shows it; the dialog said that its API calls stop at once and nothing is deleted. | TC-PLT01-008-E01 (end-to-end), TC-PLT01-008-J01 (unit) | Proposed |
| AC-US-PLT01-008-02 (AC-PLT-04-05) | Given a Suspended tenant, when the Super Administrator chooses Reactivate, gives a reason and confirms, then the status becomes Active. | TC-PLT01-008-E02 (end-to-end), TC-PLT01-008-J02 (unit) | Proposed |
| AC-US-PLT01-008-03 (AC-PLT-04-06) | Given any Suspend, Reactivate or Offboard dialog, when the reason is empty and the action is confirmed, then the dialog stays open, marks the reason as required and nothing changes. | TC-PLT01-008-E03 (end-to-end), TC-PLT01-008-J03 (unit) | Proposed |
| AC-US-PLT01-008-04 (AC-SEC-PLT-04-03) | Given a suspend sent twice (double click, retry), when the second click arrives, then the dialog sends only one request, so there is one status change and one record. | TC-PLT01-008-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-008-V01 | Reason: not empty; 5 to 500 characters (suggested) -> Marked as required | Proposed |

## US-PLT01-009 - Platform administrator offboards a tenant by typing the tenant code

Type FE | workflow W2 | screens PLT-04 · HF-PLT-04-tenant-list-and-status.html#offboard-confirmation

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-009-01 (AC-PLT-04-07) | Given the Offboard dialog, when it opens, then it says the action cannot be undone, that face templates and API keys are deleted and that the usage record is kept for the agreed period, and it asks for the reason and for the tenant code to be typed. | TC-PLT01-009-E01 (end-to-end), TC-PLT01-009-J01 (unit) | Proposed |
| AC-US-PLT01-009-02 (AC-PLT-04-08) | Given the Offboard dialog, when the reason is given and the typed code equals the tenant code and the administrator confirms, then the row shows 'Data deleted' and offers no action. | TC-PLT01-009-E02 (end-to-end), TC-PLT01-009-J02 (unit) | Proposed |
| AC-US-PLT01-009-03 (AC-PLT-04-09) | Given the Offboard dialog, when it is cancelled or the typed code does not match, then nothing is deleted and the status does not change (workflow W2). | TC-PLT01-009-E03 (end-to-end), TC-PLT01-009-J03 (unit) | Proposed |
| AC-US-PLT01-009-04 (AC-SEC-PLT-04-04) | Given the Offboard dialog, when the reason is empty or the typed code does not equal the tenant code, then the confirm button stays off and, if a call is sent anyway, the server's refusal is shown and nothing is deleted. | TC-PLT01-009-S01 (security) | Proposed |
| AC-US-PLT01-009-05 (AC-SEC-PLT-04-05) | Given an offboarding in which one step fails, when the failure happens, then the dialog shows the standard error, the status is not changed and the row shows no 'Data deleted'. | TC-PLT01-009-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-009-V01 | Reason: not empty -> Marked as required | Proposed |
| TC-PLT01-009-V02 | Type the tenant code to confirm: equal to the tenant code -> Confirm stays off | Proposed |

## US-PLT01-010 - Platform administrator fills in the Create Tenant form

Type FE | workflow W1 | screens PLT-05 · HF-PLT-05-create-tenant.html#main, PLT-05 · HF-PLT-05-create-tenant.html#validation-errors, PLT-05 · HF-PLT-05-create-tenant.html#duplicate-short-code

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-010-01 (AC-PLT-05-01) | Given the Create Tenant form, when it opens, then it asks for company name, short code (letters and digits, up to 8), primary contact, deployment type (Cloud-hosted or On-premise), region, requests per minute per key, monthly check allowance, and the first administrator's name and e-mail. | TC-PLT01-010-E01 (end-to-end), TC-PLT01-010-J01 (unit) | Proposed |
| AC-US-PLT01-010-02 (AC-PLT-05-02) | Given the deployment type, when Cloud-hosted is chosen, then the region is required and offers India (Mumbai); when On-premise is chosen, the region is disabled and not required (decision P-D3). | TC-PLT01-010-E02 (end-to-end), TC-PLT01-010-J02 (unit) | Proposed |
| AC-US-PLT01-010-03 (AC-PLT-05-03) | Given a required field is empty or wrong, when Create tenant is pressed, then the page says 'Please correct the highlighted fields', marks each field with its message, and the tenant is not created. | TC-PLT01-010-E03 (end-to-end), TC-PLT01-010-J03 (unit) | Proposed |
| AC-US-PLT01-010-04 (AC-PLT-05-04) | Given a short code already used by another tenant, when Create tenant is pressed, then the page says the code is already used by that tenant and asks for another; nothing is created (workflow W1). | TC-PLT01-010-E04 (end-to-end), TC-PLT01-010-J04 (unit) | Proposed |
| AC-US-PLT01-010-05 (AC-PLT-05-10) | Given the starting limits, when they are saved, then they can be changed later on Tenant Limits and Features, and the form says that the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT01-010-E05 (end-to-end), TC-PLT01-010-J05 (unit) | Proposed |
| AC-US-PLT01-010-06 (AC-PLT-05-11) | Given a View-only Support user, when they look for Create Tenant, then the menu item and the button are not shown (decision P-D7). | TC-PLT01-010-E06 (end-to-end), TC-PLT01-010-J06 (unit) | Proposed |
| AC-US-PLT01-010-07 (AC-SEC-PLT-05-02) | Given a field with a wrong type, length, format or range, when it is sent, then the page shows the server's message named for that field and nothing is saved. | TC-PLT01-010-S01 (security) | Proposed |
| AC-US-PLT01-010-08 (AC-SEC-PLT-05-03) | Given hostile strings (quote, comment, markup) in any field, when they are typed and saved, then they are sent as plain text and show as text in the list, on the result page and in the invitation. | TC-PLT01-010-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-010-V01 | Company name: not empty -> Enter the company name. | Proposed |
| TC-PLT01-010-V02 | Short code: not empty, letters and digits, up to 8 -> Enter a short code. | Proposed |
| TC-PLT01-010-V03 | First administrator, name: not empty -> Enter the administrator name. | Proposed |
| TC-PLT01-010-V04 | First administrator, e-mail: valid e-mail -> Enter a valid e-mail address. | Proposed |

## US-PLT01-011 - Platform administrator sees the Tenant created result and can send the invitation again

Type FE | workflow W1 | screens PLT-05 · HF-PLT-05-create-tenant.html#tenant-created

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-011-01 (AC-PLT-05-06) | Given a tenant was created, when the result page opens, then it shows the identifier, the delivery and region, the e-mail the invitation went to and its validity, the three next steps, and offers Review limits and Back to Tenant List. | TC-PLT01-011-E01 (end-to-end), TC-PLT01-011-J01 (unit) | Proposed |
| AC-US-PLT01-011-02 (AC-PLT-05-12) | Given the invitation cannot be sent, when the tenant is created, then the result page says that the invitation was not sent and offers Send again. This state is not drawn. | TC-PLT01-011-E02 (end-to-end), TC-PLT01-011-J02 (unit) | Proposed |
| AC-US-PLT01-011-03 (AC-SEC-PLT-05-07) | Given the first administrator's name and e-mail, when they are shown, then they appear only on this platform page as text, and the page holds no password, link or secret. | TC-PLT01-011-S01 (security) | Proposed |

## US-PLT01-012 - A suspended or offboarded tenant's device calls are refused at once

Type INT | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-012-01 (AC-PLT-04-03) | Given an Active tenant, when the Super Administrator suspends it, then an API call with a key of that tenant is refused at once with TENANT_SUSPENDED and no data is deleted. | TC-PLT01-012-E01 (end-to-end), TC-PLT01-012-P01 (API) | Proposed |
| AC-US-PLT01-012-02 (AC-PLT-04-05) | Given a Suspended tenant, when it is reactivated, then API calls are allowed again and all employees and data are as they were. | TC-PLT01-012-E02 (end-to-end), TC-PLT01-012-P02 (API) | Proposed |
| AC-US-PLT01-012-03 (AC-PLT-04-08) | Given a completed offboarding, when a call arrives with a key of the tenant, then it is refused and the tenant's face templates and API keys no longer exist. | TC-PLT01-012-E03 (end-to-end), TC-PLT01-012-P03 (API) | Proposed |
| AC-US-PLT01-012-04 (AC-SEC-PLT-04-06) | Given a tenant that was suspended or offboarded, when a call arrives with any of its keys, including a key held in the cache, then it is refused with the suspended reply from the next request on, for every key of the tenant. | TC-PLT01-012-S01 (security) | Proposed |
| AC-US-PLT01-012-05 (AC-SEC-PLT-04-07) | Given an offboarded tenant, when any role calls any route for its templates or keys, then nothing is returned; the face templates and keys no longer exist. | TC-PLT01-012-S02 (security) | Proposed |

## US-PLT01-013 - Suspended tenant's administrators read but cannot change; first administrator completes the invitation

Type INT | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-013-01 (AC-PLT-04-04) | Given a Suspended tenant, when the administrators of that tenant sign in, then they can sign in, see a Suspended banner and read everything, and nothing can be changed (decision P-D4). | TC-PLT01-013-E01 (end-to-end), TC-PLT01-013-P01 (API) | Proposed |
| AC-US-PLT01-013-02 (AC-PLT-05-07) | Given the invitation, when the first administrator opens it, then they set a password and register the second factor (EPIC-LGN-01) and then reach the tenant console of their own tenant. | TC-PLT01-013-E02 (end-to-end), TC-PLT01-013-P02 (API) | Proposed |

## US-PLT01-014 - Tenant separation test pack for a newly created tenant

Type INT | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-014-01 (AC-PLT-05-08) | Given two tenants A and B, when the first administrator of B uses the console or when a request with a key of B names tenant A in its body, then only B's data is seen or used; A's employees, templates, logs and keys are not reachable. | TC-PLT01-014-E01 (end-to-end), TC-PLT01-014-P01 (API) | Proposed |
| AC-US-PLT01-014-02 (AC-SEC-PLT-05-09) | Given a user of tenant B, when they call any route with the identifier of tenant A, change an identifier in a request, or name tenant A in a body, then nothing of A is returned or changed and the attempt is logged; the tenant is taken from the credential only. | TC-PLT01-014-S01 (security) | Proposed |
| AC-US-PLT01-014-03 (AC-SEC-PLT-05-11) | Given the tenant identifier shown on the result page, when someone knows it, then it gives no access: access still needs a key or a signed-in user of that tenant. | TC-PLT01-014-S02 (security) | Proposed |

