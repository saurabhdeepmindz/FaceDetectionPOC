# Test cases - EPIC-TEN-08 EPIC-TEN-08 Tenant usage - User stories (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 8 |
| Acceptance criteria | 44 |
| Criteria with at least one proposed case | 44 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 70 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 6 |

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

## US-TEN08-003 - Allowance meter on the usage page

Type FE | workflow W10 Review logs and usage | screens TEN-15 Tenant Usage (HF-TEN-15-tenant-usage.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-003.1 (AC-TEN-15-01) | Given a tenant with an allowance, when the administrator opens Tenant Usage, then the meter shows the checks used this month, the share of the allowance and the allowance (for example 186,400 of 300,000 checks, 62%). | TC-TEN08-003-E01 (end-to-end), TC-TEN08-003-J01 (unit) | Proposed |
| TEN08-003.2 (AC-TEN-15-05) | Given the Platform Super Admin changed the allowance, when the page is next opened, then the meter shows the new allowance. | TC-TEN08-003-E02 (end-to-end), TC-TEN08-003-J02 (unit) | Proposed |
| TEN08-003.3 (AC-TEN-15-07) | Given the used checks reach the allowance, when the page is shown, then the meter is full and says so in words, not by colour alone; the page shows no statement about what happens to further checks (Appendix B point 7). | TC-TEN08-003-E03 (end-to-end), TC-TEN08-003-J03 (unit) | Proposed |
| TEN08-003.4 (AC-SEC-TEN-15-11) | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; this page adds no chart library, and one added later comes only from the approved registry. | TC-TEN08-003-S01 (security) | Proposed |

## US-TEN08-004 - Checks per day, month total and the No usage yet state

Type FE | workflow W10 Review logs and usage | screens TEN-15 Tenant Usage (HF-TEN-15-tenant-usage.html, states main and no usage yet)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-004.1 (AC-TEN-15-02) | Given checks have been made on several days, when the page loads, then the table lists each day (newest first) with the checks (billable) and the photos received. | TC-TEN08-004-E01 (end-to-end), TC-TEN08-004-J01 (unit) | Proposed |
| TEN08-004.2 (AC-TEN-15-03) | Given a check made of three photos, when the day is shown, then the table shows the photos received as three times the checks for that check (P-D6), as the server returns them. | TC-TEN08-004-E02 (end-to-end), TC-TEN08-004-J02 (unit) | Proposed |
| TEN08-004.3 (AC-TEN-15-04) | Given a month is chosen, when the figures are shown, then the page gives the total of that month and each day in it. The HF page has no period control yet (Appendix B point 2); a month selector is suggested. | TC-TEN08-004-E03 (end-to-end), TC-TEN08-004-J03 (unit) | Proposed |
| TEN08-004.4 (AC-TEN-15-06) | Given no check has been made, when the page opens, then it shows No usage yet, says that usage appears after the first check and shows the allowance. | TC-TEN08-004-E04 (end-to-end), TC-TEN08-004-J04 (unit) | Proposed |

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

## US-TEN08-007 - Tenant usage equals the platform usage report

Type INT | workflow W10 Review logs and usage | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-007.1 (AC-TEN-15-08) | Given the same tenant and the same period, when the tenant page and the platform usage report are compared, then the checks, the photos and the day totals are equal. | TC-TEN08-007-E01 (end-to-end), TC-TEN08-007-P01 (API) | Proposed |
| TEN08-007.2 (AC-SEC-TEN-15-04) | Given a Platform Super Admin or Platform Support user, when they call the tenant usage route and then the platform usage route, then the first is refused and the second answers for all tenants. | TC-TEN08-007-S01 (security) | Proposed |

## US-TEN08-008 - Usage epic test pack: tenant isolation, roles and build checks

Type INT | workflow W10 Review logs and usage | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN08-008.1 (AC-SEC-TEN-15-01) | Given users of two tenants, when each tries the other's usage through changed parameters, then nothing of the other tenant is returned and every attempt is recorded. | TC-TEN08-008-S01 (security) | Proposed |
| TEN08-008.2 (AC-SEC-TEN-15-03) | Given a Viewer, when every write method is tried on the usage route, then every one is refused and reading and exporting work. | TC-TEN08-008-S02 (security) | Proposed |
| TEN08-008.3 (AC-SEC-TEN-15-11) | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build. | TC-TEN08-008-S03 (security) | Proposed |

