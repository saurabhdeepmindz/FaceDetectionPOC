# Test cases - EPIC-TEN-08 EPIC-TEN-08 Tenant usage - User stories (v0.3)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 8 |
| Acceptance criteria | 44 |
| Criteria with at least one proposed case | 44 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 112 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 6 |
| Functional cases added by S21: error and edge | 40 |
| Functional cases added by S21: contract | 2 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN08-001 - Read the tenant's usage: meter figures and checks per day

Type BE | workflow W10 Review logs and usage | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-001.1 (AC-TEN-15-01) | Given a tenant with an allowance of 300,000 and 186,400 checks this month, when the Tenant Administrator calls `GET /admin/v1/usage`, then `data.month` gives `checks_used` 186,400, `share_percent` 62 and the allowance 300,000. | TC-TEN08-001-J01 (unit), TC-TEN08-001-P01 (API) | Proposed |
| TEN08-001.2 (AC-TEN-15-02) | Given checks on several days, when the call is made, then `days` lists each day newest first with `checks` (billable) and `photos`. | TC-TEN08-001-J02 (unit), TC-TEN08-001-P02 (API) | Proposed |
| TEN08-001.3 (AC-TEN-15-03) | Given a check made of three photos, when the day is counted, then the day shows one more check and three more photos (P-D6); the counting itself is `usage_counter_service.py` of EPIC-API-02, this story only reads it. | TC-TEN08-001-J03 (unit), TC-TEN08-001-P03 (API) | Proposed |
| TEN08-001.4 (AC-TEN-15-04) | Given a month (or a range) is sent, when the figures are returned, then `data` gives the total of that month and each day in it. | TC-TEN08-001-J04 (unit), TC-TEN08-001-P04 (API) | Proposed |
| TEN08-001.5 (AC-TEN-15-05) | Given the Platform Super Admin changed the allowance in `tenant_limits`, when the call is next made, then `allowance` and `share_percent` use the new value. | TC-TEN08-001-J05 (unit), TC-TEN08-001-P05 (API) | Proposed |
| TEN08-001.6 (AC-TEN-15-06) | Given no check has been made in the month, when the call is made, then `empty` is true, `days` is empty and the allowance is still returned. | TC-TEN08-001-J06 (unit), TC-TEN08-001-P06 (API) | Proposed |
| TEN08-001.7 (AC-TEN-15-07) | Given the used checks reach or pass the allowance, when the call is made, then `limit_reached` is true and `share_percent` is shown as 100; what happens to further checks is open (Appendix B point 7). | TC-TEN08-001-J07 (unit), TC-TEN08-001-P07 (API) | Proposed |
| TEN08-001.8 (AC-SEC-TEN-15-01) | Given a signed-in user of tenant A, when they change a tenant identifier or a period parameter to reach tenant B's usage, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; the tenant always comes from the session. Uses `tenant_scope_service.py`. | TC-TEN08-001-S01 (security) | Proposed |
| TEN08-001.9 (AC-SEC-TEN-15-02) | Given a request without a valid session or after the 15-minute idle limit, when it calls the usage route, then it is refused (UNAUTHORIZED) and nothing is returned. Uses the session guard. | TC-TEN08-001-S02 (security) | Proposed |
| TEN08-001.10 (AC-SEC-TEN-15-03) | Given a Viewer, when they call any write method (POST, PUT, PATCH, DELETE) on the usage route, then the server refuses it; reading is allowed. | TC-TEN08-001-S03 (security) | Proposed |
| TEN08-001.11 (AC-SEC-TEN-15-04) | Given a Platform Super Admin or Platform Support user, when they call the tenant usage route, then it is refused (FORBIDDEN); they use the platform usage route for all tenants. | TC-TEN08-001-S04 (security) | Proposed |
| TEN08-001.12 (AC-SEC-TEN-15-05) | Given a period with a start after the end, a non-date, an impossible date or a span longer than the data kept, when it is sent, then the server refuses it with the standard error naming the field and nothing is returned. | TC-TEN08-001-S05 (security) | Proposed |
| TEN08-001.13 (AC-SEC-TEN-15-06) | Given hostile strings in the period parameters, when they are sent, then they are treated as plain text, the request is refused as invalid and no query is altered. | TC-TEN08-001-S06 (security) | Proposed |
| TEN08-001.14 (AC-SEC-TEN-15-10) | Given any failure of the usage route, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN08-001-S07 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN08-001-V01 | month: Format YYYY-MM, a real month, not in the future, within the usage kept -> INVALID_REQUEST naming `month` | Proposed |
| TC-TEN08-001-V02 | from / to: Real dates, `from` not after `to`, span within the data kept, both or neither -> INVALID_REQUEST naming the field | Proposed |
| TC-TEN08-001-V03 | any text value: Treated as plain text; never joined into a query -> Refused as invalid | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-001-P08 | alternative flow | API | No usage yet: `empty` is true; the allowance is still returned. |
| TC-TEN08-001-P09 | alternative flow | API | Allowance changed in the middle of a month: the new value is used at the next call. |
| TC-TEN08-001-P10 | alternative flow | API | A day without any check: returned with zeros so the table has no gaps (suggested; epic 9d says to be decided). |
| TC-TEN08-001-P11 | alternative flow | API | A range older than the day-level data kept (3 months, Annex C.5): refused as invalid with the oldest day available (Appendix B point 8). |
| TC-TEN08-001-P12 | alternative flow | API | Session ended meanwhile: UNAUTHORIZED, nothing returned (a call after the user ended the session). |
| TC-TEN08-001-P13 | named error | API | UNAUTHORIZED: No session or idle limit passed -> 401, nothing returned |
| TC-TEN08-001-P14 | named error | API | FORBIDDEN: Platform user, or a write method by a Viewer -> 403, attempt recorded |
| TC-TEN08-001-P15 | named error | API | INVALID_REQUEST: Period rule broken -> 400 naming the field |
| TC-TEN08-001-P16 | named error | API | SERVICE_UNAVAILABLE: Database down -> 503, nothing half-written |
| TC-TEN08-001-C01 | contract | contract | C-TEN08-01: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN08-002 - Export the usage of a chosen period as CSV

Type BE | workflow W10 Review logs and usage | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-002.1 (AC-TEN-15-09) | Given a chosen period, when the Tenant Administrator or Viewer calls the export, then a CSV with `day`, `checks` and `photos` for that period is returned. | TC-TEN08-002-J01 (unit), TC-TEN08-002-P01 (API) | Proposed |
| TEN08-002.2 (AC-TEN-15-10) | Given the export, when it is opened, then the sum of its rows equals the totals returned by the usage call for the same period. | TC-TEN08-002-J02 (unit), TC-TEN08-002-P02 (API) | Proposed |
| TEN08-002.3 (AC-SEC-TEN-15-05) | Given a period with a start after the end, a non-date, an impossible date or a span longer than the data kept, when it is sent to the export, then the server refuses it with the standard error naming the field and nothing is exported. | TC-TEN08-002-S01 (security) | Proposed |
| TEN08-002.4 (AC-SEC-TEN-15-06) | Given hostile strings in the period parameters of the export, when they are sent, then they are treated as plain text and no query is altered. | TC-TEN08-002-S02 (security) | Proposed |
| TEN08-002.5 (AC-SEC-TEN-15-07) | Given repeated export requests above the key or session rate, when they are sent, then they are limited with the standard error (RATE_LIMITED) and the wait time. | TC-TEN08-002-S03 (security) | Proposed |
| TEN08-002.6 (AC-SEC-TEN-15-08) | Given the usage reply and the CSV, when they are read, then they hold only dates and counts (no employee ID, no name, no photo, no key), and the CSV reply tells browsers not to store it (`Cache-Control: no-store`). | TC-TEN08-002-S04 (security) | Proposed |
| TEN08-002.7 (AC-SEC-TEN-15-09) | Given an export or a refused request, when it happens, then an administrator audit entry records who, what (period), when and result. | TC-TEN08-002-S05 (security) | Proposed |
| TEN08-002.8 (AC-SEC-TEN-15-10) | Given any failure of the export, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN08-002-S06 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN08-002-V01 | from / to: Required, real dates, `from` not after `to`, span within the data kept -> INVALID_REQUEST naming the field | Proposed |
| TC-TEN08-002-V02 | format: Must be `csv` -> INVALID_REQUEST naming `format` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-002-P03 | alternative flow | API | Period longer than the data kept: refused with the field named; nothing exported. |
| TC-TEN08-002-P04 | alternative flow | API | Too many exports in a short time: RATE_LIMITED with the wait time. |
| TC-TEN08-002-P05 | alternative flow | API | Period with no usage: a CSV with the header row only. |
| TC-TEN08-002-P06 | alternative flow | API | Session ended: UNAUTHORIZED; no file. |
| TC-TEN08-002-P07 | alternative flow | API | The platform administrator's route is different: platform users are refused here. |
| TC-TEN08-002-P08 | named error | API | INVALID_REQUEST: Period or format rule broken -> 400 naming the field, nothing exported |
| TC-TEN08-002-P09 | named error | API | RATE_LIMITED: Too many exports -> 429 with wait time |
| TC-TEN08-002-P10 | named error | API | FORBIDDEN: Platform user -> 403, attempt recorded |
| TC-TEN08-002-P11 | named error | API | UNAUTHORIZED: No session -> 401 |
| TC-TEN08-002-C01 | contract | contract | C-TEN08-02: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN08-003 - Allowance meter on the usage page

Type FE | workflow W10 Review logs and usage | screens TEN-15 Tenant Usage (HF-TEN-15-tenant-usage.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-003.1 (AC-TEN-15-01) | Given a tenant with an allowance, when the administrator opens Tenant Usage, then the meter shows the checks used this month, the share of the allowance and the allowance (for example 186,400 of 300,000 checks, 62%). | TC-TEN08-003-E01 (end-to-end), TC-TEN08-003-J01 (unit) | Proposed |
| TEN08-003.2 (AC-TEN-15-05) | Given the Platform Super Admin changed the allowance, when the page is next opened, then the meter shows the new allowance. | TC-TEN08-003-E02 (end-to-end), TC-TEN08-003-J02 (unit) | Proposed |
| TEN08-003.3 (AC-TEN-15-07) | Given the used checks reach the allowance, when the page is shown, then the meter is full and says so in words, not by colour alone; the page shows no statement about what happens to further checks (Appendix B point 7). | TC-TEN08-003-E03 (end-to-end), TC-TEN08-003-J03 (unit) | Proposed |
| TEN08-003.4 (AC-SEC-TEN-15-11) | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; this page adds no chart library, and one added later comes only from the approved registry. | TC-TEN08-003-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-003-E04 | alternative flow | end-to-end | Reply error: the page shows the contract error in plain words and no meter. |
| TC-TEN08-003-E05 | alternative flow | end-to-end | `empty` is true: the meter is not drawn; the No usage yet state of US-TEN08-004 is shown. |
| TC-TEN08-003-E06 | alternative flow | end-to-end | Session ended: the page leaves for sign-in and shows no figure. |
| TC-TEN08-003-E07 | named error | end-to-end | Contract errors: Any error of C-TEN08-01 -> Plain message in the meter place; no stale figure kept |

## US-TEN08-004 - Checks per day, month total and the No usage yet state

Type FE | workflow W10 Review logs and usage | screens TEN-15 Tenant Usage (HF-TEN-15-tenant-usage.html, states main and no usage yet)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-004.1 (AC-TEN-15-02) | Given checks have been made on several days, when the page loads, then the table lists each day (newest first) with the checks (billable) and the photos received. | TC-TEN08-004-E01 (end-to-end), TC-TEN08-004-J01 (unit) | Proposed |
| TEN08-004.2 (AC-TEN-15-03) | Given a check made of three photos, when the day is shown, then the table shows the photos received as three times the checks for that check (P-D6), as the server returns them. | TC-TEN08-004-E02 (end-to-end), TC-TEN08-004-J02 (unit) | Proposed |
| TEN08-004.3 (AC-TEN-15-04) | Given a month is chosen, when the figures are shown, then the page gives the total of that month and each day in it. The HF page has no period control yet (Appendix B point 2); a month selector is suggested. | TC-TEN08-004-E03 (end-to-end), TC-TEN08-004-J03 (unit) | Proposed |
| TEN08-004.4 (AC-TEN-15-06) | Given no check has been made, when the page opens, then it shows No usage yet, says that usage appears after the first check and shows the allowance. | TC-TEN08-004-E04 (end-to-end), TC-TEN08-004-J04 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-004-E05 | alternative flow | end-to-end | A day without checks: shown with zeros (suggested). |
| TC-TEN08-004-E06 | alternative flow | end-to-end | The selected month is older than the data kept: the server refusal is shown with the oldest month available. |
| TC-TEN08-004-E07 | alternative flow | end-to-end | Reply error: plain message, no table. |
| TC-TEN08-004-E08 | named error | end-to-end | Contract errors: Any error of C-TEN08-01 -> Message in place of the table |

## US-TEN08-005 - Export CSV button

Type FE | workflow W10 Review logs and usage | screens TEN-15 Tenant Usage (HF-TEN-15-tenant-usage.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-005.1 (AC-TEN-15-09) | Given a chosen period, when the administrator presses Export CSV, then a CSV with day, checks and photos for that period is downloaded. | TC-TEN08-005-E01 (end-to-end), TC-TEN08-005-J01 (unit) | Proposed |
| TEN08-005.2 (AC-TEN-15-10) | Given the export, when it is opened, then its totals equal the totals on the page for the same period. | TC-TEN08-005-E02 (end-to-end), TC-TEN08-005-J02 (unit) | Proposed |
| TEN08-005.3 (AC-SEC-TEN-15-05) | Given the export is refused because the period is invalid, when the page receives the error, then it shows the message naming the field and downloads nothing. | TC-TEN08-005-S01 (security) | Proposed |
| TEN08-005.4 (AC-SEC-TEN-15-07) | Given repeated Export CSV presses above the rate, when the server limits them, then the page shows the standard message with the wait time and the button stays off until the wait ends. | TC-TEN08-005-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN08-005-V01 | from / to (comfort check): Real dates, `from` not after `to` -> Message beside the field; the server checks again | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-005-E03 | alternative flow | end-to-end | Invalid period: the server message naming the field is shown; no file. |
| TC-TEN08-005-E04 | alternative flow | end-to-end | Rate limited: the wait time is shown. |
| TC-TEN08-005-E05 | alternative flow | end-to-end | Session ended: the page leaves for sign-in; no file. |
| TC-TEN08-005-E06 | alternative flow | end-to-end | Server error: a plain message; the user may press again. |
| TC-TEN08-005-E07 | named error | end-to-end | INVALID_REQUEST: Server refused the period -> Message naming the field |
| TC-TEN08-005-E08 | named error | end-to-end | RATE_LIMITED: Too many exports -> Wait time shown |

## US-TEN08-006 - Read-only view for a Viewer, refusals and end of session

Type FE | workflow W10 Review logs and usage | screens TEN-15 Tenant Usage (HF-TEN-15-tenant-usage.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-006.1 (AC-TEN-15-11) | Given a Viewer, when they open the page, then the notice You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9). is shown, the figures can be read and exported and nothing on the page changes data. | TC-TEN08-006-E01 (end-to-end), TC-TEN08-006-J01 (unit) | Proposed |
| TEN08-006.2 (AC-SEC-TEN-15-02) | Given the session ends (15-minute idle limit) while the page is open, when the user presses any control, then the page goes to sign-in and shows no usage figure. | TC-TEN08-006-S01 (security) | Proposed |
| TEN08-006.3 (AC-SEC-TEN-15-03) | Given a Viewer, when the page is shown, then it carries no control that changes data; a write that the server refuses is shown as a plain message. | TC-TEN08-006-S02 (security) | Proposed |
| TEN08-006.4 (AC-SEC-TEN-15-04) | Given a Platform Super Admin or Platform Support user reaches the page, when the server refuses the call, then the page shows a plain message that the platform usage report is the place for all tenants, and no tenant figure. | TC-TEN08-006-S03 (security) | Proposed |
| TEN08-006.5 (AC-SEC-TEN-15-10) | Given any failure of a usage call, when the page shows it, then only the plain message and the request id are shown, never a stack, query or path. | TC-TEN08-006-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-006-E02 | alternative flow | end-to-end | A Viewer presses Export CSV: allowed. |
| TC-TEN08-006-E03 | alternative flow | end-to-end | A platform user types the address: the server refuses; the page shows the message; no figure. |
| TC-TEN08-006-E04 | alternative flow | end-to-end | Two tabs: ending the session in one empties the other at its next call. |
| TC-TEN08-006-E05 | named error | end-to-end | UNAUTHORIZED: Session ended -> Go to sign-in |
| TC-TEN08-006-E06 | named error | end-to-end | FORBIDDEN: Platform user -> Plain message, no figure |

## US-TEN08-007 - Tenant usage equals the platform usage report

Type INT | workflow W10 Review logs and usage | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-007.1 (AC-TEN-15-08) | Given the same tenant and the same period, when the tenant page and the platform usage report are compared, then the checks, the photos and the day totals are equal. | TC-TEN08-007-E01 (end-to-end), TC-TEN08-007-P01 (API) | Proposed |
| TEN08-007.2 (AC-SEC-TEN-15-04) | Given a Platform Super Admin or Platform Support user, when they call the tenant usage route and then the platform usage route, then the first is refused and the second answers for all tenants. | TC-TEN08-007-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-007-P02 | alternative flow | API | A mismatch at the day edge: the failing test names the day; the shared day helper is the first suspect. |
| TC-TEN08-007-P03 | alternative flow | API | The platform report shows outcomes (matched, not matched, refused, spoof) that the tenant page does not (Appendix B point 5): only the shared columns are compared. |

## US-TEN08-008 - Usage epic test pack: tenant isolation, roles and build checks

Type INT | workflow W10 Review logs and usage | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-008.1 (AC-SEC-TEN-15-01) | Given users of two tenants, when each tries the other's usage through changed parameters, then nothing of the other tenant is returned and every attempt is recorded. | TC-TEN08-008-S01 (security) | Proposed |
| TEN08-008.2 (AC-SEC-TEN-15-03) | Given a Viewer, when every write method is tried on the usage route, then every one is refused and reading and exporting work. | TC-TEN08-008-S02 (security) | Proposed |
| TEN08-008.3 (AC-SEC-TEN-15-11) | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build. | TC-TEN08-008-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN08-008-P01 | alternative flow | API | A failed check blocks the release of the epic. |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

