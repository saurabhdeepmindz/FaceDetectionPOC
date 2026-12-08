# Test cases - EPIC-TEN-02 User Stories - EPIC-TEN-02 Employee list (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 12 |
| Acceptance criteria | 62 |
| Criteria with at least one proposed case | 62 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 104 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 12 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN02-001 - Tenant Admin or Viewer lists, searches and filters employees (server)

Type BE | workflow W15 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-001-A1 (AC-TEN-09-01) | Given the tenant has enrolled employees, when a Tenant Admin or Viewer calls the list, then the reply holds employee ID, name, group and state of that tenant's employees only, with the number shown and the total number of employees for the footer. | TC-TEN02-001-J01 (unit), TC-TEN02-001-P01 (API) | Proposed |
| TEN02-001-A2 (AC-TEN-09-02) | Given the list call with a search text, when it names an ID, a name or a group name, then only matching employees of the tenant are returned; with no match the reply is an empty list with the total, not an error. | TC-TEN02-001-J02 (unit), TC-TEN02-001-P02 (API) | Proposed |
| TEN02-001-A3 (AC-TEN-09-03) | Given the group filter, when a group is named, then only employees of that group are returned; without a group all groups are returned. | TC-TEN02-001-J03 (unit), TC-TEN02-001-P03 (API) | Proposed |
| TEN02-001-A4 (AC-TEN-09-04) | Given any list reply, when it is inspected, then it contains no face template, face image or face vector. | TC-TEN02-001-J04 (unit), TC-TEN02-001-P04 (API) | Proposed |
| TEN02-001-A5 (AC-TEN-09-15) | Given a tenant with many employees, when the next page is asked with the cursor of the earlier reply, then the next employees come in the same order with the same search and filters. | TC-TEN02-001-J05 (unit), TC-TEN02-001-P05 (API) | Proposed |
| TEN02-001-A6 (AC-TEN-09-16) | Given the state filter, when Active or Deactivated is named, then only employees in that state are returned. | TC-TEN02-001-J06 (unit), TC-TEN02-001-P06 (API) | Proposed |
| TEN02-001-A7 (AC-SEC-TEN-09-01) | Given a signed-in user of tenant A, when they change an employee ID or group in a list call to one that belongs to tenant B, then nothing of tenant B is returned and the answer is the standard refusal. | TC-TEN02-001-S01 (security) | Proposed |
| TEN02-001-A8 (AC-SEC-TEN-09-03) | Given a call with no valid sign-in, when it asks for the employee list, then it is refused with the standard error and no employee data is returned. | TC-TEN02-001-S02 (security) | Proposed |
| TEN02-001-A9 (AC-SEC-TEN-09-04) | Given any reply of the list call, or a log line written for it, when it is inspected, then it holds no face template, image or vector, and names and IDs are masked in logs. | TC-TEN02-001-S03 (security) | Proposed |
| TEN02-001-A10 (AC-SEC-TEN-09-05) | Given a reply that carries employee names and IDs (personal data), when it is returned, then it tells browsers and proxies not to store it. | TC-TEN02-001-S04 (security) | Proposed |
| TEN02-001-A11 (AC-SEC-TEN-09-06) | Given hostile strings (quote, comment marker, statement separator) in the search box, or a sort or filter name that is not on the allowed list, when they are sent, then they are handled as plain text or refused, and no query is altered. | TC-TEN02-001-S05 (security) | Proposed |
| TEN02-001-A12 (AC-SEC-TEN-09-10) | Given a page size or number of calls beyond the stated limit, when it is sent, then it is limited or refused with the standard error. | TC-TEN02-001-S06 (security) | Proposed |
| TEN02-001-A13 (AC-SEC-TEN-09-13) | Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they call a tenant's employee list, then it is refused unless the owner decides otherwise. | TC-TEN02-001-S07 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN02-001-V01 | q: 0 to 100 characters, plain text -> Longer text refused | Proposed |
| TC-TEN02-001-V02 | state: all, active or deactivated -> Other value refused | Proposed |
| TC-TEN02-001-V03 | limit: 1 to 200, default 50 -> Above 200 refused or cut to 200 | Proposed |
| TC-TEN02-001-V04 | sort: employee_id or name, asc or desc -> Other value refused | Proposed |

## US-TEN02-002 - Tenant Admin changes an employee's name, group and custom details (server)

Type BE | workflow W15 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-002-A1 (AC-TEN-09-06) | Given valid values, when the Tenant Admin saves, then the employee's name, group and custom details are updated, the list returns them, and the change is recorded in the audit log. The employee row and the audit entry are written together; if one cannot be written, neither is. | TC-TEN02-002-J01 (unit), TC-TEN02-002-P01 (API) | Proposed |
| TEN02-002-A2 (AC-TEN-09-07) | Given the group choice, when the edit names a group, then only a group of the tenant is accepted, and the employee keeps the employee ID. | TC-TEN02-002-J02 (unit), TC-TEN02-002-P02 (API) | Proposed |
| TEN02-002-A3 (AC-TEN-09-04) | Given any edit reply, when it is shown, then it never contains a face template, a face image or a face vector. | TC-TEN02-002-J03 (unit), TC-TEN02-002-P03 (API) | Proposed |
| TEN02-002-A4 (AC-SEC-TEN-09-01) | Given a signed-in user of tenant A, when they change an employee ID or group in an edit call to one that belongs to tenant B, then nothing of tenant B is changed and the answer is the standard refusal. | TC-TEN02-002-S01 (security) | Proposed |
| TEN02-002-A5 (AC-SEC-TEN-09-02) | Given a Viewer (20002), when they call edit directly on the API (the buttons are hidden), then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN02-002-S02 (security) | Proposed |
| TEN02-002-A6 (AC-SEC-TEN-09-04) | Given any reply of the edit call, or a log line written for it, when it is inspected, then it holds no face template, image or vector, and names and IDs are masked in logs. | TC-TEN02-002-S03 (security) | Proposed |
| TEN02-002-A7 (AC-SEC-TEN-09-07) | Given a name, group or custom-detail value with the wrong type, too long, or holding markup or script, when it is saved, then the server refuses the wrong values naming the field, saves nothing, and markup that is stored is later shown as plain text. | TC-TEN02-002-S04 (security) | Proposed |
| TEN02-002-A8 (AC-SEC-TEN-09-08) | Given an edit that names a group of another tenant or a group that does not exist, when it is sent, then it is refused and the employee keeps the earlier group. | TC-TEN02-002-S05 (security) | Proposed |
| TEN02-002-A9 (AC-SEC-TEN-09-11) | Given an edit, when it happens (also when refused), then an entry with who, what, when and result is written to the audit log, without the face data. | TC-TEN02-002-S06 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN02-002-V01 | name: Required, 1 to 100 characters, no markup -> VALIDATION_FAILED naming `name` | Proposed |
| TC-TEN02-002-V02 | group_id: Required, a group of the tenant -> VALIDATION_FAILED naming `group_id` | Proposed |
| TC-TEN02-002-V03 | custom_details: 0 to 500 characters, plain text -> VALIDATION_FAILED naming `custom_details` | Proposed |

## US-TEN02-003 - Tenant Admin deactivates or reactivates an employee (server)

Type BE | workflow W15 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-003-A1 (AC-TEN-09-08) | Given an active employee, when the Tenant Admin sends Deactivate, then the state becomes Deactivated, the face data and records are kept, and the change is recorded in the audit log. The state change and the audit entry are written together or not at all. | TC-TEN02-003-J01 (unit), TC-TEN02-003-P01 (API) | Proposed |
| TEN02-003-A2 (AC-TEN-09-09) | Given a deactivated employee, when the Tenant Admin sends Reactivate, then the state becomes Active and the employee can be recognised again. | TC-TEN02-003-J02 (unit), TC-TEN02-003-P02 (API) | Proposed |
| TEN02-003-A3 (AC-SEC-TEN-09-01) | Given a signed-in user of tenant A, when they change an employee ID in a deactivate or reactivate call to one that belongs to tenant B, then nothing of tenant B is changed and the answer is the standard refusal. | TC-TEN02-003-S01 (security) | Proposed |
| TEN02-003-A4 (AC-SEC-TEN-09-02) | Given a Viewer (20002), when they call deactivate or reactivate directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN02-003-S02 (security) | Proposed |
| TEN02-003-A5 (AC-SEC-TEN-09-09) | Given Deactivate sent twice, or Reactivate on an employee that is already active, when the repeat arrives, then it has no second effect or is refused, and the state is not changed wrongly. | TC-TEN02-003-S03 (security) | Proposed |
| TEN02-003-A6 (AC-SEC-TEN-09-11) | Given a deactivation or reactivation, when it happens (also when refused), then an entry with who, what, when and result is written to the audit log, without the face data. | TC-TEN02-003-S04 (security) | Proposed |

## US-TEN02-004 - Tenant Admin starts the permanent removal of an employee's face data (server entry)

Type BE | workflow W9 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-004-A1 (AC-TEN-09-12) | Given a delete request with a reason, when the Tenant Admin confirms, then the deletion of FR-027 is started for this tenant only and the reply states the result; the rules of the deletion belong to EPIC-API-07. | TC-TEN02-004-J01 (unit), TC-TEN02-004-P01 (API) | Proposed |
| TEN02-004-A2 (AC-SEC-TEN-09-01) | Given a signed-in user of tenant A, when they change an employee ID in a delete call to one that belongs to tenant B, then nothing of tenant B is changed and the answer is the standard refusal. | TC-TEN02-004-S01 (security) | Proposed |
| TEN02-004-A3 (AC-SEC-TEN-09-02) | Given a Viewer (20002), when they call delete directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN02-004-S02 (security) | Proposed |
| TEN02-004-A4 (AC-SEC-TEN-09-11) | Given a face-data deletion, when it happens (also when refused), then an entry with who, what, when and result is written to the audit log, without the face data. | TC-TEN02-004-S03 (security) | Proposed |
| TEN02-004-A5 (AC-SEC-TEN-09-12) | Given the delete dialog, when it is confirmed without a reason, then the server refuses it; with a reason, the reason is stored in the audit entry together with the user and time. | TC-TEN02-004-S04 (security) | Proposed |

## US-TEN02-005 - Tenant Admin or Viewer finds employees with search, filters and paging

Type FE | workflow W15 | screens TEN-09 Employee List (WF-09)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-005-A1 (AC-TEN-09-01) | Given the tenant has enrolled employees, when a Tenant Admin or Viewer opens Employee List, then a table lists Employee ID, Name, Group and State, and the footer reads like '8 of 701 employees shown - a deactivated employee is not recognised' with the real numbers. | TC-TEN02-005-E01 (end-to-end), TC-TEN02-005-J01 (unit) | Proposed |
| TEN02-005-A2 (AC-TEN-09-02) | Given the list, when the user types an ID, a name or a group name in the search, then only matching employees are listed; with no match the list says so. | TC-TEN02-005-E02 (end-to-end), TC-TEN02-005-J02 (unit) | Proposed |
| TEN02-005-A3 (AC-TEN-09-03) | Given the group filter is set to a group, when it is applied, then only employees of that group are listed; 'All groups' lists all. | TC-TEN02-005-E03 (end-to-end), TC-TEN02-005-J03 (unit) | Proposed |
| TEN02-005-A4 (AC-TEN-09-13) | Given the tenant has no employee yet, when the list opens, then it shows 'No employees yet' and 'Enrol the first employee with a photo, or upload a list for many.' with a button Add employees. | TC-TEN02-005-E04 (end-to-end), TC-TEN02-005-J04 (unit) | Proposed |
| TEN02-005-A5 (AC-TEN-09-15) | Given a tenant with many employees, when the user moves to the next page, then the next employees are listed in the same order with the same search and filters. | TC-TEN02-005-E05 (end-to-end), TC-TEN02-005-J05 (unit) | Proposed |
| TEN02-005-A6 (AC-TEN-09-16) | Given the state filter on the page, when the user picks Active or Deactivated, then only employees in that state are listed ('All states' shows both). | TC-TEN02-005-E06 (end-to-end), TC-TEN02-005-J06 (unit) | Proposed |
| TEN02-005-A7 (AC-SEC-TEN-09-03) | Given a call with no valid sign-in, when the list asks for employees and the server refuses, then the page shows no employee data and takes the user to sign-in. | TC-TEN02-005-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN02-005-V01 | Search box: 0 to 100 characters -> The box stops accepting more | Proposed |

## US-TEN02-006 - Tenant Admin edits an employee's details

Type FE | workflow W15 | screens TEN-09 Employee List - Edit dialog (HF-TEN-09-employee-list.html, Edit employee details)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-006-A1 (AC-TEN-09-05) | Given a Tenant Admin chooses Edit on a row, when the dialog 'Edit employee details' opens, then it shows the Name, Group and Custom details of that employee, Name and Group are marked required, and the note 'Free text kept with the employee. The face data cannot be edited here.' is shown. | TC-TEN02-006-E01 (end-to-end), TC-TEN02-006-J01 (unit) | Proposed |
| TEN02-006-A2 (AC-TEN-09-06) | Given the Edit dialog with valid values, when the admin chooses Save, then the list shows the new name, group and custom details and a confirmation is shown. | TC-TEN02-006-E02 (end-to-end), TC-TEN02-006-J02 (unit) | Proposed |
| TEN02-006-A3 (AC-TEN-09-07) | Given the group choice in the Edit dialog, when the admin opens it, then only the groups of the tenant are offered; the employee keeps the employee ID. | TC-TEN02-006-E03 (end-to-end), TC-TEN02-006-J03 (unit) | Proposed |
| TEN02-006-A4 (AC-TEN-09-04) | Given the dialog and the list after saving, when they are shown, then they never contain a face template, image or vector. | TC-TEN02-006-E04 (end-to-end), TC-TEN02-006-J04 (unit) | Proposed |
| TEN02-006-A5 (AC-SEC-TEN-09-07) | Given a name, group or custom-detail value with the wrong type, too long, or holding markup or script, when the admin saves, then the dialog shows the server's message naming the field, nothing is saved, and stored markup is shown as plain text. | TC-TEN02-006-S01 (security) | Proposed |
| TEN02-006-A6 (AC-SEC-TEN-09-08) | Given an edit that names a group of another tenant or a group that does not exist, when the server refuses it, then the dialog shows the refusal and the list keeps the earlier group. | TC-TEN02-006-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN02-006-V01 | Name: Required, 1 to 100 characters -> Message under the field | Proposed |
| TC-TEN02-006-V02 | Group: Required -> Message under the field | Proposed |
| TC-TEN02-006-V03 | Custom details: 0 to 500 characters -> Message under the field | Proposed |

## US-TEN02-007 - Tenant Admin deactivates and reactivates an employee

Type FE | workflow W15 | screens TEN-09 Employee List - Deactivate confirmation (HF-TEN-09-employee-list.html, Deactivate dialog)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-007-A1 (AC-TEN-09-08) | Given an active employee, when the admin chooses Deactivate, then the dialog 'Deactivate <name>?' says 'A deactivated employee is not recognised at the gates. Their face data and records are kept, and you can reactivate them at any time.'; on Deactivate the state shows Deactivated; Cancel leaves it unchanged. | TC-TEN02-007-E01 (end-to-end), TC-TEN02-007-J01 (unit) | Proposed |
| TEN02-007-A2 (AC-TEN-09-09) | Given a deactivated employee, when the admin chooses Reactivate, then the state shows Active. | TC-TEN02-007-E02 (end-to-end), TC-TEN02-007-J02 (unit) | Proposed |
| TEN02-007-A3 (AC-SEC-TEN-09-09) | Given Deactivate or Reactivate is chosen twice quickly, when the second click arrives, then the page sends one call only and the state shown is the one the server returned. | TC-TEN02-007-S01 (security) | Proposed |

## US-TEN02-008 - Tenant Admin starts deletion of an employee's face data

Type FE | workflow W9 | screens TEN-09 Employee List - Delete face data confirmation (HF-TEN-09-employee-list.html, Delete dialog)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-008-A1 (AC-TEN-09-11) | Given a Tenant Admin chooses Delete face data on a row, when the dialog opens, then it reads 'Delete face data of <name> (<ID>)?', 'This cannot be undone', 'The face data is removed for good (FR-027). Earlier check records stay for the retention period of 3 months. They show the employee ID only and hold no face data (T-D6).', asks for 'Reason for the deletion', and Cancel leaves everything unchanged. | TC-TEN02-008-E01 (end-to-end), TC-TEN02-008-J01 (unit) | Proposed |
| TEN02-008-A2 (AC-TEN-09-12) | Given the delete dialog with a reason, when the admin chooses Delete face data, then the deletion is started for this tenant only and the screen shows the result. | TC-TEN02-008-E02 (end-to-end), TC-TEN02-008-J02 (unit) | Proposed |
| TEN02-008-A3 (AC-SEC-TEN-09-12) | Given the delete dialog, when the admin tries to confirm without a reason, then the button does not send and the dialog asks for the reason; the server also refuses it. | TC-TEN02-008-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN02-008-V01 | Reason: Required, 1 to 500 characters -> The dialog asks for the reason | Proposed |

## US-TEN02-009 - Viewer reads the employee list without any change action

Type FE | workflow W15 | screens TEN-09 Employee List - Viewer (HF-TEN-09-employee-list.html, Viewer user)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-009-A1 (AC-TEN-09-14) | Given a user with the Viewer role, when they open Employee List, then they can read, search and filter, they see the banner 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Add employees, Edit, Deactivate/Reactivate and Delete face data are not offered. | TC-TEN02-009-E01 (end-to-end), TC-TEN02-009-J01 (unit) | Proposed |
| TEN02-009-A2 (AC-SEC-TEN-09-02) | Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the screen shows the server's refusal and nothing changes on the page. | TC-TEN02-009-S01 (security) | Proposed |

## US-TEN02-010 - Recognition skips a deactivated employee (hand-off to EPIC-API-02)

Type INT | workflow W15 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-010-A1 (AC-TEN-09-10) | Given an employee is deactivated, when a verify or identify check names or matches that employee, then the employee is not recognised (checked in EPIC-API-02; the state is set here). | TC-TEN02-010-E01 (end-to-end), TC-TEN02-010-P01 (API) | Proposed |

## US-TEN02-011 - Face-data deletion hand-off with EPIC-API-07 and the audit log

Type INT | workflow W9 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-011-A1 (AC-TEN-09-12) | Given the delete call of this epic, when it runs end to end, then the deletion of FR-027 is started for this tenant only, the employee can no longer be recognised and earlier check records show the ID only. | TC-TEN02-011-E01 (end-to-end), TC-TEN02-011-P01 (API) | Proposed |
| TEN02-011-A2 (AC-SEC-TEN-09-11) | Given a face-data deletion with a reason, when it ends (done or refused), then the audit log shows an entry with who, what, when, result and the reason, without the face data. | TC-TEN02-011-S01 (security) | Proposed |

## US-TEN02-012 - Test pack: role rules and tenant separation of the employee list

Type INT | workflow W15 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-012-A1 (AC-TEN-09-14) | Given a Viewer, when every change call is sent directly to the API, then each is refused and the page offers no change action. | TC-TEN02-012-E01 (end-to-end), TC-TEN02-012-P01 (API) | Proposed |
| TEN02-012-A2 (AC-SEC-TEN-09-01) | Given a user of tenant A, when list, edit, deactivate and delete are called with identifiers of tenant B, then nothing of tenant B is returned or changed. | TC-TEN02-012-S01 (security) | Proposed |
| TEN02-012-A3 (AC-SEC-TEN-09-02) | Given a Viewer, when edit, deactivate, reactivate and delete are called directly, then each is refused and a security-log entry is written. | TC-TEN02-012-S02 (security) | Proposed |
| TEN02-012-A4 (AC-SEC-TEN-09-03) | Given a call with no valid sign-in, when any employee call is sent, then each is refused and returns no employee data. | TC-TEN02-012-S03 (security) | Proposed |
| TEN02-012-A5 (AC-SEC-TEN-09-13) | Given a platform user, when the tenant employee list is called, then it is refused. | TC-TEN02-012-S04 (security) | Proposed |

