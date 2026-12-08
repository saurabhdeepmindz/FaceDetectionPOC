# Test cases - EPIC-TEN-02 User Stories - EPIC-TEN-02 Employee list (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 12 |
| Acceptance criteria | 62 |
| Criteria with at least one proposed case | 62 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 181 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 12 |
| Functional cases added by S21: error and edge | 58 |
| Functional cases added by S21: contract | 4 |
| Functional cases added by S21: keyboard | 3 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 4, abuse 7, sweep 0, status matrix 0 | 11 |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-001-P07 | alternative flow | API | No valid sign-in: UNAUTHORIZED, no data. |
| TC-TEN02-001-P08 | alternative flow | API | Role not allowed (platform user): FORBIDDEN (suggested rule, Appendix B point B-06). |
| TC-TEN02-001-P09 | alternative flow | API | Unknown `sort` or `state` value, or `limit` above the maximum: VALIDATION_FAILED, nothing is returned. |
| TC-TEN02-001-P10 | alternative flow | API | Group id of another tenant: the standard refusal, the same as for an unknown id (no hint that it exists). |
| TC-TEN02-001-P11 | alternative flow | API | A deactivated group still filters and its employees are still listed (FR-007.4). |
| TC-TEN02-001-P12 | named error | API | UNAUTHORIZED / FORBIDDEN: No sign-in, or a platform user -> Standard error body; security-log entry for FORBIDDEN |
| TC-TEN02-001-P13 | named error | API | VALIDATION_FAILED: Bad parameter -> Names the parameter, returns nothing |
| TC-TEN02-001-C01 | contract | contract | C-TEN02-01: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-002-P04 | alternative flow | API | Employee deleted by another administrator while the dialog is open: NOT_FOUND. |
| TC-TEN02-002-P05 | alternative flow | API | Two administrators edit at the same time: the later save is refused with CONFLICT and a message (Appendix B point B-07). |
| TC-TEN02-002-P06 | alternative flow | API | Group missing, of another tenant or unknown: refused naming `group_id`; a group that is now deactivated is accepted only if the employee already belongs to it (suggested). |
| TC-TEN02-002-P07 | alternative flow | API | Custom details empty is allowed; above the limit is refused. |
| TC-TEN02-002-P08 | named error | API | CONFLICT: The record changed since it was opened -> Nothing saved; the page asks the admin to reload |
| TC-TEN02-002-P09 | named error | API | VALIDATION_FAILED: Wrong value -> Names the field |
| TC-TEN02-002-P10 | named error | API | FORBIDDEN: Viewer or platform user -> Security-log entry |
| TC-TEN02-002-C01 | contract | contract | C-TEN02-02: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-003-P03 | alternative flow | API | Employee not found or deleted meanwhile: NOT_FOUND. |
| TC-TEN02-003-P04 | alternative flow | API | State value other than `active` or `deactivated`: VALIDATION_FAILED. |
| TC-TEN02-003-P05 | alternative flow | API | Viewer or platform user: FORBIDDEN with a security-log entry. |
| TC-TEN02-003-P06 | named error | API | FORBIDDEN: Viewer or platform user -> Security-log entry |
| TC-TEN02-003-P07 | named error | API | NOT_FOUND: No such employee in the tenant -> Standard body |
| TC-TEN02-003-C01 | contract | contract | C-TEN02-03: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-004-P02 | alternative flow | API | Employee not found: NOT_FOUND. |
| TC-TEN02-004-P03 | alternative flow | API | Reason missing or only spaces: VALIDATION_FAILED, nothing deleted. |
| TC-TEN02-004-P04 | alternative flow | API | The deletion fails inside EPIC-API-07: the reply says it failed, the audit entry records the failure and nothing is half-deleted. |
| TC-TEN02-004-P05 | alternative flow | API | Employee already without face data: no second effect, the reply says so. |
| TC-TEN02-004-P06 | named error | API | VALIDATION_FAILED: Reason missing -> Nothing deleted |
| TC-TEN02-004-P07 | named error | API | FORBIDDEN: Viewer or platform user -> Security-log entry |
| TC-TEN02-004-C01 | contract | contract | C-TEN02-04: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-005-E07 | alternative flow | end-to-end | No match: the list says no employee matches the search and offers to clear it. |
| TC-TEN02-005-E08 | alternative flow | end-to-end | No employee at all: the empty state with Add employees (not shown to a Viewer). |
| TC-TEN02-005-E09 | alternative flow | end-to-end | The call fails: an error message with Retry, the page stays usable. |
| TC-TEN02-005-E10 | alternative flow | end-to-end | The session has ended (401): the page shows no data and goes to sign-in; no call is sent after the user chose to sign out. |
| TC-TEN02-005-E11 | named error | end-to-end | UNAUTHORIZED: Session ended -> Go to sign-in |
| TC-TEN02-005-E12 | named error | end-to-end | FORBIDDEN: Role not allowed -> Show the no-access message |
| TC-TEN02-005-E13 | named error | end-to-end | Network or 5xx: Server not reachable -> Error message and Retry |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-006-E05 | alternative flow | end-to-end | The server answers CONFLICT (another administrator saved first): the dialog says the record changed and offers to reload. |
| TC-TEN02-006-E06 | alternative flow | end-to-end | Employee deleted meanwhile: the dialog says so and the list refreshes. |
| TC-TEN02-006-E07 | alternative flow | end-to-end | A field is refused: the message of the server is shown under the field. |
| TC-TEN02-006-E08 | alternative flow | end-to-end | Session ended (401): sign-in; nothing is saved. |
| TC-TEN02-006-E09 | named error | end-to-end | CONFLICT: Record changed -> Reload offer |
| TC-TEN02-006-E10 | named error | end-to-end | VALIDATION_FAILED: Server refuses a value -> Message under the field |
| TC-TEN02-006-E11 | named error | end-to-end | FORBIDDEN: Role changed to Viewer -> No-access message |
| TC-TEN02-006-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Edit employee details" (HF-TEN-09-employee-list.html) |

## US-TEN02-007 - Tenant Admin deactivates and reactivates an employee

Type FE | workflow W15 | screens TEN-09 Employee List - Deactivate confirmation (HF-TEN-09-employee-list.html, Deactivate dialog)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-007-A1 (AC-TEN-09-08) | Given an active employee, when the admin chooses Deactivate, then the dialog 'Deactivate <name>?' says 'A deactivated employee is not recognised at the gates. Their face data and records are kept, and you can reactivate them at any time.'; on Deactivate the state shows Deactivated; Cancel leaves it unchanged. | TC-TEN02-007-E01 (end-to-end), TC-TEN02-007-J01 (unit) | Proposed |
| TEN02-007-A2 (AC-TEN-09-09) | Given a deactivated employee, when the admin chooses Reactivate, then the state shows Active. | TC-TEN02-007-E02 (end-to-end), TC-TEN02-007-J02 (unit) | Proposed |
| TEN02-007-A3 (AC-SEC-TEN-09-09) | Given Deactivate or Reactivate is chosen twice quickly, when the second click arrives, then the page sends one call only and the state shown is the one the server returned. | TC-TEN02-007-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-007-E03 | alternative flow | end-to-end | Cancel: nothing is sent. |
| TC-TEN02-007-E04 | alternative flow | end-to-end | The employee changed meanwhile: the server's current state is shown. |
| TC-TEN02-007-E05 | alternative flow | end-to-end | The call fails: a message is shown and the row keeps its old state. |
| TC-TEN02-007-E06 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN02-007-E07 | named error | end-to-end | FORBIDDEN: Role changed -> No-access message |
| TC-TEN02-007-E08 | named error | end-to-end | NOT_FOUND: Employee gone -> The list refreshes |
| TC-TEN02-007-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Deactivate Asha Verma?" (HF-TEN-09-employee-list.html) |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-008-E03 | alternative flow | end-to-end | Reason empty: the button stays off and a message asks for the reason. |
| TC-TEN02-008-E04 | alternative flow | end-to-end | The server refuses or the deletion fails: the dialog stays open with the message; nothing is shown as deleted. |
| TC-TEN02-008-E05 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN02-008-E06 | alternative flow | end-to-end | After deletion the row stays with state 'No face data' (assumed, B-02). |
| TC-TEN02-008-E07 | named error | end-to-end | VALIDATION_FAILED: Reason missing -> The dialog asks for the reason |
| TC-TEN02-008-E08 | named error | end-to-end | FORBIDDEN: Role changed -> No-access message |
| TC-TEN02-008-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Delete face data of Asha Verma (E-1001)?" (HF-TEN-09-employee-list.html) |

## US-TEN02-009 - Viewer reads the employee list without any change action

Type FE | workflow W15 | screens TEN-09 Employee List - Viewer (HF-TEN-09-employee-list.html, Viewer user)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-009-A1 (AC-TEN-09-14) | Given a user with the Viewer role, when they open Employee List, then they can read, search and filter, they see the banner 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Add employees, Edit, Deactivate/Reactivate and Delete face data are not offered. | TC-TEN02-009-E01 (end-to-end), TC-TEN02-009-J01 (unit) | Proposed |
| TEN02-009-A2 (AC-SEC-TEN-09-02) | Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the screen shows the server's refusal and nothing changes on the page. | TC-TEN02-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-009-E02 | alternative flow | end-to-end | The empty list for a Viewer shows 'No employees yet' without the Add employees button. |
| TC-TEN02-009-E03 | alternative flow | end-to-end | A refused change call (stale page, role changed): the refusal message is shown. |

## US-TEN02-010 - Recognition skips a deactivated employee (hand-off to EPIC-API-02)

Type INT | workflow W15 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-010-A1 (AC-TEN-09-10) | Given an employee is deactivated, when a verify or identify check names or matches that employee, then the employee is not recognised (checked in EPIC-API-02; the state is set here). | TC-TEN02-010-E01 (end-to-end), TC-TEN02-010-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-010-P02 | alternative flow | API | Recognition cannot read the state: the check is refused, never allowed (fail closed). |
| TC-TEN02-010-P03 | alternative flow | API | The state changes during a check: the state read at the start of the check applies. |

## US-TEN02-011 - Face-data deletion hand-off with EPIC-API-07 and the audit log

Type INT | workflow W9 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN02-011-A1 (AC-TEN-09-12) | Given the delete call of this epic, when it runs end to end, then the deletion of FR-027 is started for this tenant only, the employee can no longer be recognised and earlier check records show the ID only. | TC-TEN02-011-E01 (end-to-end), TC-TEN02-011-P01 (API) | Proposed |
| TEN02-011-A2 (AC-SEC-TEN-09-11) | Given a face-data deletion with a reason, when it ends (done or refused), then the audit log shows an entry with who, what, when, result and the reason, without the face data. | TC-TEN02-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-011-P02 | alternative flow | API | EPIC-API-07 is not ready: the call is refused with a clear message and no audit entry says it was done. |
| TC-TEN02-011-P03 | alternative flow | API | A different tenant's employee ID: refused, nothing deleted. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN02-012-P02 | alternative flow | API | A role is missing in the test data: the pack fails and says which. |

### Journey W15 added by S22 (TC-TEN02-012-E02)

Case TC-TEN02-012-E02 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 5 steps | Proposed

**Journey W15 - Find and look after enrolled employees.** Trigger: An employee changes group, leaves for a while, or comes back. Precondition: Employees are enrolled. Outcome: The employee record is correct and in the right state.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Searches for the employee (person acts) | Employee List | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Edits the details or deactivates / reactivates (person acts) | Employee List | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | the FDAPI platform | Saves the change and records it (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 4 | Tenant Admin | Record correct and in the right state (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: A deactivated employee is not recognised until reactivated (FR-013.3).

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-05 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN02-012-S05 | A05: N/A |  | `@owasp A05   (N/A)` |
| TC-TEN02-012-S06 | A06: N/A |  | `@owasp A06   (N/A)` |
| TC-TEN02-012-S07 | A08: N/A |  | `@owasp A08   (N/A)` |
| TC-TEN02-012-S08 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN02-01 GET /admin/v1/employees; C-TEN02-02 PATCH /admin/v1/employees/{employee_id}; C-TEN02-03 PATCH /admin/v1/employees/{employee_id}; C-TEN02-04 DELETE /admin/v1/employees/{employee_id}

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN02-012-S09 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN02-012-S10 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN02-012-S11 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN02-012-S12 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-TEN02-012-S13 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN02-012-S14 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN02-012-S15 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session | AC-SEC-TEN-09-01 | TC-TEN02-001-S01, TC-TEN02-002-S01, TC-TEN02-003-S01, TC-TEN02-004-S01, TC-TEN02-012-S01 | `@owasp A01 AC-SEC-TEN-09-01  (A user of tenant A cannot list, edit, deactivate o)` |
| A01 | Same refusal for an update by an id of another tenant (same answer as 'not found') | AC-SEC-TEN-09-01 | TC-TEN02-001-S01, TC-TEN02-002-S01, TC-TEN02-003-S01, TC-TEN02-004-S01, TC-TEN02-012-S01 | `@owasp A01 AC-SEC-TEN-09-01  (Same refusal for an update by an id of another ten)` |
| A01 | A Viewer cannot edit or change state: the server refuses and writes a security-log entry | AC-SEC-TEN-09-02 | TC-TEN02-002-S02, TC-TEN02-003-S02, TC-TEN02-004-S02, TC-TEN02-009-S01, TC-TEN02-012-S02 | `@owasp A01 AC-SEC-TEN-09-02  (A Viewer cannot edit or change state: the server r)` |
| A01 | A Viewer cannot start a face-data deletion | AC-SEC-TEN-09-02 | TC-TEN02-002-S02, TC-TEN02-003-S02, TC-TEN02-004-S02, TC-TEN02-009-S01, TC-TEN02-012-S02 | `@owasp A01 AC-SEC-TEN-09-02  (A Viewer cannot start a face-data deletion)` |
| A01 | Platform users 10001 and 10002 have no employee permissions (B-06) | AC-SEC-TEN-09-13 | TC-TEN02-001-S07, TC-TEN02-012-S04 | `@owasp A01 AC-SEC-TEN-09-13  (Platform users 10001 and 10002 have no employee pe)` |
| A01 | An edit naming a group of another tenant or an unknown group is refused; the earlier group is kept | AC-SEC-TEN-09-08 | TC-TEN02-002-S05, TC-TEN02-006-S02 | `@owasp A01 AC-SEC-TEN-09-08  (An edit naming a group of another tenant or an unk)` |
| A01 | A call with no valid sign-in gets the standard refusal and no data | AC-SEC-TEN-09-03 | TC-TEN02-001-S02, TC-TEN02-005-S01, TC-TEN02-012-S03 | `@owasp A01 AC-SEC-TEN-09-03  (A call with no valid sign-in gets the standard ref)` |
| A02 | No face template, image or vector in any reply: the reply classes have no such field | AC-SEC-TEN-09-04 | TC-TEN02-001-S03, TC-TEN02-002-S03 | `@owasp A02 AC-SEC-TEN-09-04  (No face template, image or vector in any reply: th)` |
| A02 | Names and ids masked in log lines | AC-SEC-TEN-09-04 | TC-TEN02-001-S03, TC-TEN02-002-S03 | `@owasp A02 AC-SEC-TEN-09-04  (Names and ids masked in log lines)` |
| A02 | Replies with personal data carry no-store headers | AC-SEC-TEN-09-05 | TC-TEN02-001-S04 | `@owasp A02 AC-SEC-TEN-09-05  (Replies with personal data carry no-store headers)` |
| A03 | Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only | AC-SEC-TEN-09-06 | TC-TEN02-001-S05 | `@owasp A03 AC-SEC-TEN-09-06  (Hostile text in q, a sort or filter name not on th)` |
| A03 | Name, group and custom details: type, length, no markup; unknown fields refused; refusal names the field; stored text is shown as text | AC-SEC-TEN-09-07 | TC-TEN02-002-S04, TC-TEN02-006-S01 | `@owasp A03 AC-SEC-TEN-09-07  (Name, group and custom details: type, length, no m)` |
| A03 | A group that does not exist is refused with VALIDATION_FAILED naming group_id | AC-SEC-TEN-09-08 | TC-TEN02-002-S05, TC-TEN02-006-S02 | `@owasp A03 AC-SEC-TEN-09-08  (A group that does not exist is refused with VALIDA)` |
| A04 | Deactivate twice or Reactivate on an active employee has no second effect | AC-SEC-TEN-09-09 | TC-TEN02-003-S03, TC-TEN02-007-S01 | `@owasp A04 AC-SEC-TEN-09-09  (Deactivate twice or Reactivate on an active employ)` |
| A04 | A page size above 200 is limited or refused; calls per minute are limited | AC-SEC-TEN-09-10 | TC-TEN02-001-S06 | `@owasp A04 AC-SEC-TEN-09-10  (A page size above 200 is limited or refused; calls)` |
| A04 | Deletion without a reason is refused by the server | AC-SEC-TEN-09-12 | TC-TEN02-004-S04, TC-TEN02-008-S01 | `@owasp A04 AC-SEC-TEN-09-12  (Deletion without a reason is refused by the server)` |
| A05 | N/A |  | TC-TEN02-012-S05 | `@owasp A05   (N/A)` |
| A06 | N/A |  | TC-TEN02-012-S06 | `@owasp A06   (N/A)` |
| A07 | A call with no valid sign-in or an ended session is refused; the page goes to sign-in | AC-SEC-TEN-09-03 | TC-TEN02-001-S02, TC-TEN02-005-S01, TC-TEN02-012-S03 | `@owasp A07 AC-SEC-TEN-09-03  (A call with no valid sign-in or an ended session i)` |
| A08 | N/A |  | TC-TEN02-012-S07 | `@owasp A08   (N/A)` |
| A09 | Every edit, state change and deletion (also when refused) writes who, what, when, result without face data | AC-SEC-TEN-09-11 | TC-TEN02-002-S06, TC-TEN02-003-S04, TC-TEN02-004-S03, TC-TEN02-011-S01 | `@owasp A09 AC-SEC-TEN-09-11  (Every edit, state change and deletion (also when r)` |
| A09 | The deletion entry holds employee id, reason, user, time, result and no name | AC-SEC-TEN-09-11 | TC-TEN02-002-S06, TC-TEN02-003-S04, TC-TEN02-004-S03, TC-TEN02-011-S01 | `@owasp A09 AC-SEC-TEN-09-11  (The deletion entry holds employee id, reason, user)` |
| A09 | The reason is stored in the audit entry with user and time | AC-SEC-TEN-09-12 | TC-TEN02-004-S04, TC-TEN02-008-S01 | `@owasp A09 AC-SEC-TEN-09-12  (The reason is stored in the audit entry with user )` |
| A10 | N/A |  | TC-TEN02-012-S08 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| US-TEN02-006 | Edit employee details (HF-TEN-09-employee-list.html) | TC-TEN02-006-K01 |
| US-TEN02-007 | Deactivate Asha Verma? (HF-TEN-09-employee-list.html) | TC-TEN02-007-K01 |
| US-TEN02-008 | Delete face data of Asha Verma (E-1001)? (HF-TEN-09-employee-list.html) | TC-TEN02-008-K01 |

