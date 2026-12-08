# Test cases - EPIC-TEN-04 User Stories - EPIC-TEN-04 Sites and groups (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 12 |
| Acceptance criteria | 51 |
| Criteria with at least one proposed case | 51 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 149 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 5 |
| Functional cases added by S21: error and edge | 49 |
| Functional cases added by S21: contract | 5 |
| Functional cases added by S21: keyboard | 3 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 5, abuse 7, sweep 0, status matrix 0 | 12 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN04-001 - Tenant Admin or Viewer reads the sites and groups of the tenant (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-001-A1 (AC-TEN-11-01) | Given a Tenant Admin or Viewer opens Sites and Groups, when the list is asked, then the reply holds the sites and groups of that tenant with name, number of employees and state. | TC-TEN04-001-J01 (unit), TC-TEN04-001-P01 (API) | Proposed |
| TEN04-001-A2 (AC-TEN-11-08) | Given an employee is enrolled or edited, when the form asks for the group choices, then the list can be asked for active groups only, and only active groups of the tenant are offered. | TC-TEN04-001-J02 (unit), TC-TEN04-001-P02 (API) | Proposed |
| TEN04-001-A3 (AC-TEN-11-09) | Given two tenants, when each administrator lists sites and groups, then each sees only its own entries, and no tenant can own, list or change another tenant. | TC-TEN04-001-J03 (unit), TC-TEN04-001-P03 (API) | Proposed |
| TEN04-001-A4 (AC-SEC-TEN-11-04) | Given a call with no valid sign-in, when it lists sites and groups, then it is refused with the standard error and returns nothing. | TC-TEN04-001-S01 (security) | Proposed |
| TEN04-001-A5 (AC-SEC-TEN-11-10) | Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they call sites and groups of a tenant through the tenant routes, then it is refused. | TC-TEN04-001-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN04-001-V01 | state: active, deactivated or all -> Other value refused | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-001-P04 | alternative flow | API | No sign-in: UNAUTHORIZED. |
| TC-TEN04-001-P05 | alternative flow | API | Platform user: FORBIDDEN (suggested, B-07). |
| TC-TEN04-001-P06 | alternative flow | API | A tenant with no site or group: an empty list, not an error. |
| TC-TEN04-001-P07 | alternative flow | API | `state` value other than active, deactivated or all: VALIDATION_FAILED. |
| TC-TEN04-001-P08 | named error | API | UNAUTHORIZED: No sign-in -> Standard error |
| TC-TEN04-001-P09 | named error | API | FORBIDDEN: Platform user -> Security-log entry |
| TC-TEN04-001-C01 | contract | contract | C-TEN04-01: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN04-002 - Tenant Admin adds a site or group (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-002-A1 (AC-TEN-11-02) | Given a valid new name, when the Tenant Admin adds it, then a site or group with that name is created active inside the tenant, shown in the list and ready for employees; no parent or owner has to be chosen. The entry and its audit entry are written together; if one cannot be written, neither is. | TC-TEN04-002-J01 (unit), TC-TEN04-002-P01 (API) | Proposed |
| TEN04-002-A2 (AC-TEN-11-03) | Given a name that is empty or already used by another site or group of the tenant, when the admin confirms, then the server refuses it, says why, and nothing is created. | TC-TEN04-002-J02 (unit), TC-TEN04-002-P02 (API) | Proposed |
| TEN04-002-A3 (AC-SEC-TEN-11-01) | Given a Viewer (20002), when they call add directly on the API (the buttons are hidden), then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN04-002-S01 (security) | Proposed |
| TEN04-002-A4 (AC-SEC-TEN-11-05) | Given a name that is too long, too short, holds markup, quotes or statement separators, or only spaces, when it is added, then the server refuses the wrong values naming the field, treats the rest as plain text, and the name is later shown as text and never runs. | TC-TEN04-002-S02 (security) | Proposed |
| TEN04-002-A5 (AC-SEC-TEN-11-07) | Given Add group is sent twice (double click or retry), when the second arrives, then it has no second effect: one group only. | TC-TEN04-002-S03 (security) | Proposed |
| TEN04-002-A6 (AC-SEC-TEN-11-08) | Given an add, when it happens (also when refused), then an entry with who, what and when is written to the audit log. | TC-TEN04-002-S04 (security) | Proposed |
| TEN04-002-A7 (AC-SEC-TEN-11-11) | Given a tenant that already holds the stated maximum number of sites and groups, when another is added, then it is refused with the standard error. (The maximum is not stated; 100 is suggested.) | TC-TEN04-002-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN04-002-V01 | name: Required, 3 to 60 characters, not blank, no markup (suggested) -> VALIDATION_FAILED naming `name` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-002-P03 | alternative flow | API | Empty or blank name: VALIDATION_FAILED naming `name`. |
| TC-TEN04-002-P04 | alternative flow | API | Duplicate name: refused with a message that says why. |
| TC-TEN04-002-P05 | alternative flow | API | Same Idempotency-Key repeated: the first result is returned. |
| TC-TEN04-002-P06 | alternative flow | API | Tenant suspended: TENANT_SUSPENDED, nothing created. |
| TC-TEN04-002-P07 | named error | API | DUPLICATE_NAME: Name exists in the tenant -> Message, nothing created |
| TC-TEN04-002-P08 | named error | API | VALIDATION_FAILED: Name wrong -> Names the field |
| TC-TEN04-002-P09 | named error | API | FORBIDDEN: Viewer or platform user -> Security-log entry |
| TC-TEN04-002-C01 | contract | contract | C-TEN04-02: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN04-003 - Tenant Admin renames a site or group (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-003-A1 (AC-TEN-11-04) | Given a group, when the admin renames it with a valid new name, then only the name changes: the employees, the records and the group identifier that terminals send stay the same. The change and its audit entry are written together or not at all. | TC-TEN04-003-J01 (unit), TC-TEN04-003-P01 (API) | Proposed |
| TEN04-003-A2 (AC-SEC-TEN-11-01) | Given a Viewer (20002), when they call rename directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN04-003-S01 (security) | Proposed |
| TEN04-003-A3 (AC-SEC-TEN-11-02) | Given a signed-in user of tenant A, when they send the identifier of a site or group of tenant B in a rename call, then nothing of tenant B changes or is returned, and the answer is the standard refusal. | TC-TEN04-003-S02 (security) | Proposed |
| TEN04-003-A4 (AC-SEC-TEN-11-05) | Given a name that is too long, too short, holds markup, quotes or statement separators, or only spaces, when it is renamed, then the server refuses the wrong values naming the field, treats the rest as plain text, and the name is later shown as text and never runs. | TC-TEN04-003-S03 (security) | Proposed |
| TEN04-003-A5 (AC-SEC-TEN-11-08) | Given a rename, when it happens (also when refused), then an entry with who, what (old and new name) and when is written to the audit log. | TC-TEN04-003-S04 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN04-003-V01 | name: Required, 3 to 60 characters, not blank, no markup (suggested) -> VALIDATION_FAILED naming `name` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-003-P02 | alternative flow | API | Entry not in the tenant: the standard refusal. |
| TC-TEN04-003-P03 | alternative flow | API | Two administrators rename the same entry at once: the later save wins only if the name is still unique; otherwise it is refused as a duplicate. |
| TC-TEN04-003-P04 | alternative flow | API | A terminal still sends the old group identifier: it works, because the identifier did not change. |
| TC-TEN04-003-P05 | named error | API | DUPLICATE_NAME: Name exists -> Message |
| TC-TEN04-003-P06 | named error | API | FORBIDDEN: Viewer or platform user -> Security-log entry |
| TC-TEN04-003-C01 | contract | contract | C-TEN04-03: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN04-004 - Tenant Admin deactivates or activates a group (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-004-A1 (AC-TEN-11-12) | Given a deactivated group, when the admin sends Activate, then it comes back active with its employees. | TC-TEN04-004-J01 (unit), TC-TEN04-004-P01 (API) | Proposed |
| TEN04-004-A2 (AC-TEN-11-05) | Given an active group, when the admin sends Deactivate, then the group becomes deactivated at once, checks against it stop and its employees are kept. The state change and its audit entry are written together or not at all. | TC-TEN04-004-J02 (unit), TC-TEN04-004-P02 (API) | Proposed |
| TEN04-004-A3 (AC-SEC-TEN-11-01) | Given a Viewer (20002), when they call deactivate directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN04-004-S01 (security) | Proposed |
| TEN04-004-A4 (AC-SEC-TEN-11-02) | Given a signed-in user of tenant A, when they send the identifier of a site or group of tenant B in a deactivate call, then nothing of tenant B changes or is returned, and the answer is the standard refusal. | TC-TEN04-004-S02 (security) | Proposed |
| TEN04-004-A5 (AC-SEC-TEN-11-06) | Given a group in any state, when a change that is not an allowed transition is requested (deactivate an already deactivated group), then it is refused and the state is unchanged. | TC-TEN04-004-S03 (security) | Proposed |
| TEN04-004-A6 (AC-SEC-TEN-11-08) | Given a deactivation or activation, when it happens (also when refused), then an entry with who, what and when is written to the audit log. | TC-TEN04-004-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-004-P03 | alternative flow | API | Entry not in the tenant: the standard refusal. |
| TC-TEN04-004-P04 | alternative flow | API | Deactivating the last active group of the tenant: allowed, the page warns (suggested). |
| TC-TEN04-004-P05 | alternative flow | API | A bulk upload is running into the group: the job continues for rows already queued; new rows for a deactivated group are refused (suggested, B-08). |
| TC-TEN04-004-P06 | alternative flow | API | Group with 212 employees: only the state changes; employees and face data are untouched. |
| TC-TEN04-004-P07 | named error | API | INVALID_TRANSITION: State change not allowed -> Refused, state unchanged |
| TC-TEN04-004-P08 | named error | API | FORBIDDEN: Viewer or platform user -> Security-log entry |
| TC-TEN04-004-C01 | contract | contract | C-TEN04-04: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN04-005 - A check names only an active group of the caller's tenant (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-005-A1 (AC-TEN-11-06) | Given a deactivated group, when a terminal sends a check naming that group, then the check is refused and no employee of the group is matched; the employees and their face data are not deleted and the employee count in the table does not change. | TC-TEN04-005-J01 (unit), TC-TEN04-005-P01 (API) | Proposed |
| TEN04-005-A2 (AC-TEN-11-07) | Given an employee belongs to group A, when a 1:N identification names group B, then the employee is not found; only the group named in the request is searched. | TC-TEN04-005-J02 (unit), TC-TEN04-005-P02 (API) | Proposed |
| TEN04-005-A3 (AC-SEC-TEN-11-03) | Given a terminal key of tenant A, when it names a group of tenant B in a check, then the check is refused and nothing of tenant B is searched. | TC-TEN04-005-S01 (security) | Proposed |
| TEN04-005-A4 (AC-SEC-TEN-11-09) | Given the check that reads the state of a group fails or cannot be read, when a check names that group, then the check is refused with the standard error and is never allowed. | TC-TEN04-005-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-005-P03 | alternative flow | API | Group not found or of another tenant: refused the same way (no hint that it exists). |
| TC-TEN04-005-P04 | alternative flow | API | State cache older than a change: the cache is cleared on every change so this cannot happen for longer than the clearing takes. |
| TC-TEN04-005-P05 | alternative flow | API | Check with no group: refused as a bad request (identify needs a group, Annex D.3). |
| TC-TEN04-005-P06 | named error | API | GROUP_INACTIVE (suggested): Group deactivated, unknown or of another tenant -> Check refused |
| TC-TEN04-005-C01 | contract | contract | C-TEN04-05: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN04-006 - Tenant Admin or Viewer reads the table of sites and groups

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-006-A1 (AC-TEN-11-01) | Given a Tenant Admin or Viewer opens Sites and Groups, when the page loads, then a table lists the sites and groups of that tenant with Name, Employees and State. | TC-TEN04-006-E01 (end-to-end), TC-TEN04-006-J01 (unit) | Proposed |
| TEN04-006-A2 (AC-TEN-11-10) | Given the tenant has no site or group, when the page opens, then it shows 'No sites or groups yet' and 'Create a group for each site or gate you want to search separately.' with a button Add group. | TC-TEN04-006-E02 (end-to-end), TC-TEN04-006-J02 (unit) | Proposed |
| TEN04-006-A3 (AC-SEC-TEN-11-04) | Given a call with no valid sign-in, when the page asks for the list and the server refuses, then the page shows nothing and takes the user to sign-in. | TC-TEN04-006-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-006-E03 | alternative flow | end-to-end | The call fails: an error message with Retry. |
| TC-TEN04-006-E04 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN04-006-E05 | alternative flow | end-to-end | A deactivated group stays in the table with state Deactivated and the same employee count. |
| TC-TEN04-006-E06 | named error | end-to-end | UNAUTHORIZED: Session ended -> Sign-in |
| TC-TEN04-006-E07 | named error | end-to-end | Network or 5xx: Server not reachable -> Error message and Retry |
| TC-TEN04-006-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Add a site or group" (HF-TEN-11-sites-and-groups.html) |

## US-TEN04-007 - Tenant Admin adds a site or group

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11), Add a site or group dialog

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-007-A1 (AC-TEN-11-02) | Given a valid new name, when the admin chooses Add group in the dialog 'Add a site or group' and confirms, then the new entry shows in the table as Active; no parent or owner is asked for. | TC-TEN04-007-E01 (end-to-end), TC-TEN04-007-J01 (unit) | Proposed |
| TEN04-007-A2 (AC-TEN-11-03) | Given a name that is empty or already used by another site or group of the tenant, when the admin confirms, then the dialog refuses it, says why, and nothing is created. | TC-TEN04-007-E02 (end-to-end), TC-TEN04-007-J02 (unit) | Proposed |
| TEN04-007-A3 (AC-SEC-TEN-11-05) | Given a name that is too long, too short, holds markup, quotes or statement separators, or only spaces, when the admin confirms, then the dialog shows the server's message naming the field, and the saved name is shown as text and never runs. | TC-TEN04-007-S01 (security) | Proposed |
| TEN04-007-A4 (AC-SEC-TEN-11-07) | Given Add group is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one group is created. | TC-TEN04-007-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN04-007-V01 | Name: Required, 3 to 60 characters (suggested) -> Message under the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-007-E03 | alternative flow | end-to-end | Duplicate or blank name: the message is shown and the dialog stays open. |
| TC-TEN04-007-E04 | alternative flow | end-to-end | Maximum number reached: the server's message is shown. |
| TC-TEN04-007-E05 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN04-007-E06 | named error | end-to-end | DUPLICATE_NAME: Name exists -> Message |
| TC-TEN04-007-E07 | named error | end-to-end | VALIDATION_FAILED: Name wrong -> Message under the field |

## US-TEN04-008 - Tenant Admin renames a site or group

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11), Rename group dialog (no picture supplied)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-008-A1 (AC-TEN-11-04) | Given a group, when the admin chooses Rename and gives a valid new name in the dialog 'Rename group' ('Changes the name only. Employees and records stay.'), then only the name changes in the table; employees and records stay. | TC-TEN04-008-E01 (end-to-end), TC-TEN04-008-J01 (unit) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN04-008-V01 | New name: Required, 3 to 60 characters (suggested) -> Message under the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-008-E02 | alternative flow | end-to-end | Duplicate or blank name: the message is shown and the dialog stays open. |
| TC-TEN04-008-E03 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN04-008-E04 | named error | end-to-end | DUPLICATE_NAME: Name exists -> Message |
| TC-TEN04-008-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Rename group" (HF-TEN-11-sites-and-groups.html) |

## US-TEN04-009 - Tenant Admin deactivates and activates a group

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11), Deactivate group confirmation

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-009-A1 (AC-TEN-11-05) | Given an active group, when the admin chooses Deactivate, then the dialog 'Deactivate <name>?' says 'Checks against this group stop. Its <n> employees are kept, and you can activate the group again.'; Cancel leaves it active; Deactivate group makes it Deactivated. | TC-TEN04-009-E01 (end-to-end), TC-TEN04-009-J01 (unit) | Proposed |
| TEN04-009-A2 (AC-TEN-11-12) | Given a deactivated group, when the admin wants to use it again, then an Activate action brings it back with its employees. | TC-TEN04-009-E02 (end-to-end), TC-TEN04-009-J02 (unit) | Proposed |
| TEN04-009-A3 (AC-SEC-TEN-11-06) | Given a group in any state, when the page offers an action, then only the allowed one is offered (Deactivate for Active, Activate for Deactivated), and a refused change leaves the state shown unchanged. | TC-TEN04-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-009-E03 | alternative flow | end-to-end | Cancel: nothing is sent. |
| TC-TEN04-009-E04 | alternative flow | end-to-end | The server refuses the transition: a message is shown and the state shown is unchanged. |
| TC-TEN04-009-E05 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN04-009-E06 | named error | end-to-end | INVALID_TRANSITION: State change not allowed -> Message, state unchanged |
| TC-TEN04-009-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Deactivate Contractors?" (HF-TEN-11-sites-and-groups.html) |

## US-TEN04-010 - Viewer reads sites and groups without any change action

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11), Viewer

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-010-A1 (AC-TEN-11-11) | Given a user with the Viewer role, when they open Sites and Groups, then they see the table and the note 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Add group, Rename and Deactivate are not offered. | TC-TEN04-010-E01 (end-to-end), TC-TEN04-010-J01 (unit) | Proposed |
| TEN04-010-A2 (AC-SEC-TEN-11-01) | Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the page shows the server's refusal and nothing changes. | TC-TEN04-010-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-010-E02 | alternative flow | end-to-end | The empty list for a Viewer shows 'No sites or groups yet' without the Add group button. |
| TC-TEN04-010-E03 | alternative flow | end-to-end | A refused change call: the refusal message is shown. |

## US-TEN04-011 - Recognition searches only the named active group; forms offer only active groups

Type INT | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-011-A1 (AC-TEN-11-06) | Given a deactivated group, when a terminal sends a check naming that group, then the check is refused and no employee of the group is matched; employees and face data are not deleted and the employee count does not change. | TC-TEN04-011-E01 (end-to-end), TC-TEN04-011-P01 (API) | Proposed |
| TEN04-011-A2 (AC-TEN-11-07) | Given an employee belongs to group A, when a 1:N identification names group B, then the employee is not found; only the group named in the request is searched. | TC-TEN04-011-E02 (end-to-end), TC-TEN04-011-P02 (API) | Proposed |
| TEN04-011-A3 (AC-TEN-11-08) | Given an employee, when the admin enrols (EPIC-TEN-03) or edits (EPIC-TEN-02) the employee, then the group choice offers only active groups of the tenant. | TC-TEN04-011-E03 (end-to-end), TC-TEN04-011-P03 (API) | Proposed |
| TEN04-011-A4 (AC-SEC-TEN-11-03) | Given a terminal key of tenant A, when it names a group of tenant B in a check, then the check is refused and nothing of tenant B is searched. | TC-TEN04-011-S01 (security) | Proposed |
| TEN04-011-A5 (AC-SEC-TEN-11-09) | Given the group state cannot be read, when a check names that group, then the check is refused and never allowed. | TC-TEN04-011-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-011-P04 | alternative flow | API | Recognition does not yet use the port: the test fails and names the missing hand-off. |

## US-TEN04-012 - Test pack: role rules and tenant separation of sites and groups

Type INT | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-012-A1 (AC-TEN-11-09) | Given two tenants, when each lists sites and groups, then each sees only its own entries. | TC-TEN04-012-E01 (end-to-end), TC-TEN04-012-P01 (API) | Proposed |
| TEN04-012-A2 (AC-TEN-11-11) | Given a Viewer, when add, rename and deactivate are called directly, then each is refused. | TC-TEN04-012-E02 (end-to-end), TC-TEN04-012-P02 (API) | Proposed |
| TEN04-012-A3 (AC-SEC-TEN-11-01) | Given a Viewer, when add, rename and deactivate are called directly, then each is refused with a security-log entry. | TC-TEN04-012-S01 (security) | Proposed |
| TEN04-012-A4 (AC-SEC-TEN-11-02) | Given a user of tenant A, when identifiers of tenant B are sent in rename and deactivate, then nothing of tenant B changes or is returned. | TC-TEN04-012-S02 (security) | Proposed |
| TEN04-012-A5 (AC-SEC-TEN-11-04) | Given a call with no valid sign-in, when it lists or changes sites and groups, then it is refused and returns nothing. | TC-TEN04-012-S03 (security) | Proposed |
| TEN04-012-A6 (AC-SEC-TEN-11-10) | Given a platform user, when they call the tenant's sites and groups, then it is refused. | TC-TEN04-012-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN04-012-P03 | alternative flow | API | A role missing in the test data: the pack fails and says which. |

### Journey W3 added by S22 (TC-TEN04-012-E03)

Case TC-TEN04-012-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey W3 - Set up the tenant workspace (sites and API key).** Trigger: First administrator receives the invitation. Precondition: Tenant exists. Outcome: Sites exist and an API key is ready for the terminals.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Sets a password and registers the second factor (person acts) | Admin Login (first sign-in) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Creates sites and groups, for example HQ-Gate-1 (person acts) | Sites and Groups | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Creates an API key and copies the secret (person acts) | API Keys | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | the FDAPI platform | Stores only the key hash; shows the secret once (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | the FDAPI platform | Terminals can call FDAPI with the key (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The secret is lost - the key is revoked and a new one created.

Check in the other module after the last step (dependency rows): writes M2 groups; writes M4 key hash.

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-02, DS-04 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN04-012-S05 | A02: N/A |  | `@owasp A02   (N/A)` |
| TC-TEN04-012-S06 | A05: N/A |  | `@owasp A05   (N/A)` |
| TC-TEN04-012-S07 | A06: N/A |  | `@owasp A06   (N/A)` |
| TC-TEN04-012-S08 | A08: N/A |  | `@owasp A08   (N/A)` |
| TC-TEN04-012-S09 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN04-01 GET /admin/v1/sites; C-TEN04-02 POST /admin/v1/sites; C-TEN04-03 PATCH /admin/v1/sites/{site_id}; C-TEN04-04 PATCH /admin/v1/sites/{site_id}

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN04-012-S10 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN04-012-S11 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN04-012-S12 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN04-012-S13 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-TEN04-012-S14 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN04-012-S15 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN04-012-S16 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | A Viewer cannot add: the server refuses and writes a security-log entry | AC-SEC-TEN-11-01 | TC-TEN04-002-S01, TC-TEN04-003-S01, TC-TEN04-004-S01, TC-TEN04-010-S01, TC-TEN04-012-S01 | `@owasp A01 AC-SEC-TEN-11-01  (A Viewer cannot add: the server refuses and writes)` |
| A01 | A Viewer cannot rename, deactivate or activate | AC-SEC-TEN-11-01 | TC-TEN04-002-S01, TC-TEN04-003-S01, TC-TEN04-004-S01, TC-TEN04-010-S01, TC-TEN04-012-S01 | `@owasp A01 AC-SEC-TEN-11-01  (A Viewer cannot rename, deactivate or activate)` |
| A01 | The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found' | AC-SEC-TEN-11-02 | TC-TEN04-003-S02, TC-TEN04-004-S02, TC-TEN04-012-S02 | `@owasp A01 AC-SEC-TEN-11-02  (The id of a site of tenant B in a rename or state )` |
| A01 | A terminal key of tenant A that names a group of tenant B is refused; nothing of tenant B is searched | AC-SEC-TEN-11-03 | TC-TEN04-005-S01, TC-TEN04-011-S01 | `@owasp A01 AC-SEC-TEN-11-03  (A terminal key of tenant A that names a group of t)` |
| A01 | A call with no valid sign-in lists or changes nothing | AC-SEC-TEN-11-04 | TC-TEN04-001-S01, TC-TEN04-006-S01, TC-TEN04-012-S03 | `@owasp A01 AC-SEC-TEN-11-04  (A call with no valid sign-in lists or changes noth)` |
| A01 | Platform users 10001 and 10002 are refused on a tenant's sites and groups (B-07) | AC-SEC-TEN-11-10 | TC-TEN04-001-S02, TC-TEN04-012-S04 | `@owasp A01 AC-SEC-TEN-11-10  (Platform users 10001 and 10002 are refused on a te)` |
| A02 | N/A |  | TC-TEN04-012-S05 | `@owasp A02   (N/A)` |
| A03 | A name that is too long, too short, blank, with markup, quotes or statement separators is refused naming the field; the rest is plain text | AC-SEC-TEN-11-05 | TC-TEN04-002-S02, TC-TEN04-003-S03, TC-TEN04-007-S01 | `@owasp A03 AC-SEC-TEN-11-05  (A name that is too long, too short, blank, with ma)` |
| A04 | A change that is not an allowed transition (deactivate a deactivated entry) is refused and the state stays | AC-SEC-TEN-11-06 | TC-TEN04-004-S03, TC-TEN04-009-S01 | `@owasp A04 AC-SEC-TEN-11-06  (A change that is not an allowed transition (deacti)` |
| A04 | Add sent twice (double click or retry) creates one entry | AC-SEC-TEN-11-07 | TC-TEN04-002-S03, TC-TEN04-007-S02 | `@owasp A04 AC-SEC-TEN-11-07  (Add sent twice (double click or retry) creates one)` |
| A04 | If the state of a group cannot be read the check is refused, never allowed | AC-SEC-TEN-11-09 | TC-TEN04-005-S02, TC-TEN04-011-S02 | `@owasp A04 AC-SEC-TEN-11-09  (If the state of a group cannot be read the check i)` |
| A04 | A tenant at the maximum number of entries cannot add another | AC-SEC-TEN-11-11 | TC-TEN04-002-S05 | `@owasp A04 AC-SEC-TEN-11-11  (A tenant at the maximum number of entries cannot a)` |
| A05 | N/A |  | TC-TEN04-012-S06 | `@owasp A05   (N/A)` |
| A06 | N/A |  | TC-TEN04-012-S07 | `@owasp A06   (N/A)` |
| A07 | A call with no valid sign-in is refused; the page goes to sign-in and draws nothing | AC-SEC-TEN-11-04 | TC-TEN04-001-S01, TC-TEN04-006-S01, TC-TEN04-012-S03 | `@owasp A07 AC-SEC-TEN-11-04  (A call with no valid sign-in is refused; the page )` |
| A08 | N/A |  | TC-TEN04-012-S08 | `@owasp A08   (N/A)` |
| A09 | Add writes who, what and when to the audit log (also when refused) | AC-SEC-TEN-11-08 | TC-TEN04-002-S04, TC-TEN04-003-S04, TC-TEN04-004-S04 | `@owasp A09 AC-SEC-TEN-11-08  (Add writes who, what and when to the audit log (al)` |
| A09 | Rename writes the old and new name | AC-SEC-TEN-11-08 | TC-TEN04-002-S04, TC-TEN04-003-S04, TC-TEN04-004-S04 | `@owasp A09 AC-SEC-TEN-11-08  (Rename writes the old and new name)` |
| A09 | Deactivate and activate write who, what and when | AC-SEC-TEN-11-08 | TC-TEN04-002-S04, TC-TEN04-003-S04, TC-TEN04-004-S04 | `@owasp A09 AC-SEC-TEN-11-08  (Deactivate and activate write who, what and when)` |
| A10 | N/A |  | TC-TEN04-012-S09 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| US-TEN04-006 | Add a site or group (HF-TEN-11-sites-and-groups.html) | TC-TEN04-006-K01 |
| US-TEN04-008 | Rename group (HF-TEN-11-sites-and-groups.html) | TC-TEN04-008-K01 |
| US-TEN04-009 | Deactivate Contractors? (HF-TEN-11-sites-and-groups.html) | TC-TEN04-009-K01 |

