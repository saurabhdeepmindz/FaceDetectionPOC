# Test cases - EPIC-TEN-06 EPIC-TEN-06 user stories (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 47 |
| Criteria with at least one proposed case | 47 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 95 |
| of which not tied to one criterion | 14 |
| of which proposed validation cases | 9 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN06-001 - Read the tenant's policy values and allowed ranges (server)

Type BE | workflow W11 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-001-AC01 (AC-TEN-13-01) | Given a Tenant Administrator, when the policy is read, then the reply holds the tenant's current match strictness (the platform default 0.42 until changed), the allowed range, the presence limits and the live-person pass mark. | TC-TEN06-001-J01 (unit), TC-TEN06-001-P01 (API) | Proposed |
| TEN06-001-AC02 (AC-TEN-13-08) | Given that ABC has not asked for per-group values, when the policy is read, then the scope is the whole tenant only; a group or site identifier in the request is not accepted (decision T-D5). | TC-TEN06-001-J02 (unit), TC-TEN06-001-P02 (API) | Proposed |
| TEN06-001-AC03 (AC-TEN-13-12) | Given a Viewer who reaches the page, when the policy is read, then the values are returned for reading (suggested; Appendix B point 4 may withdraw it). | TC-TEN06-001-J03 (unit), TC-TEN06-001-P03 (API) | Proposed |
| TEN06-001-AC04 (AC-SEC-TEN-13-01) | Given a signed-in administrator of tenant A, when they read the policy and put another tenant's identifier or site in the request, then the server returns nothing of tenant B, refuses with the standard error and records the attempt; the tenant is always taken from the session. | TC-TEN06-001-S01 (security) | Proposed |
| TEN06-001-AC05 (AC-SEC-TEN-13-03) | Given a Platform Super Admin or Platform Support user, when they call the tenant policy read or save, then the server refuses it with the standard error until a decision gives them a right (Appendix B point 5). | TC-TEN06-001-S02 (security) | Proposed |
| TEN06-001-AC06 (AC-SEC-TEN-13-04) | Given a request without a valid session or after the 15-minute idle limit, when it calls the policy routes, then it is refused and nothing is returned or saved. | TC-TEN06-001-S03 (security) | Proposed |
| TEN06-001-AC07 (AC-SEC-TEN-13-10) | Given any failure of the policy routes, when the server answers, then the body is the standard failure body without stack, query or library names. | TC-TEN06-001-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-001-C01 | contract | Proposed |

## US-TEN06-002 - Save the tenant's policy values (server)

Type BE | workflow W11 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-002-AC01 (AC-TEN-13-02) | Given a value inside the allowed range, when the administrator saves, then it is saved for the tenant and the reply confirms it; the next check of the tenant reads the new value (see US-TEN06-013). | TC-TEN06-002-J01 (unit), TC-TEN06-002-P01 (API) | Proposed |
| TEN06-002-AC02 (AC-TEN-13-05) | Given the presence limits (minimum face size, largest head angle), when valid values are saved, then both are saved for the tenant and the presence gate reads them from the same store. | TC-TEN06-002-J02 (unit), TC-TEN06-002-P02 (API) | Proposed |
| TEN06-002-AC03 (AC-TEN-13-06) | Given a live-person pass mark inside its allowed range, when it is saved, then it is stored for the tenant and the live-person check reads it. | TC-TEN06-002-J03 (unit), TC-TEN06-002-P03 (API) | Proposed |
| TEN06-002-AC04 (AC-SEC-TEN-13-02) | Given a Viewer, when they call the save of the policy directly on the API (with the button hidden or not), then the server refuses it, the stored values are unchanged and the refusal is recorded. | TC-TEN06-002-S01 (security) | Proposed |
| TEN06-002-AC05 (AC-SEC-TEN-13-01) | Given a signed-in administrator of tenant A, when they save the policy and put another tenant's identifier or site in the request, then nothing of tenant B changes, the standard error is returned and the attempt is recorded; the tenant is taken from the session. | TC-TEN06-002-S02 (security) | Proposed |
| TEN06-002-AC06 (AC-SEC-TEN-13-05) | Given a request whose strictness, face size, angle or pass mark is missing, not a number, negative, not finite, out of range or over-long, when it reaches the server (the browser check bypassed), then it is refused with the standard error naming the field and nothing is saved. | TC-TEN06-002-S03 (security) | Proposed |
| TEN06-002-AC07 (AC-SEC-TEN-13-06) | Given text with quote, comment or markup characters in any field of the request, when it is sent, then it is refused by the type check and never changes a query or is shown as markup. | TC-TEN06-002-S04 (security) | Proposed |
| TEN06-002-AC08 (AC-SEC-TEN-13-07) | Given Save changes pressed twice or the same request replayed, when the second arrives, then no second change record and no second change of value results. | TC-TEN06-002-S05 (security) | Proposed |
| TEN06-002-AC09 (AC-SEC-TEN-13-10) | Given any failure of the policy routes, when the server answers, then the body is the standard failure body without stack, query or library names. | TC-TEN06-002-S06 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-002-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN06-002-V01 | match_threshold: Finite number inside the current range -> VALUE_OUT_OF_RANGE, field named | Proposed |
| TC-TEN06-002-V02 | min_face_px: Whole number inside its range -> VALUE_OUT_OF_RANGE or VALIDATION_ERROR, field named | Proposed |
| TC-TEN06-002-V03 | max_head_angle_deg: Whole number inside its range -> As above | Proposed |
| TC-TEN06-002-V04 | liveness_threshold: Finite number inside its range -> As above | Proposed |

## US-TEN06-003 - Check every value against the range the platform allows

Type BE | workflow W11 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-003-AC01 (AC-TEN-13-03) | Given a match strictness outside the allowed range, when the administrator saves, then nothing is saved, the reply states the range, and the saved value stays as it was (W11 step 5). | TC-TEN06-003-J01 (unit), TC-TEN06-003-P01 (API) | Proposed |
| TEN06-003-AC02 (AC-TEN-13-07) | Given a presence limit or pass mark outside its allowed values, when the administrator saves, then nothing is saved and the reply names which value is not allowed and its range. | TC-TEN06-003-J02 (unit), TC-TEN06-003-P02 (API) | Proposed |
| TEN06-003-AC03 (AC-SEC-TEN-13-08) | Given the range check, when a save is made, then the range that is current at the moment of saving is applied by the server, never a range sent by the browser. | TC-TEN06-003-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-003-C01 | contract | Proposed |

## US-TEN06-004 - Record every policy change with who, when, old and new value

Type BE | workflow W11 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-004-AC01 (AC-TEN-13-09) | Given a saved change, when the save is answered, then the reply names the user, the date and time, the old value and the new value, and the same four facts are stored. | TC-TEN06-004-J01 (unit), TC-TEN06-004-P01 (API) | Proposed |
| TEN06-004-AC02 (AC-TEN-13-10) | Given a save in which no value differs from the stored one, when it is made, then no change record is written. | TC-TEN06-004-J02 (unit), TC-TEN06-004-P02 (API) | Proposed |
| TEN06-004-AC03 (AC-SEC-TEN-13-09) | Given a saved change, when the audit log is read, then it holds an entry with who, when, source address, old value and new value; and given a refused change, then the refusal is also logged; no entry can be edited or removed by a tenant user or by the application. | TC-TEN06-004-S01 (security) | Proposed |
| TEN06-004-AC04 (AC-SEC-TEN-13-07) | Given Save changes sent twice or the same request replayed, when the second arrives, then no second change record results. | TC-TEN06-004-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-004-C01 | contract | Proposed |

## US-TEN06-005 - Match Strictness and Policy page: current values, range and scope

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-005-AC01 (AC-TEN-13-01) | Given a Tenant Administrator, when they open Match Strictness and Policy, then the page shows 'Tune the checks within the limits the platform administrator set.', the current match strictness (0.42 until changed) with 'Allowed range 0.30 to 0.60, set by the platform administrator.', the presence limits and the live-person pass mark. | TC-TEN06-005-E01 (end-to-end), TC-TEN06-005-J01 (unit) | Proposed |
| TEN06-005-AC02 (AC-TEN-13-08) | Given that ABC has not asked for per-group values, when the administrator opens the Scope dropdown, then only 'Whole tenant' is offered, with 'One value for the whole tenant. A per-group value is added only if ABC asks (T-D5).' | TC-TEN06-005-E02 (end-to-end), TC-TEN06-005-J02 (unit) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-005-C01 | contract | Proposed |

## US-TEN06-006 - Match strictness control: slider and number box in step

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-006-AC01 (AC-TEN-13-04) | Given the slider and the number box, when the administrator moves one, then the other shows the same value; a value that is not a number is refused with a message beside the box. | TC-TEN06-006-E01 (end-to-end), TC-TEN06-006-J01 (unit) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-006-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN06-006-V01 | Match strictness: A number; text refused -> Message beside the box | Proposed |

## US-TEN06-007 - Save changes and the 'Saved, change recorded' confirmation

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-007-AC01 (AC-TEN-13-02) | Given a value inside the allowed range, when the administrator presses Save changes, then the page shows 'Saved, change recorded' and the toast 'Saved - The change is recorded.'; the next check uses the new value. | TC-TEN06-007-E01 (end-to-end), TC-TEN06-007-J01 (unit) | Proposed |
| TEN06-007-AC02 (AC-TEN-13-09) | Given a saved change, when the page confirms it, then the confirmation names the user, the date and time, the old and the new value, for example 'Meera Nair changed match strictness from 0.40 to 0.42 on 05-Dec-2026 at 10:12.' | TC-TEN06-007-E02 (end-to-end), TC-TEN06-007-J02 (unit) | Proposed |
| TEN06-007-AC03 (AC-TEN-13-10) | Given a save in which no value differs from the stored one, when the administrator presses Save changes, then the page says nothing changed and shows no change record. | TC-TEN06-007-E03 (end-to-end), TC-TEN06-007-J03 (unit) | Proposed |
| TEN06-007-AC04 (AC-SEC-TEN-13-07) | Given Save changes pressed twice, when the second press happens, then the button is already disabled and only one save is sent with one idempotency key. | TC-TEN06-007-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-007-C01 | contract | Proposed |

## US-TEN06-008 - Value outside the allowed range: message and nothing saved

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-008-AC01 (AC-TEN-13-03) | Given a match strictness outside the allowed range, when the administrator presses Save changes, then the page shows 'Value outside the allowed range', for example '0.72 is above the highest value allowed for this tenant (0.60). Choose a value from 0.30 to 0.60.', and the saved value stays as it was. | TC-TEN06-008-E01 (end-to-end), TC-TEN06-008-J01 (unit) | Proposed |
| TEN06-008-AC02 (AC-TEN-13-07) | Given a presence limit or pass mark outside its allowed values, when the administrator saves, then nothing is saved and a message beside the field says which value is not allowed and its range. | TC-TEN06-008-E02 (end-to-end), TC-TEN06-008-J02 (unit) | Proposed |
| TEN06-008-AC03 (AC-SEC-TEN-13-05) | Given the server refuses a missing, non-numeric, negative, not finite, out-of-range or over-long value, when the reply comes, then the page names the field and shows the range, and nothing is saved. | TC-TEN06-008-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-008-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN06-008-V01 | Match strictness: Inside the allowed range -> 'Value outside the allowed range' with the range | Proposed |
| TC-TEN06-008-V02 | Presence limits, pass mark: Inside their ranges -> Message beside the field | Proposed |

## US-TEN06-009 - Presence limits and live-person pass mark inputs

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-009-AC01 (AC-TEN-13-05) | Given the presence limits (Minimum face size (pixels), Largest head angle (degrees)), when the administrator enters valid values and saves, then both are saved for the tenant. | TC-TEN06-009-E01 (end-to-end), TC-TEN06-009-J01 (unit) | Proposed |
| TEN06-009-AC02 (AC-TEN-13-06) | Given a live-person pass mark inside its allowed range, when the administrator saves, then it is saved for the tenant; the page explains it with 'How sure the live-person check must be before a face counts.' | TC-TEN06-009-E02 (end-to-end), TC-TEN06-009-J02 (unit) | Proposed |
| TEN06-009-AC03 (AC-SEC-TEN-13-06) | Given text with quote, comment or markup characters typed in any field, when it is sent, then the number inputs refuse it and the server refuses it by the type check; it is never shown as markup. | TC-TEN06-009-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-009-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN06-009-V01 | Face size and angle: Whole numbers -> Message beside the field | Proposed |
| TC-TEN06-009-V02 | Pass mark: Number -> Message beside the field | Proposed |

## US-TEN06-010 - Cancel: show the saved values again

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-010-AC01 (AC-TEN-13-11) | Given unsaved edits, when the administrator presses Cancel, then the saved values are shown again and nothing is stored. | TC-TEN06-010-E01 (end-to-end), TC-TEN06-010-J01 (unit) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-010-C01 | contract | Proposed |

## US-TEN06-011 - Viewer: read-only Match Strictness and Policy page

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-011-AC01 (AC-TEN-13-12) | Given a Viewer who reaches the page, when it opens, then every field is read-only, Save changes and Cancel are not shown, and 'Read only - You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).' is shown. | TC-TEN06-011-E01 (end-to-end), TC-TEN06-011-J01 (unit) | Proposed |
| TEN06-011-AC02 (AC-SEC-TEN-13-02) | Given a Viewer, when a save is still sent, then the page shows the server's refusal and the stored values are unchanged. | TC-TEN06-011-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-011-C01 | contract | Proposed |

## US-TEN06-012 - Session ended while editing: no save, back to sign-in

Type FE | workflow W11 | screens TEN-13 Match Strictness and Policy (WF-13), HF-TEN-13-match-strictness-and-policy.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-012-AC01 (AC-SEC-TEN-13-04) | Given a request without a valid session or after the 15-minute idle limit, when the page calls the policy routes, then the call is refused, nothing is returned or saved, and the console goes to sign-in. | TC-TEN06-012-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-012-C01 | contract | Proposed |

## US-TEN06-013 - Checks read the saved values (recognition, presence gate, live-person)

Type INT | workflow W11 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-013-AC01 (AC-TEN-13-02) | Given a saved match strictness, when the next check of the tenant runs, then it uses the new value without any software change. | TC-TEN06-013-E01 (end-to-end), TC-TEN06-013-P01 (API) | Proposed |
| TEN06-013-AC02 (AC-TEN-13-05) | Given saved presence limits, when the next presence check runs, then it uses the new minimum face size and head angle. | TC-TEN06-013-E02 (end-to-end), TC-TEN06-013-P02 (API) | Proposed |
| TEN06-013-AC03 (AC-TEN-13-06) | Given a saved live-person pass mark, when the next live-person check runs, then it uses the new pass mark. | TC-TEN06-013-E03 (end-to-end), TC-TEN06-013-P03 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-013-C01 | contract | Proposed |

## US-TEN06-014 - Security test pack for match strictness and policy

Type INT | workflow W11 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-014-AC01 (AC-SEC-TEN-13-01) | Given a signed-in administrator of tenant A, when they read or save the policy and put another tenant's identifier or site in the request, then the server returns nothing of tenant B, changes nothing, refuses with the standard error and records the attempt; the tenant is always taken from the session. | TC-TEN06-014-S01 (security) | Proposed |
| TEN06-014-AC02 (AC-SEC-TEN-13-03) | Given a Platform Super Admin or Platform Support user, when they call the tenant policy read or save, then the server refuses it with the standard error until a decision gives them a right (Appendix B point 5). | TC-TEN06-014-S02 (security) | Proposed |
| TEN06-014-AC03 (AC-SEC-TEN-13-09) | Given a saved change, when the audit log is read, then it holds an entry with who, when, source address, old value and new value; and given a refused change, then the refusal is also logged; no entry can be edited or removed by a tenant user or by the application. | TC-TEN06-014-S03 (security) | Proposed |
| TEN06-014-AC04 (AC-SEC-TEN-13-11) | Given the build of this epic, when the dependency audit runs, then no new library is added by this epic and critical findings with a fix stop the build. | TC-TEN06-014-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN06-014-C01 | contract | Proposed |

