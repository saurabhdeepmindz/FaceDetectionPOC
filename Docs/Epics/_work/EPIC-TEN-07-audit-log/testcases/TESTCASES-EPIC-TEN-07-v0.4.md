# Test cases - EPIC-TEN-07 EPIC-TEN-07 user stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 15 |
| Acceptance criteria | 62 |
| Criteria with at least one proposed case | 62 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 177 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 8 |
| Functional cases added by S21: error and edge | 58 |
| Functional cases added by S21: contract | 6 |
| Functional cases added by S21: keyboard | 1 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 2, abuse 7, sweep 0, status matrix 0 | 9 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN07-001 - Record one row per check in a log nobody can change

Type BE | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-001-AC01 (AC-TEN-14-01) | Given a check has been made, when the log is written, then it holds one row with time, key (prefix), employee, group, outcome, reason code, score and time taken. | TC-TEN07-001-J01 (unit), TC-TEN07-001-P01 (API) | Proposed |
| TEN07-001-AC02 (AC-TEN-14-03) | Given any row, reply or export of this epic, when it is read, then no photo and no face data is in it. | TC-TEN07-001-J02 (unit), TC-TEN07-001-P02 (API) | Proposed |
| TEN07-001-AC03 (AC-TEN-14-04) | Given the log, when anyone looks for a way to edit or delete an entry, then the service has no update or delete method and the API has no route for it. | TC-TEN07-001-J03 (unit), TC-TEN07-001-P03 (API) | Proposed |
| TEN07-001-AC04 (AC-TEN-14-14) | Given an employee whose data was deleted, when earlier rows are read, then they remain for the retention period, hold the employee ID only and no face data (T-D6). | TC-TEN07-001-J04 (unit), TC-TEN07-001-P04 (API) | Proposed |
| TEN07-001-AC05 (AC-SEC-TEN-14-12) | Given any reply, row, detail panel, log line or export, when it is read, then it holds no photo, no face template, no password, no key secret and no token; the key shows its prefix only. | TC-TEN07-001-S01 (security) | Proposed |
| TEN07-001-AC06 (AC-SEC-TEN-14-14) | Given an existing entry, when anyone tries to change or remove it through the application, then the attempt is refused and any change made behind the application is detected; only the retention job removes entries. | TC-TEN07-001-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-001-P05 | alternative flow | API | A check refused before an employee was identified: the employee is empty and shows as a dash. |
| TC-TEN07-001-P06 | alternative flow | API | The write fails: the pipeline decides the check outcome; no partial row remains. |
| TC-TEN07-001-P07 | alternative flow | API | An employee is deleted later: the rows keep the employee ID by value and nothing else (T-D6). |
| TC-TEN07-001-P08 | alternative flow | API | Someone changes a row behind the application: the change is detected. |
| TC-TEN07-001-P09 | named error | API | LOG_WRITE_FAILED: Row cannot be written -> Pipeline decides; no partial row |
| TC-TEN07-001-C01 | contract | contract | C-TEN07-05: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN07-002 - Read and filter the tenant's log (console route)

Type BE | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-002-AC01 (AC-TEN-14-05) | Given the filters, when a time range, an employee ID, a group, an outcome or a reason code are sent (alone or together), then only the rows that match all chosen filters are returned. | TC-TEN07-002-J01 (unit), TC-TEN07-002-P01 (API) | Proposed |
| TEN07-002-AC02 (AC-TEN-14-06) | Given a signed-in user of tenant A, when they read the log through the console, then only tenant A's rows are returned. | TC-TEN07-002-J02 (unit), TC-TEN07-002-P02 (API) | Proposed |
| TEN07-002-AC03 (AC-TEN-14-08) | Given more rows than one page, when the list is returned, then it is paged (50 by default, at most 200) with a cursor. | TC-TEN07-002-J03 (unit), TC-TEN07-002-P03 (API) | Proposed |
| TEN07-002-AC04 (AC-TEN-14-11) | Given the cloud-hosted service, when a period older than 3 months is asked for, then no entry is returned and the reply carries the retention so the page can say so. | TC-TEN07-002-J04 (unit), TC-TEN07-002-P04 (API) | Proposed |
| TEN07-002-AC05 (AC-SEC-TEN-14-01) | Given a signed-in user of tenant A, when they change a check identifier, filter value or tenant identifier in a request to the log or detail call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded. | TC-TEN07-002-S01 (security) | Proposed |
| TEN07-002-AC06 (AC-SEC-TEN-14-02) | Given a Viewer, when they call any write or delete on the log, then the server refuses it; reading and exporting are allowed. | TC-TEN07-002-S02 (security) | Proposed |
| TEN07-002-AC07 (AC-SEC-TEN-14-03) | Given a Platform Super Admin or Platform Support user, when they call the tenant log, then the server refuses it until a decision gives them a right (Appendix B). | TC-TEN07-002-S03 (security) | Proposed |
| TEN07-002-AC08 (AC-SEC-TEN-14-05) | Given a direct call that asks for entries older than the retention period, when it reaches the server, then nothing older is returned. | TC-TEN07-002-S04 (security) | Proposed |
| TEN07-002-AC09 (AC-SEC-TEN-14-06) | Given a filter value that is not valid (an employee ID over 64 characters, a reason code with spaces or symbols, an outcome not on the list, an end before the start, or a sort or filter name not on the allowed list), when it is sent, then the server refuses it with the standard error naming the field and no query is changed. | TC-TEN07-002-S05 (security) | Proposed |
| TEN07-002-AC10 (AC-SEC-TEN-14-07) | Given hostile strings (quote, comment, statement separator) in the Employee ID or Reason code filter, when they are sent, then they are treated as plain text and return no extra rows. | TC-TEN07-002-S06 (security) | Proposed |
| TEN07-002-AC11 (AC-SEC-TEN-14-10) | Given a page size above 200 or more requests per minute than the key's limit, when it is sent, then it is refused or limited with the standard error (429 with the wait time for the rate). | TC-TEN07-002-S07 (security) | Proposed |
| TEN07-002-AC12 (AC-SEC-TEN-14-16) | Given any failure of the log routes, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN07-002-S08 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN07-002-V01 | employee_id: Up to 64 characters, allowed characters only -> VALIDATION_ERROR, field named | Proposed |
| TC-TEN07-002-V02 | reason_code: Capitals, digits, underscore -> VALIDATION_ERROR | Proposed |
| TC-TEN07-002-V03 | outcome: On the list -> VALIDATION_ERROR | Proposed |
| TC-TEN07-002-V04 | from, to: Valid times; end not before start; not older than retention -> VALIDATION_ERROR | Proposed |
| TC-TEN07-002-V05 | limit: 1 to 200 -> VALIDATION_ERROR | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-002-P05 | alternative flow | API | An invalid filter (employee ID over 64 characters, reason code with spaces or symbols, outcome not on the list, end before start, unknown sort or filter name): VALIDATION_ERROR naming the field; no query changes. |
| TC-TEN07-002-P06 | alternative flow | API | A page size above 200 or too many requests per minute: refused or limited with the standard error (429 with the wait time). |
| TC-TEN07-002-P07 | alternative flow | API | A period older than the retention period: no rows; `meta` says what is available. |
| TC-TEN07-002-P08 | alternative flow | API | Hostile text in Employee ID or Reason code: treated as plain text, no extra rows. |
| TC-TEN07-002-P09 | alternative flow | API | A check identifier or tenant identifier of tenant B is sent: nothing returned, standard error, attempt recorded. |
| TC-TEN07-002-P10 | named error | API | VALIDATION_ERROR: Filter not valid -> HTTP 400, names the field |
| TC-TEN07-002-P11 | named error | API | FORBIDDEN: Platform user or write attempt -> HTTP 403; attempt recorded |
| TC-TEN07-002-P12 | named error | API | RATE_LIMITED: Too many requests -> HTTP 429 with the wait time |
| TC-TEN07-002-C01 | contract | contract | C-TEN07-01: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN07-003 - Detail of one check: scores and time by step

Type BE | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-003-AC01 (AC-TEN-14-02) | Given a row, when the detail is requested, then it holds outcome, key, employee, group, number of photos (counted as one check), match score with the strictness used, live-person score with the pass mark, and the time of each step (decode, detect, live-person check, embed, search, record). | TC-TEN07-003-J01 (unit), TC-TEN07-003-P01 (API) | Proposed |
| TEN07-003-AC02 (AC-TEN-14-03) | Given the detail reply, when it is read, then no photo and no face data is in it. | TC-TEN07-003-J02 (unit), TC-TEN07-003-P02 (API) | Proposed |
| TEN07-003-AC03 (AC-SEC-TEN-14-01) | Given a signed-in user of tenant A, when they change the check identifier in the detail call to one of tenant B, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded. | TC-TEN07-003-S01 (security) | Proposed |
| TEN07-003-AC04 (AC-SEC-TEN-14-12) | Given the detail reply, when it is read, then it holds no photo, no face template, no password, no key secret and no token; the key shows its prefix only. | TC-TEN07-003-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-003-P03 | alternative flow | API | Unknown id or another tenant's check: NOT_FOUND, the same answer, attempt recorded. |
| TC-TEN07-003-P04 | alternative flow | API | The row is older than the retention period: NOT_FOUND. |
| TC-TEN07-003-P05 | named error | API | NOT_FOUND: Unknown id or another tenant's check -> HTTP 404, same body |
| TC-TEN07-003-C01 | contract | contract | C-TEN07-02: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN07-004 - Export the filtered log as CSV

Type BE | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-004-AC01 (AC-TEN-14-09) | Given the filters chosen, when an export is requested, then a CSV of the same filtered rows is returned (Annex G.8: a tenant administrator can read and export its own rows). | TC-TEN07-004-J01 (unit), TC-TEN07-004-P01 (API) | Proposed |
| TEN07-004-AC02 (AC-SEC-TEN-14-09) | Given an employee ID that begins with =, +, - or @, when the log is exported to CSV, then the cell is neutralised so a spreadsheet does not run it. | TC-TEN07-004-S01 (security) | Proposed |
| TEN07-004-AC03 (AC-SEC-TEN-14-11) | Given an export for a very large period, when it is requested, then the export is limited in size or run as a queued job, so one request cannot stop other tenants' checks. | TC-TEN07-004-S02 (security) | Proposed |
| TEN07-004-AC04 (AC-SEC-TEN-14-13) | Given a CSV download, when the reply headers are read, then it tells browsers and proxies not to store it. | TC-TEN07-004-S03 (security) | Proposed |
| TEN07-004-AC05 (AC-SEC-TEN-14-15) | Given a CSV export or a refused request on the log, when it happens, then an administrator audit entry records who, what (period and filters), when and result. | TC-TEN07-004-S04 (security) | Proposed |
| TEN07-004-AC06 (AC-SEC-TEN-14-12) | Given a CSV download, when it is read, then it holds no photo, face template, password, key secret or token; the key shows its prefix only. | TC-TEN07-004-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-004-P02 | alternative flow | API | The export is too large: refused with EXPORT_TOO_LARGE (or queued as a job; Appendix B), so other tenants' checks are not slowed. |
| TC-TEN07-004-P03 | alternative flow | API | A refused request (wrong role, invalid filter): audited as a refusal. |
| TC-TEN07-004-P04 | alternative flow | API | A cell begins with =, +, - or @: it is prefixed so a spreadsheet does not run it. |
| TC-TEN07-004-P05 | named error | API | EXPORT_TOO_LARGE: Period or rows above the limit -> HTTP 400, narrow the filters |
| TC-TEN07-004-P06 | named error | API | VALIDATION_ERROR: Filter not valid -> HTTP 400, names the field |
| TC-TEN07-004-C01 | contract | contract | C-TEN07-03: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN07-005 - Read the log with an administrator-scope key (GET /v1/telemetry/logs)

Type BE | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-005-AC01 (AC-TEN-14-06) | Given a call with the key of tenant A, when it reads the log through `GET /v1/telemetry/logs`, then only tenant A's rows are returned. | TC-TEN07-005-J01 (unit), TC-TEN07-005-P01 (API) | Proposed |
| TEN07-005-AC02 (AC-SEC-TEN-14-04) | Given the key-based call GET /v1/telemetry/logs, when it is called with a missing, wrong, revoked or device-scope key, then it is refused (401 or 403) and the tenant is always the tenant of the key. | TC-TEN07-005-S01 (security) | Proposed |
| TEN07-005-AC03 (AC-SEC-TEN-14-10) | Given a page size above 200 or more requests per minute than the key's limit, when it is sent, then it is refused or limited with the standard error (429 with the wait time). | TC-TEN07-005-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-005-P02 | alternative flow | API | Missing, wrong, revoked or device-scope key: refused (401 or 403). |
| TC-TEN07-005-P03 | alternative flow | API | Over the key's limit: RATE_LIMITED with `Retry-After`. |
| TC-TEN07-005-P04 | alternative flow | API | Filter invalid: VALIDATION_ERROR. |
| TC-TEN07-005-P05 | named error | API | UNAUTHORIZED: Key missing, wrong or revoked -> HTTP 401 |
| TC-TEN07-005-P06 | named error | API | FORBIDDEN: Device-scope key -> HTTP 403 |
| TC-TEN07-005-C01 | contract | contract | C-TEN07-04: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN07-006 - Remove entries older than the retention period

Type BE | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-006-AC01 (AC-TEN-14-12) | Given an entry older than 3 months, when the daily retention job runs, then the entry is removed. | TC-TEN07-006-J01 (unit), TC-TEN07-006-P01 (API) | Proposed |
| TEN07-006-AC02 (AC-TEN-14-13) | Given an on-premise delivery, when the retention is read, then it is 3 months until ABC says otherwise (T-D4), and the period can be changed by ABC's administrator (Q-003 suggestion). | TC-TEN07-006-J02 (unit), TC-TEN07-006-P02 (API) | Proposed |
| TEN07-006-AC03 (AC-SEC-TEN-14-14) | Given an entry, when anyone tries to remove it through the application, then it is refused; only the retention job removes entries. | TC-TEN07-006-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-006-P03 | alternative flow | API | The job fails: alert; it runs again next day. |
| TC-TEN07-006-P04 | alternative flow | API | The on-premise period is changed: the new period applies from the next run; a longer period never recovers dropped data. |
| TC-TEN07-006-P05 | alternative flow | API | Erasure of rows on request (Annex C.5, G.6) is not decided (Appendix B point 4). |
| TC-TEN07-006-P06 | named error | API | JOB_FAILED: Job cannot finish -> Alert; next run retries |
| TC-TEN07-006-C01 | contract | contract | C-TEN07-06: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN07-007 - Audit Log Viewer: log table and paging

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-007-AC01 (AC-TEN-14-01) | Given checks have been made, when the administrator opens the Audit Log Viewer ('What happened at each gate: one row per check.'), then each check is one row with Time, Key, Employee, Group, Outcome, Reason code, Score and Time taken, for example 05-Dec 09:41:07, fdk_8f2a, E-1001, Pune Plant - Gate 1, Verified, -, 0.91, 186 ms. | TC-TEN07-007-E01 (end-to-end), TC-TEN07-007-J01 (unit) | Proposed |
| TEN07-007-AC02 (AC-TEN-14-08) | Given more rows than one page, when the list is shown, then it is paged (50 by default, at most 200) and the next page is read with the cursor. | TC-TEN07-007-E02 (end-to-end), TC-TEN07-007-J02 (unit) | Proposed |
| TEN07-007-AC03 (AC-TEN-14-14) | Given an employee whose data was deleted, when the rows are read, then the Employee cell shows the employee ID only, with 'deleted employee, ID only (T-D6)', and a check refused before an employee was identified shows a dash. | TC-TEN07-007-E03 (end-to-end), TC-TEN07-007-J03 (unit) | Proposed |
| TEN07-007-AC04 (AC-SEC-TEN-14-08) | Given a row whose employee ID or reason text holds markup or script, when it is shown in the table, then it appears as text and does not run. | TC-TEN07-007-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-007-E04 | alternative flow | end-to-end | The call fails: the page shows the error and a Retry; no stale rows. |
| TC-TEN07-007-E05 | alternative flow | end-to-end | The session has ended: the console goes to sign-in. |
| TC-TEN07-007-E06 | alternative flow | end-to-end | A very long employee ID is cut with a tooltip. |
| TC-TEN07-007-E07 | alternative flow | end-to-end | HF coverage: the table and its columns covered here; the filters moved to US-TEN07-008; No results moved to US-TEN07-009; the detail panel moved to US-TEN07-010; Export CSV moved to US-TEN07-011; the retention note moved to US-TEN07-012; the Read only banner moved to US-TEN07-013; the time zone is not labelled on the HF page (Appendix B point 8): suggested label 'IST' (blue). |
| TC-TEN07-007-E08 | named error | end-to-end | SERVICE_UNAVAILABLE: List call fails -> Message and Retry |
| TC-TEN07-007-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Check at 05-Dec-2026 09:41:07" (HF-TEN-14-audit-log-viewer.html) |

## US-TEN07-008 - Filters: time, employee, group, outcome, reason code

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-008-AC01 (AC-TEN-14-05) | Given the filter bar, when the administrator sets From and To, an Employee ID, a Group (All groups, Pune Plant - Gate 1 and so on), an Outcome (All outcomes, Verified, Refused, Spoof blocked) or a Reason code, alone or together, then only the rows that match all chosen filters are listed. | TC-TEN07-008-E01 (end-to-end), TC-TEN07-008-J01 (unit) | Proposed |
| TEN07-008-AC02 (AC-TEN-14-10) | Given the page opens without a choice, when it loads, then it shows the current day (00:00 to 23:59), as the page does. | TC-TEN07-008-E02 (end-to-end), TC-TEN07-008-J02 (unit) | Proposed |
| TEN07-008-AC03 (AC-SEC-TEN-14-06) | Given the server refuses a filter value (an employee ID over 64 characters, a reason code with spaces or symbols, an outcome not on the list, an end before the start), when the reply comes, then the page names the field and shows no rows from that request. | TC-TEN07-008-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN07-008-V01 | Employee ID: Up to 64 characters -> Message beside the field | Proposed |
| TC-TEN07-008-V02 | Reason code: Capitals, digits, underscore -> Message beside the field | Proposed |
| TC-TEN07-008-V03 | From, To: End not before start -> Message beside the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-008-E03 | alternative flow | end-to-end | End before start: the page says so before sending (comfort); the server refuses anyway. |
| TC-TEN07-008-E04 | alternative flow | end-to-end | Employee ID over 64 characters or a reason code with spaces: refused beside the field. |
| TC-TEN07-008-E05 | alternative flow | end-to-end | The Group list cannot be read: the filter shows All groups only and says so. |
| TC-TEN07-008-E06 | alternative flow | end-to-end | HF coverage: the placeholder texts 'Employee ID' and 'Reason code', the group and outcome lists are covered here. |
| TC-TEN07-008-E07 | named error | end-to-end | VALIDATION_ERROR: Server refuses a filter -> Message beside the field |

## US-TEN07-009 - No results and Clear filters

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-009-AC01 (AC-TEN-14-07) | Given no row matches, when the filters are applied, then the page shows 'No results - No check matches these filters. Widen the time range or clear a filter.' and a Clear filters button that restores the unfiltered list. | TC-TEN07-009-E01 (end-to-end), TC-TEN07-009-J01 (unit) | Proposed |
| TEN07-009-AC02 (AC-TEN-14-11) | Given a period older than 3 months is asked for, when the server returns no entry, then the page states that cloud-hosted logs are kept for 3 months. | TC-TEN07-009-E02 (end-to-end), TC-TEN07-009-J02 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-009-E03 | alternative flow | end-to-end | The call failed (not an empty result): the error state is shown instead. |
| TC-TEN07-009-E04 | alternative flow | end-to-end | HF coverage: the No results text and Clear filters covered here. |

## US-TEN07-010 - Detail panel for one check

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-010-AC01 (AC-TEN-14-02) | Given a row, when the administrator opens its time, then the panel 'Check at 05-Dec-2026 09:41:07' shows Outcome, Key, Employee, Group, Photos in the check (3, counted as one check), Match score with the strictness used (0.91, strictness 0.42), Live-person score with the pass mark (0.97, pass mark 0.85), and Time taken by step (Decode, Detect, Live-person check, Embed, Search, Record, Total). | TC-TEN07-010-E01 (end-to-end), TC-TEN07-010-J01 (unit) | Proposed |
| TEN07-010-AC02 (AC-TEN-14-03) | Given the panel, when it is read, then it says 'No photo and no face data is shown or kept (FR-012.4).' and shows none. | TC-TEN07-010-E02 (end-to-end), TC-TEN07-010-J02 (unit) | Proposed |
| TEN07-010-AC03 (AC-SEC-TEN-14-08) | Given a detail whose employee ID or reason text holds markup or script, when it is shown in the panel, then it appears as text and does not run. | TC-TEN07-010-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-010-E03 | alternative flow | end-to-end | NOT_FOUND (older than retention or another tenant's id): the panel says the entry is no longer available. |
| TC-TEN07-010-E04 | alternative flow | end-to-end | The call fails: error with Retry. |
| TC-TEN07-010-E05 | alternative flow | end-to-end | HF coverage: all panel fields covered; the line 'Total 186 ms on average.' is wrong for one check and suggested as 'Total 186 ms' (Appendix B point 8, blue); no photo is shown. |
| TC-TEN07-010-E06 | named error | end-to-end | NOT_FOUND: Entry no longer available -> Panel says so |

## US-TEN07-011 - Export CSV button

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-011-AC01 (AC-TEN-14-09) | Given the filters chosen, when the administrator presses Export CSV, then a CSV of the same filtered rows is downloaded and the page says 'CSV exported - The log for the chosen filters is downloaded as CSV (P-D9).' | TC-TEN07-011-E01 (end-to-end), TC-TEN07-011-J01 (unit) | Proposed |
| TEN07-011-AC02 (AC-SEC-TEN-14-11) | Given an export for a very large period, when the server refuses it as too large, then the page asks the administrator to narrow the period or filters and downloads nothing. | TC-TEN07-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-011-E02 | alternative flow | end-to-end | EXPORT_TOO_LARGE: message to narrow the filters; nothing downloaded. |
| TC-TEN07-011-E03 | alternative flow | end-to-end | FORBIDDEN or UNAUTHORIZED: refusal text or sign-in. |
| TC-TEN07-011-E04 | alternative flow | end-to-end | HF coverage: Export CSV button and toast covered here. |
| TC-TEN07-011-E05 | named error | end-to-end | EXPORT_TOO_LARGE: Too large -> Message to narrow the filters |

## US-TEN07-012 - Retention note

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-012-AC01 (AC-TEN-14-11) | Given the cloud-hosted service, when the page is shown, then the foot says 'Cloud-hosted logs are kept for 3 months.' | TC-TEN07-012-E01 (end-to-end), TC-TEN07-012-J01 (unit) | Proposed |
| TEN07-012-AC02 (AC-TEN-14-13) | Given an on-premise delivery, when the note is shown, then it says 'On-premise delivery keeps the same 3 months until ABC says otherwise (T-D4).' and shows the configured period when ABC has changed it. | TC-TEN07-012-E02 (end-to-end), TC-TEN07-012-J02 (unit) | Proposed |
| TEN07-012-AC03 (AC-TEN-14-14) | Given an employee whose face data was deleted, when the note is read, then it says 'After an employee's face data is deleted, earlier records stay for this period and show the employee ID only (T-D6).' | TC-TEN07-012-E03 (end-to-end), TC-TEN07-012-J03 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-012-E04 | alternative flow | end-to-end | `meta` missing: the page shows the 3-month text of the HF page. |
| TC-TEN07-012-E05 | alternative flow | end-to-end | HF coverage: the retention note covered here. |

## US-TEN07-013 - Viewer: read, filter and export; nothing to change

Type FE | workflow W10 | screens TEN-14 Audit Log Viewer (WF-14), HF-TEN-14-audit-log-viewer.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-013-AC01 (AC-TEN-14-15) | Given a Viewer, when they open the page, then they can read, filter and export, 'Read only - You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).' is shown, and nothing on the page changes data. | TC-TEN07-013-E01 (end-to-end), TC-TEN07-013-J01 (unit) | Proposed |
| TEN07-013-AC02 (AC-TEN-14-04) | Given the page, when the administrator looks for a control to edit or delete an entry, then none exists. | TC-TEN07-013-E02 (end-to-end), TC-TEN07-013-J02 (unit) | Proposed |
| TEN07-013-AC03 (AC-SEC-TEN-14-02) | Given a Viewer, when a write or delete on the log is sent anyway, then the page shows the server's refusal and nothing changes; reading and exporting still work. | TC-TEN07-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-013-E03 | alternative flow | end-to-end | The server refuses a change attempt: the page shows the refusal. |
| TC-TEN07-013-E04 | alternative flow | end-to-end | HF coverage: the banner covered here. |
| TC-TEN07-013-E05 | named error | end-to-end | FORBIDDEN: A change attempt -> Refusal text, nothing changes |

## US-TEN07-014 - From a check to the log to both read routes

Type INT | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-014-AC01 (AC-TEN-14-01) | Given a check is made through the recognition API, when the administrator opens the Audit Log Viewer, then the check is one row with the facts of the check. | TC-TEN07-014-E01 (end-to-end), TC-TEN07-014-P01 (API) | Proposed |
| TEN07-014-AC02 (AC-TEN-14-06) | Given a tenant's checks, when the log is read through the console and through `GET /v1/telemetry/logs`, then both return the same rows and only that tenant's. | TC-TEN07-014-E02 (end-to-end), TC-TEN07-014-P02 (API) | Proposed |
| TEN07-014-AC03 (AC-TEN-14-14) | Given an employee is deleted (EPIC-API-07), when earlier rows are read, then they remain, hold the employee ID only and no face data. | TC-TEN07-014-E03 (end-to-end), TC-TEN07-014-P03 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-014-P04 | alternative flow | API | The pipeline writes no row: the test fails and the pipeline owner (EPIC-API-02) is the first to look. |
| TC-TEN07-014-P05 | alternative flow | API | The two routes differ: the owner of the route is a defect until proven otherwise. |

### Journey W10 added by S22 (TC-TEN07-014-E04)

Case TC-TEN07-014-E04 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey W10 - Review logs and usage.** Trigger: An employee disputes a refusal, or a month-end review. Precondition: Checks have been made. Outcome: The administrator knows the outcome, the reason and the usage.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Filters checks by employee, gate and time (person acts) | Audit Log Viewer | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Reads the outcome and the reason code (person acts) | Audit Log Viewer | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Checks usage against the monthly allowance (person acts) | Tenant Usage | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Compares accuracy and speed with the targets (person acts) | Accuracy and Speed Dashboard | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 5 | Tenant Admin | Dispute settled; usage known (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The period is older than the retention period - the entry is no longer available (3 months in cloud-hosted).

Check in the other module after the last step (dependency rows): reads T1; reads T2.

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-06, DS-07 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-TEN07-015 - Security test pack for the audit log

Type INT | workflow W10 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN07-015-AC01 (AC-SEC-TEN-14-01) | Given a signed-in user of tenant A, when they change a check identifier, filter value or tenant identifier in a request to the log or detail call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded. | TC-TEN07-015-S01 (security) | Proposed |
| TEN07-015-AC02 (AC-SEC-TEN-14-03) | Given a Platform Super Admin or Platform Support user, when they call the tenant log, then the server refuses it until a decision gives them a right (Appendix B). | TC-TEN07-015-S02 (security) | Proposed |
| TEN07-015-AC03 (AC-SEC-TEN-14-07) | Given hostile strings (quote, comment, statement separator) in the Employee ID or Reason code filter, when they are sent, then they are treated as plain text and return no extra rows. | TC-TEN07-015-S03 (security) | Proposed |
| TEN07-015-AC04 (AC-SEC-TEN-14-14) | Given an existing entry, when anyone tries to change or remove it through the application, then the attempt is refused and any change made behind the application is detected; only the retention job removes entries. | TC-TEN07-015-S04 (security) | Proposed |
| TEN07-015-AC05 (AC-SEC-TEN-14-17) | Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; no new library is added for the table or the export. | TC-TEN07-015-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN07-015-P01 | alternative flow | API | A cross-tenant row is returned: release blocked. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN07-015-S06 | A07: N/A |  | `@owasp A07   (N/A)` |
| TC-TEN07-015-S07 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN07-01 GET /admin/v1/logs; C-TEN07-02 GET /admin/v1/logs/{check_id}; C-TEN07-03 GET /admin/v1/logs?format=csv; C-TEN07-04 GET /v1/telemetry/logs

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN07-015-S08 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN07-015-S09 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN07-015-S10 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN07-015-S11 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-TEN07-015-S12 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN07-015-S13 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN07-015-S14 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Tenant comes from the session, every query filtered by tenant; foreign check or tenant id gives nothing | AC-SEC-TEN-14-01 | TC-TEN07-002-S01, TC-TEN07-003-S01, TC-TEN07-015-S01 | `@owasp A01 AC-SEC-TEN-14-01  (Tenant comes from the session, every query filtere)` |
| A01 | Detail by id: unknown and foreign ids give the same NOT_FOUND | AC-SEC-TEN-14-01 | TC-TEN07-002-S01, TC-TEN07-003-S01, TC-TEN07-015-S01 | `@owasp A01 AC-SEC-TEN-14-01  (Detail by id: unknown and foreign ids give the sam)` |
| A01 | Viewer may read and export; no write route exists; any write is refused | AC-SEC-TEN-14-02 | TC-TEN07-002-S02, TC-TEN07-013-S01 | `@owasp A01 AC-SEC-TEN-14-02  (Viewer may read and export; no write route exists;)` |
| A01 | Platform Super Admin and Support are refused on the tenant log | AC-SEC-TEN-14-03 | TC-TEN07-002-S03, TC-TEN07-015-S02 | `@owasp A01 AC-SEC-TEN-14-03  (Platform Super Admin and Support are refused on th)` |
| A01 | Key-based route: missing, wrong, revoked or device-scope key refused; tenant is the key's tenant | AC-SEC-TEN-14-04 | TC-TEN07-005-S01 | `@owasp A01 AC-SEC-TEN-14-04  (Key-based route: missing, wrong, revoked or device)` |
| A01 | Nothing older than the retention period is returned, even on a direct call | AC-SEC-TEN-14-05 | TC-TEN07-002-S04 | `@owasp A01 AC-SEC-TEN-14-05  (Nothing older than the retention period is returne)` |
| A02 | No photo, template, password, key secret or token in a row, reply, detail or export; key shows its prefix only | AC-SEC-TEN-14-12 | TC-TEN07-001-S01, TC-TEN07-003-S02, TC-TEN07-004-S05 | `@owasp A02 AC-SEC-TEN-14-12  (No photo, template, password, key secret or token )` |
| A02 | Reply shapes carry only the allowed fields | AC-SEC-TEN-14-12 | TC-TEN07-001-S01, TC-TEN07-003-S02, TC-TEN07-004-S05 | `@owasp A02 AC-SEC-TEN-14-12  (Reply shapes carry only the allowed fields)` |
| A02 | CSV reply tells browsers and proxies not to store it | AC-SEC-TEN-14-13 | TC-TEN07-004-S03 | `@owasp A02 AC-SEC-TEN-14-13  (CSV reply tells browsers and proxies not to store )` |
| A03 | Invalid filter value, unknown filter or sort name, end before start: refused naming the field | AC-SEC-TEN-14-06 | TC-TEN07-002-S05, TC-TEN07-008-S01 | `@owasp A03 AC-SEC-TEN-14-06  (Invalid filter value, unknown filter or sort name,)` |
| A03 | Hostile strings are plain text: parameterised query only | AC-SEC-TEN-14-07 | TC-TEN07-002-S06, TC-TEN07-015-S03 | `@owasp A03 AC-SEC-TEN-14-07  (Hostile strings are plain text: parameterised quer)` |
| A03 | Markup or script in an employee ID or reason text is shown as text (table) | AC-SEC-TEN-14-08 | TC-TEN07-007-S01, TC-TEN07-010-S01 | `@owasp A03 AC-SEC-TEN-14-08  (Markup or script in an employee ID or reason text )` |
| A03 | Same for the detail panel | AC-SEC-TEN-14-08 | TC-TEN07-007-S01, TC-TEN07-010-S01 | `@owasp A03 AC-SEC-TEN-14-08  (Same for the detail panel)` |
| A03 | Cells that start with = + - @ are neutralised in the CSV | AC-SEC-TEN-14-09 | TC-TEN07-004-S01 | `@owasp A03 AC-SEC-TEN-14-09  (Cells that start with = + - @ are neutralised in t)` |
| A04 | Page size above 200 refused; rate per minute limited (429 with the wait time) | AC-SEC-TEN-14-10 | TC-TEN07-002-S07, TC-TEN07-005-S02 | `@owasp A04 AC-SEC-TEN-14-10  (Page size above 200 refused; rate per minute limit)` |
| A04 | Key-based route is rate limited per key | AC-SEC-TEN-14-10 | TC-TEN07-002-S07, TC-TEN07-005-S02 | `@owasp A04 AC-SEC-TEN-14-10  (Key-based route is rate limited per key)` |
| A04 | Export limited by period and rows; very large exports go to the queue port, never run inline | AC-SEC-TEN-14-11 | TC-TEN07-004-S02, TC-TEN07-011-S01 | `@owasp A04 AC-SEC-TEN-14-11  (Export limited by period and rows; very large expo)` |
| A05 | Any failure of the log routes gives the standard failure body: no stack, query or path | AC-SEC-TEN-14-16 | TC-TEN07-002-S08 | `@owasp A05 AC-SEC-TEN-14-16  (Any failure of the log routes gives the standard f)` |
| A06 | Dependency audit stops the build on critical or high findings; no new library | AC-SEC-TEN-14-17 | TC-TEN07-015-S05 | `@owasp A06 AC-SEC-TEN-14-17  (Dependency audit stops the build on critical or hi)` |
| A07 | N/A |  | TC-TEN07-015-S06 | `@owasp A07   (N/A)` |
| A08 | Existing entry cannot be changed or removed through the application; a change behind it is detected | AC-SEC-TEN-14-14 | TC-TEN07-001-S02, TC-TEN07-006-S01, TC-TEN07-015-S04 | `@owasp A08 AC-SEC-TEN-14-14  (Existing entry cannot be changed or removed throug)` |
| A08 | Application role has INSERT and SELECT only; no update or delete method exists | AC-SEC-TEN-14-14 | TC-TEN07-001-S02, TC-TEN07-006-S01, TC-TEN07-015-S04 | `@owasp A08 AC-SEC-TEN-14-14  (Application role has INSERT and SELECT only; no up)` |
| A08 | Only the retention job removes entries | AC-SEC-TEN-14-14 | TC-TEN07-001-S02, TC-TEN07-006-S01, TC-TEN07-015-S04 | `@owasp A08 AC-SEC-TEN-14-14  (Only the retention job removes entries)` |
| A09 | Export and refused requests are audited: who, what, when, result | AC-SEC-TEN-14-15 | TC-TEN07-004-S04 | `@owasp A09 AC-SEC-TEN-14-15  (Export and refused requests are audited: who, what)` |
| A10 | N/A |  | TC-TEN07-015-S07 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| US-TEN07-007 | Check at 05-Dec-2026 09:41:07 (HF-TEN-14-audit-log-viewer.html) | TC-TEN07-007-K01 |

