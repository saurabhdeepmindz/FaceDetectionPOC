# Test cases - EPIC-TEN-06 EPIC-TEN-06 user stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 47 |
| Criteria with at least one proposed case | 47 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 162 |
| of which not tied to one criterion | 14 |
| of which proposed validation cases | 9 |
| Functional cases added by S21: error and edge | 55 |
| Functional cases added by S21: contract | 0 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 4, abuse 7, sweep 0, status matrix 0 | 11 |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-001-P04 | alternative flow | API | No session or after 15 minutes idle: UNAUTHORIZED, nothing returned. |
| TC-TEN06-001-P05 | alternative flow | API | A platform user: FORBIDDEN until a decision gives a right (Appendix B point 5). |
| TC-TEN06-001-P06 | alternative flow | API | A tenant or site identifier in the request: refused, the attempt recorded, nothing of tenant B returned. |
| TC-TEN06-001-P07 | alternative flow | API | The range service has no range for the tenant: platform default ranges are returned and flagged (suggested). |
| TC-TEN06-001-P08 | named error | API | UNAUTHORIZED: No valid session -> Standard error, nothing returned |
| TC-TEN06-001-P09 | named error | API | FORBIDDEN: Platform user or other role -> Standard error; refusal recorded |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-002-P04 | alternative flow | API | A value is missing, not a number or has quote or markup characters: VALIDATION_ERROR naming the field; nothing saved. |
| TC-TEN06-002-P05 | alternative flow | API | The same idempotency key arrives again: the first result is returned; no second change and no second record. |
| TC-TEN06-002-P06 | alternative flow | API | Two administrators save at nearly the same time: the later save wins and both changes are recorded with their old and new values (suggested). |
| TC-TEN06-002-P07 | alternative flow | API | A Viewer or platform user calls it directly: FORBIDDEN, stored values unchanged, refusal recorded. |
| TC-TEN06-002-P08 | named error | API | VALIDATION_ERROR: A value is missing or not a valid number -> HTTP 400, names the field |
| TC-TEN06-002-P09 | named error | API | VALUE_OUT_OF_RANGE: A value is outside the current range -> HTTP 400, range in the reply |
| TC-TEN06-002-P10 | named error | API | FORBIDDEN: Viewer or platform user -> HTTP 403; refusal recorded |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-003-P03 | alternative flow | API | The platform administrator narrowed the range after the tenant saved a value outside it: the saved value stays in use; the next save must be inside the new range (not stated, Appendix B). |
| TC-TEN06-003-P04 | alternative flow | API | No range for the tenant: the save is refused with a clear error until the range exists (suggested). |
| TC-TEN06-003-P05 | alternative flow | API | A range sent by the browser is ignored. |
| TC-TEN06-003-P06 | named error | API | VALUE_OUT_OF_RANGE: Value outside its range -> Reply with field, min, max and value |
| TC-TEN06-003-P07 | named error | API | RANGE_UNKNOWN: No range available -> Save refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-004-P03 | alternative flow | API | No value differs: no record. |
| TC-TEN06-004-P04 | alternative flow | API | The audit write fails: the whole save is rolled back; the old values stay (rollback test). |
| TC-TEN06-004-P05 | alternative flow | API | Replay of the same idempotency key: no second record. |
| TC-TEN06-004-P06 | alternative flow | API | Reading the records on a screen is not drawn (Appendix B point 6); out of this story. |
| TC-TEN06-004-P07 | named error | API | AUDIT_UNAVAILABLE: The audit write fails -> The save is rolled back |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-005-E03 | alternative flow | end-to-end | The call fails: the page shows the error and a Retry; the controls stay empty. |
| TC-TEN06-005-E04 | alternative flow | end-to-end | The session has ended: the console goes to sign-in. |
| TC-TEN06-005-E05 | alternative flow | end-to-end | No range returned: the page shows the platform default range and says so (suggested). |
| TC-TEN06-005-E06 | alternative flow | end-to-end | HF coverage: Change record note 'Who, when, old and new value are recorded for every change: for example Meera Nair, 05-Dec-2026 10:12, 0.40 to 0.42.' covered here; slider and number box behaviour moved to US-TEN06-006; Save changes and Cancel moved to US-TEN06-007 and US-TEN06-010; the saved and out-of-range states moved to US-TEN06-007 and US-TEN06-008; presence limits and pass mark moved to US-TEN06-009; the Read only banner moved to US-TEN06-011; Reset to default is not on the HF page and is out of scope (Appendix B point 7). |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-006-E02 | alternative flow | end-to-end | A typed number outside the range: it is accepted as typed and refused on Save (US-TEN06-008); the slider stays at its end. |
| TC-TEN06-006-E03 | alternative flow | end-to-end | Keyboard: arrow keys move the slider; the number box is reachable by Tab. |
| TC-TEN06-006-E04 | alternative flow | end-to-end | HF coverage: 'Higher is stricter.' hint covered here. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-007-E04 | alternative flow | end-to-end | VALUE_OUT_OF_RANGE or VALIDATION_ERROR: handled by US-TEN06-008. |
| TC-TEN06-007-E05 | alternative flow | end-to-end | FORBIDDEN: the refusal is shown, nothing changes. |
| TC-TEN06-007-E06 | alternative flow | end-to-end | The session ended: the console goes to sign-in (US-TEN06-012). |
| TC-TEN06-007-E07 | alternative flow | end-to-end | More than one value changed: one sentence per value (suggested). |
| TC-TEN06-007-E08 | alternative flow | end-to-end | HF coverage: Save changes covered here; 'Saved, change recorded' panel and toast covered here. |
| TC-TEN06-007-E09 | named error | end-to-end | FORBIDDEN: Role not allowed -> Refusal text, nothing changes |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-008-E03 | alternative flow | end-to-end | Several fields refused: one message per field. |
| TC-TEN06-008-E04 | alternative flow | end-to-end | The range returned differs from the one first shown (the platform changed it): the page updates the range text. |
| TC-TEN06-008-E05 | alternative flow | end-to-end | HF coverage: the red field border and message covered here; the HF page checks only match strictness in the browser, the other fields are checked by the server (covered). |
| TC-TEN06-008-E06 | named error | end-to-end | VALUE_OUT_OF_RANGE: Value outside its range -> Message with the range |
| TC-TEN06-008-E07 | named error | end-to-end | VALIDATION_ERROR: Value not valid -> Message naming the field |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-009-E03 | alternative flow | end-to-end | A non-number: refused beside the field. |
| TC-TEN06-009-E04 | alternative flow | end-to-end | Pass mark slider and box disagree: same rule as US-TEN06-006. |
| TC-TEN06-009-E05 | alternative flow | end-to-end | HF coverage: the labels, the default values (120, 20, 0.85) and the hint are covered; the unit and the single angle follow Appendix B point 3 and are not changed here. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-010-E02 | alternative flow | end-to-end | No edits: Cancel changes nothing. |
| TC-TEN06-010-E03 | alternative flow | end-to-end | A save in progress: Cancel is disabled until it ends. |
| TC-TEN06-010-E04 | alternative flow | end-to-end | HF coverage: Cancel covered here. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-011-E02 | alternative flow | end-to-end | The server refuses the read (if Appendix B point 4 is decided that way): the page shows the refusal. |
| TC-TEN06-011-E03 | alternative flow | end-to-end | HF coverage: the banner is covered here; its words 'and export it' do not fit this page (nothing to export): out of scope, wording suggested to be shortened (blue). |
| TC-TEN06-011-E04 | named error | end-to-end | FORBIDDEN: Save or read refused for a Viewer -> Refusal text, nothing changes |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-012-E01 | alternative flow | end-to-end | A save is in flight at the moment the session ends: refused; the page does not retry. |
| TC-TEN06-012-E02 | alternative flow | end-to-end | After signing in again the page opens with the saved values. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-013-P04 | alternative flow | API | A short cache delays the new value: the test checks the stated maximum delay (Appendix B point 9, suggested: next check after a short cache time). |
| TC-TEN06-013-P05 | alternative flow | API | The store cannot be read: the check epics decide the safe behaviour. |

### Journey W11 added by S22 (TC-TEN06-013-E04)

Case TC-TEN06-013-E04 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey W11 - Adjust match strictness for a group.** Trigger: Genuine employees are refused too often at a site. Precondition: Group exists. Outcome: New strictness saved and recorded.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Selects the group and changes the match strictness (person acts) | Match Strictness and Policy | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | the FDAPI platform | Within the limits set by the platform? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 3; No: go to step 4 |
| 3 | the FDAPI platform | Saves the value; records old and new (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 4 | the FDAPI platform | Refuses the change and shows the limit (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | Tenant Admin | Effect reviewed on the KPI Dashboard (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The value is outside the platform limits - the change is refused and the limit shown.

Check in the other module after the last step (dependency rows): reads M2 limits; writes M2 · T3.

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-04 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN06-014-P01 | alternative flow | API | A cross-tenant change succeeds: release blocked. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN06-014-S05 | A02: - |  | `@owasp A02   (-)` |
| TC-TEN06-014-S06 | A07: - |  | `@owasp A07   (-)` |
| TC-TEN06-014-S07 | A08: - |  | `@owasp A08   (-)` |
| TC-TEN06-014-S08 | A10: - |  | `@owasp A10   (-)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN06-01 GET /admin/v1/policy; C-TEN06-02 PUT /admin/v1/policy

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN06-014-S09 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN06-014-S10 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN06-014-S11 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN06-014-S12 | Forged id in the path | These routes carry no id in the path; the case then checks the ids and filters in the query and the body the same way (A01). |
| TC-TEN06-014-S13 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN06-014-S14 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN06-014-S15 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Tenant taken from the session only; identifier in path, query or body refused; nothing of tenant B returned | AC-SEC-TEN-13-01 | TC-TEN06-001-S01, TC-TEN06-002-S02, TC-TEN06-014-S01 | `@owasp A01 AC-SEC-TEN-13-01  (Tenant taken from the session only; identifier in )` |
| A01 | Viewer cannot save even by calling the API; refusal recorded | AC-SEC-TEN-13-02 | TC-TEN06-002-S01, TC-TEN06-011-S01 | `@owasp A01 AC-SEC-TEN-13-02  (Viewer cannot save even by calling the API; refusa)` |
| A01 | Viewer page is read-only in the browser (comfort only, server decides) | AC-SEC-TEN-13-02 | TC-TEN06-002-S01, TC-TEN06-011-S01 | `@owasp A01 AC-SEC-TEN-13-02  (Viewer page is read-only in the browser (comfort o)` |
| A01 | Platform Super Admin and Platform Support are refused on read and save | AC-SEC-TEN-13-03 | TC-TEN06-001-S02, TC-TEN06-014-S02 | `@owasp A01 AC-SEC-TEN-13-03  (Platform Super Admin and Platform Support are refu)` |
| A01 | No valid session or 15-minute idle: refused, nothing returned or saved | AC-SEC-TEN-13-04 | TC-TEN06-001-S03, TC-TEN06-012-S01 | `@owasp A01 AC-SEC-TEN-13-04  (No valid session or 15-minute idle: refused, nothi)` |
| A01 | Ended session while editing: save refused, back to sign-in | AC-SEC-TEN-13-04 | TC-TEN06-001-S03, TC-TEN06-012-S01 | `@owasp A01 AC-SEC-TEN-13-04  (Ended session while editing: save refused, back to)` |
| A02 | - |  | TC-TEN06-014-S05 | `@owasp A02   (-)` |
| A03 | Every field checked on the server: required, finite number, whole where stated, range, length; browser check bypassed | AC-SEC-TEN-13-05 | TC-TEN06-002-S03, TC-TEN06-008-S01 | `@owasp A03 AC-SEC-TEN-13-05  (Every field checked on the server: required, finit)` |
| A03 | Quote, comment or markup characters refused by the type check, never shown as markup | AC-SEC-TEN-13-06 | TC-TEN06-002-S04, TC-TEN06-009-S01 | `@owasp A03 AC-SEC-TEN-13-06  (Quote, comment or markup characters refused by the)` |
| A03 | Number inputs refuse text; messages drawn as text | AC-SEC-TEN-13-06 | TC-TEN06-002-S04, TC-TEN06-009-S01 | `@owasp A03 AC-SEC-TEN-13-06  (Number inputs refuse text; messages drawn as text)` |
| A03 | Server messages (field, range) shown back as plain text | AC-SEC-TEN-13-05 | TC-TEN06-002-S03, TC-TEN06-008-S01 | `@owasp A03 AC-SEC-TEN-13-05  (Server messages (field, range) shown back as plain)` |
| A04 | Range applied is the one current at the moment of saving, read by the server; none accepted from the browser | AC-SEC-TEN-13-08 | TC-TEN06-003-S01 | `@owasp A04 AC-SEC-TEN-13-08  (Range applied is the one current at the moment of )` |
| A04 | Save pressed twice or replayed: one change and one record (Idempotency-Key) | AC-SEC-TEN-13-07 | TC-TEN06-002-S05, TC-TEN06-004-S02, TC-TEN06-007-S01 | `@owasp A04 AC-SEC-TEN-13-07  (Save pressed twice or replayed: one change and one)` |
| A04 | Button disabled while saving; one request with one key per press | AC-SEC-TEN-13-07 | TC-TEN06-002-S05, TC-TEN06-004-S02, TC-TEN06-007-S01 | `@owasp A04 AC-SEC-TEN-13-07  (Button disabled while saving; one request with one)` |
| A05 | Any failure answers with the standard failure body: no stack, query or library names | AC-SEC-TEN-13-10 | TC-TEN06-001-S04, TC-TEN06-002-S06 | `@owasp A05 AC-SEC-TEN-13-10  (Any failure answers with the standard failure body)` |
| A06 | No library added by this epic; dependency audit stops the build on a critical finding with a fix | AC-SEC-TEN-13-11 | TC-TEN06-014-S04 | `@owasp A06 AC-SEC-TEN-13-11  (No library added by this epic; dependency audit st)` |
| A07 | - |  | TC-TEN06-014-S06 | `@owasp A07   (-)` |
| A08 | - |  | TC-TEN06-014-S07 | `@owasp A08   (-)` |
| A09 | Saved change: who, when, source address, old and new value written; no edit or delete by a tenant user or the application | AC-SEC-TEN-13-09 | TC-TEN06-004-S01, TC-TEN06-014-S03 | `@owasp A09 AC-SEC-TEN-13-09  (Saved change: who, when, source address, old and n)` |
| A09 | Refused change (out of range, Viewer, platform user, other tenant) also logged | AC-SEC-TEN-13-09 | TC-TEN06-004-S01, TC-TEN06-014-S03 | `@owasp A09 AC-SEC-TEN-13-09  (Refused change (out of range, Viewer, platform use)` |
| A10 | - |  | TC-TEN06-014-S08 | `@owasp A10   (-)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

