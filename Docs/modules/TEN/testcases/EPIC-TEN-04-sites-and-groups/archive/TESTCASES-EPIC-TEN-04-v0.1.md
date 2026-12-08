# Test cases - EPIC-TEN-04 User Stories - EPIC-TEN-04 Sites and groups (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 12 |
| Acceptance criteria | 51 |
| Criteria with at least one proposed case | 51 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 79 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 5 |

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

## US-TEN04-005 - A check names only an active group of the caller's tenant (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-005-A1 (AC-TEN-11-06) | Given a deactivated group, when a terminal sends a check naming that group, then the check is refused and no employee of the group is matched; the employees and their face data are not deleted and the employee count in the table does not change. | TC-TEN04-005-J01 (unit), TC-TEN04-005-P01 (API) | Proposed |
| TEN04-005-A2 (AC-TEN-11-07) | Given an employee belongs to group A, when a 1:N identification names group B, then the employee is not found; only the group named in the request is searched. | TC-TEN04-005-J02 (unit), TC-TEN04-005-P02 (API) | Proposed |
| TEN04-005-A3 (AC-SEC-TEN-11-03) | Given a terminal key of tenant A, when it names a group of tenant B in a check, then the check is refused and nothing of tenant B is searched. | TC-TEN04-005-S01 (security) | Proposed |
| TEN04-005-A4 (AC-SEC-TEN-11-09) | Given the check that reads the state of a group fails or cannot be read, when a check names that group, then the check is refused with the standard error and is never allowed. | TC-TEN04-005-S02 (security) | Proposed |

## US-TEN04-006 - Tenant Admin or Viewer reads the table of sites and groups

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-006-A1 (AC-TEN-11-01) | Given a Tenant Admin or Viewer opens Sites and Groups, when the page loads, then a table lists the sites and groups of that tenant with Name, Employees and State. | TC-TEN04-006-E01 (end-to-end), TC-TEN04-006-J01 (unit) | Proposed |
| TEN04-006-A2 (AC-TEN-11-10) | Given the tenant has no site or group, when the page opens, then it shows 'No sites or groups yet' and 'Create a group for each site or gate you want to search separately.' with a button Add group. | TC-TEN04-006-E02 (end-to-end), TC-TEN04-006-J02 (unit) | Proposed |
| TEN04-006-A3 (AC-SEC-TEN-11-04) | Given a call with no valid sign-in, when the page asks for the list and the server refuses, then the page shows nothing and takes the user to sign-in. | TC-TEN04-006-S01 (security) | Proposed |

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

## US-TEN04-009 - Tenant Admin deactivates and activates a group

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11), Deactivate group confirmation

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-009-A1 (AC-TEN-11-05) | Given an active group, when the admin chooses Deactivate, then the dialog 'Deactivate <name>?' says 'Checks against this group stop. Its <n> employees are kept, and you can activate the group again.'; Cancel leaves it active; Deactivate group makes it Deactivated. | TC-TEN04-009-E01 (end-to-end), TC-TEN04-009-J01 (unit) | Proposed |
| TEN04-009-A2 (AC-TEN-11-12) | Given a deactivated group, when the admin wants to use it again, then an Activate action brings it back with its employees. | TC-TEN04-009-E02 (end-to-end), TC-TEN04-009-J02 (unit) | Proposed |
| TEN04-009-A3 (AC-SEC-TEN-11-06) | Given a group in any state, when the page offers an action, then only the allowed one is offered (Deactivate for Active, Activate for Deactivated), and a refused change leaves the state shown unchanged. | TC-TEN04-009-S01 (security) | Proposed |

## US-TEN04-010 - Viewer reads sites and groups without any change action

Type FE | workflow W3 | screens TEN-11 Sites and Groups (WF-11), Viewer

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN04-010-A1 (AC-TEN-11-11) | Given a user with the Viewer role, when they open Sites and Groups, then they see the table and the note 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Add group, Rename and Deactivate are not offered. | TC-TEN04-010-E01 (end-to-end), TC-TEN04-010-J01 (unit) | Proposed |
| TEN04-010-A2 (AC-SEC-TEN-11-01) | Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the page shows the server's refusal and nothing changes. | TC-TEN04-010-S01 (security) | Proposed |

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

