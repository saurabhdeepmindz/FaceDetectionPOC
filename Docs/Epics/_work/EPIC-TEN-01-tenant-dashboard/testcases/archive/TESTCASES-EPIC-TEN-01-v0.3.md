# Test cases - EPIC-TEN-01 User Stories - EPIC-TEN-01 Tenant dashboard (v0.3)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 18 |
| Acceptance criteria | 66 |
| Criteria with at least one proposed case | 66 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 183 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 11 |
| Functional cases added by S21: error and edge | 70 |
| Functional cases added by S21: contract | 6 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN01-001 - Integrator developer reads the summary figures of the tenant

Type BE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-001-01 (AC-TEN-03-02) | Given checks were made today, when the summary is read (GET /v1/telemetry/summary), then the reply carries the number of checks, matches, spoofs blocked, passers-by (roaming) filtered and the response-time percentiles, and the tile figures equal those values for the same period. | TC-TEN01-001-J01 (unit), TC-TEN01-001-P01 (API) | Proposed |
| AC-US-TEN01-001-02 (AC-SEC-TEN-03-01) | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a summary call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-001-S01 (security) | Proposed |
| AC-US-TEN01-001-03 (AC-SEC-TEN-03-02) | Given a caller with no valid sign-in or an expired one, when they call the summary, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-001-S02 (security) | Proposed |
| AC-US-TEN01-001-04 (AC-SEC-TEN-03-04) | Given a period or gate value that is wrong in type or range, when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-001-S03 (security) | Proposed |
| AC-US-TEN01-001-05 (AC-SEC-TEN-03-06) | Given any dashboard reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-001-S04 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN01-001-V01 | period: today, week or month -> 400 VALIDATION_FAILED naming `period` | Proposed |
| TC-TEN01-001-V02 | gate: a group of the tenant -> 404 NOT_FOUND | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-001-P02 | alternative flow | API | No check in the period: zeros, not an error. |
| TC-TEN01-001-P03 | alternative flow | API | A gate of another tenant: refused as not found. |
| TC-TEN01-001-P04 | alternative flow | API | A key without admin scope: 403. |
| TC-TEN01-001-P05 | alternative flow | API | The key is revoked: 401. |
| TC-TEN01-001-P06 | named error | API | UnauthorizedError: Missing, wrong or expired key -> 401, logged |
| TC-TEN01-001-P07 | named error | API | ForbiddenError: Key scope too small -> 403, audited |
| TC-TEN01-001-C01 | contract | contract | C-TEN01-01: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN01-002 - Integrator developer reads one series for a graph

Type BE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-002-01 (AC-TEN-03-07) | Given FR-024.3 also names checks over time, spoofs stopped by reason, busiest minute (throughput) and server errors, when the series call is made, then each of these metrics is available. | TC-TEN01-002-J01 (unit), TC-TEN01-002-P01 (API) | Proposed |
| AC-US-TEN01-002-02 (AC-SEC-TEN-03-01) | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a series call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-002-S01 (security) | Proposed |
| AC-US-TEN01-002-03 (AC-SEC-TEN-03-02) | Given a caller with no valid sign-in or an expired one, when they call the series, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-002-S02 (security) | Proposed |
| AC-US-TEN01-002-04 (AC-SEC-TEN-03-04) | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list (checks, outcome, reason, latency_avg, latency_p95, step_time, throughput, errors), when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-002-S03 (security) | Proposed |
| AC-US-TEN01-002-05 (AC-SEC-TEN-03-06) | Given any series reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-002-S04 (security) | Proposed |
| AC-US-TEN01-002-06 (AC-SEC-TEN-03-07) | Given repeated series requests beyond the stated rate or a period beyond the stated limit, when they arrive, then they are limited or refused with the standard error and the service stays responsive for other tenants. | TC-TEN01-002-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN01-002-V01 | metric: one of the eight names -> 400 VALIDATION_FAILED naming `metric` | Proposed |
| TC-TEN01-002-V02 | from / to: real dates, not after `to`, not in the future, within the limit -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-TEN01-002-V03 | step: hour or day -> 400 VALIDATION_FAILED naming `step` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-002-P02 | alternative flow | API | A metric that is not on the list: refused. |
| TC-TEN01-002-P03 | alternative flow | API | A range beyond the limit: refused or limited with the standard error. |
| TC-TEN01-002-P04 | alternative flow | API | No data: an empty series, not an error. |
| TC-TEN01-002-P05 | alternative flow | API | Reason codes that are not in the table (new codes are added, none renamed, Annex D.5): shown as they come. |
| TC-TEN01-002-P06 | named error | API | UnauthorizedError: Missing or expired key -> 401, logged |
| TC-TEN01-002-P07 | named error | API | RateLimitedError: Too many requests -> 429 with Retry-After |
| TC-TEN01-002-C01 | contract | contract | C-TEN01-02: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN01-003 - Tenant user: figures of the dashboard tiles for a period and gate

Type BE | workflow W16 | screens TEN-03, TEN-03-nodata, TEN-03-susp

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-003-01 (AC-TEN-03-01) | Given a Tenant Admin or Viewer has signed in, when the console opens, then the figures of the tiles (checks this month, spoof attempts blocked, response time p95 against the 250 ms target and refused (all reasons)) are returned for the signed-in user's tenant. | TC-TEN01-003-J01 (unit), TC-TEN01-003-P01 (API) | Proposed |
| AC-US-TEN01-003-02 (AC-TEN-03-03) | Given the user picks today, this week or this month and one gate, when the choice is applied, then the figures cover only that period and gate; with 'All gates' the figures of all gates of the tenant are added up. | TC-TEN01-003-J02 (unit), TC-TEN01-003-P02 (API) | Proposed |
| AC-US-TEN01-003-03 (AC-TEN-03-04) | Given the user wants a period that is not today, week or month, when they choose a date range, then the figures cover that range. | TC-TEN01-003-J03 (unit), TC-TEN01-003-P03 (API) | Proposed |
| AC-US-TEN01-003-04 (AC-TEN-03-10) | Given the tenant has made no check yet, when the figures are read, then the reply says there is no data, so that the page can show 'No checks yet'. | TC-TEN01-003-J04 (unit), TC-TEN01-003-P04 (API) | Proposed |
| AC-US-TEN01-003-05 (AC-TEN-03-11) | Given the platform administrator has suspended the tenant, when a tenant user reads the dashboard, then the figures can still be read and the reply states that the tenant is suspended; every call that changes data is refused (P-D4). | TC-TEN01-003-J05 (unit), TC-TEN01-003-P05 (API) | Proposed |
| AC-US-TEN01-003-06 (AC-TEN-03-13) | Given a user with the Viewer role, when they read the dashboard, then they get the same figures as a Tenant Admin. | TC-TEN01-003-J06 (unit), TC-TEN01-003-P06 (API) | Proposed |
| AC-US-TEN01-003-07 (AC-TEN-03-14) | Given the dashboard is open, when new checks arrive, then the reply carries the 'data to' time so the page shows how fresh the figures are. | TC-TEN01-003-J07 (unit), TC-TEN01-003-P07 (API) | Proposed |
| AC-US-TEN01-003-08 (AC-SEC-TEN-03-01) | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a summary call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-003-S01 (security) | Proposed |
| AC-US-TEN01-003-09 (AC-SEC-TEN-03-02) | Given a caller with no valid sign-in or an expired one, when they call any dashboard data call, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-003-S02 (security) | Proposed |
| AC-US-TEN01-003-10 (AC-SEC-TEN-03-03) | Given a session idle for more than 15 minutes, when the user acts on the dashboard, then the request is refused; after sign-out the dashboard data calls are refused. | TC-TEN01-003-S03 (security) | Proposed |
| AC-US-TEN01-003-11 (AC-SEC-TEN-03-04) | Given a period or gate value that is wrong in type or range, when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-003-S04 (security) | Proposed |
| AC-US-TEN01-003-12 (AC-SEC-TEN-03-06) | Given any dashboard reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-003-S05 (security) | Proposed |
| AC-US-TEN01-003-13 (AC-SEC-TEN-03-09) | Given a signed-in platform user (Platform Super Admin 10001 or Platform Support 10002), when they call the tenant dashboard data of a tenant through the tenant routes, then the call is refused unless the owner decides otherwise (role rule not stated, Appendix B). | TC-TEN01-003-S06 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN01-003-V01 | from / to: real dates, `from` <= `to`, not in the future, within the limit -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-TEN01-003-V02 | gate: a group of the signed-in tenant -> 404 NOT_FOUND | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-003-P08 | alternative flow | API | No check ever: `has_data` is false and the page shows 'No checks yet'. |
| TC-TEN01-003-P09 | alternative flow | API | No check in the chosen period but some before: zeros, not an error. |
| TC-TEN01-003-P10 | alternative flow | API | Tenant suspended: figures can still be read; every route that changes data is refused (EPIC-PLT-01). |
| TC-TEN01-003-P11 | alternative flow | API | A Viewer reads the same figures as a Tenant Admin. |
| TC-TEN01-003-P12 | alternative flow | API | A platform user calls a tenant's dashboard through the tenant route: refused unless the owner decides otherwise. |
| TC-TEN01-003-P13 | alternative flow | API | The session has been idle for more than 15 minutes, or has ended: 401, no figures. |
| TC-TEN01-003-P14 | alternative flow | API | All gates: the figures of all gates of the tenant are added up. |
| TC-TEN01-003-P15 | named error | API | UnauthorizedError: No valid or an expired session -> 401, logged |
| TC-TEN01-003-P16 | named error | API | ForbiddenError: A platform role on a tenant route -> 403, audited |
| TC-TEN01-003-P17 | named error | API | RateLimitedError: Too many requests -> 429 |
| TC-TEN01-003-C01 | contract | contract | C-TEN01-03: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN01-004 - Tenant user: series of each panel for a period and gate

Type BE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-004-01 (AC-TEN-03-05) | Given checks exist in the period, when the panels are read, then the outcome mix holds the shares verified, spoof blocked, passers-by filtered and no match adding up to 100%, and refusals by reason hold the share per reason code. | TC-TEN01-004-J01 (unit), TC-TEN01-004-P01 (API) | Proposed |
| AC-US-TEN01-004-02 (AC-TEN-03-06) | Given checks exist in the period, when the response-time series is read, then it holds the average and the p95 over time with the 250 ms target value. | TC-TEN01-004-J02 (unit), TC-TEN01-004-P02 (API) | Proposed |
| AC-US-TEN01-004-03 (AC-TEN-03-07) | Given FR-024.3 also names checks over time, spoofs stopped by reason, busiest minute (throughput) and server errors, when the series is read, then each of them is available as a series. | TC-TEN01-004-J03 (unit), TC-TEN01-004-P03 (API) | Proposed |
| AC-US-TEN01-004-04 (AC-SEC-TEN-03-01) | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a series call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-004-S01 (security) | Proposed |
| AC-US-TEN01-004-05 (AC-SEC-TEN-03-02) | Given a caller with no valid sign-in or an expired one, when they call any dashboard data call, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-004-S02 (security) | Proposed |
| AC-US-TEN01-004-06 (AC-SEC-TEN-03-04) | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list (checks, outcome, reason, latency_avg, latency_p95, step_time, throughput, errors), when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-004-S03 (security) | Proposed |
| AC-US-TEN01-004-07 (AC-SEC-TEN-03-06) | Given any dashboard reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-004-S04 (security) | Proposed |
| AC-US-TEN01-004-08 (AC-SEC-TEN-03-07) | Given repeated series requests beyond the stated rate or a period beyond the stated limit, when they arrive, then they are limited or refused with the standard error and the service stays responsive for other tenants. | TC-TEN01-004-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN01-004-V01 | metric: one of the eight names -> 400 VALIDATION_FAILED naming `metric` | Proposed |
| TC-TEN01-004-V02 | step: hour or day -> 400 VALIDATION_FAILED naming `step` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-004-P04 | alternative flow | API | No check in the period: an empty series. |
| TC-TEN01-004-P05 | alternative flow | API | A reason code that is not in the table: returned as it is (Annex D.5). |
| TC-TEN01-004-P06 | alternative flow | API | A metric that is not on the list: refused. |
| TC-TEN01-004-P07 | alternative flow | API | A range beyond the limit, or repeated requests: limited with the standard error. |
| TC-TEN01-004-P08 | named error | API | UnauthorizedError: No valid or an expired session -> 401, logged |
| TC-TEN01-004-P09 | named error | API | RateLimitedError: Too many requests -> 429 |
| TC-TEN01-004-C01 | contract | contract | C-TEN01-04: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN01-005 - Tenant user: the table of a panel as a CSV file

Type BE | workflow W16 | screens TEN-03, TEN-03-table

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-005-01 (AC-TEN-03-09) | Given a panel in table view, when the user chooses Export CSV, then a CSV file of exactly that table is downloaded, with the same rows, period and gate. | TC-TEN01-005-J01 (unit), TC-TEN01-005-P01 (API) | Proposed |
| AC-US-TEN01-005-02 (AC-SEC-TEN-03-01) | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in an export call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-005-S01 (security) | Proposed |
| AC-US-TEN01-005-03 (AC-SEC-TEN-03-04) | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list, when it is sent to the export, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-005-S02 (security) | Proposed |
| AC-US-TEN01-005-04 (AC-SEC-TEN-03-05) | Given a gate name or reason text that contains markup, quotes or a leading = + - @, when it is written to a CSV, then in the CSV it opens as text and not as a formula. | TC-TEN01-005-S03 (security) | Proposed |
| AC-US-TEN01-005-05 (AC-SEC-TEN-03-06) | Given any CSV, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-005-S04 (security) | Proposed |
| AC-US-TEN01-005-06 (AC-SEC-TEN-03-07) | Given repeated export requests beyond the stated rate or a period beyond the stated limit, when they arrive, then they are limited or refused with the standard error and the service stays responsive for other tenants. | TC-TEN01-005-S05 (security) | Proposed |
| AC-US-TEN01-005-07 (AC-SEC-TEN-03-08) | Given a CSV export, when it is made, then an entry with who, what (panel, period, gate) and when is written to the audit log. | TC-TEN01-005-S06 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN01-005-V01 | metric / from / to / gate / step: as C-TEN01-04 -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-TEN01-005-V02 | format: only `csv` -> 400 VALIDATION_FAILED naming `format` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-005-P02 | alternative flow | API | Empty period: a header-only file. |
| TC-TEN01-005-P03 | alternative flow | API | Repeated exports: limited with 429. |
| TC-TEN01-005-P04 | alternative flow | API | A gate name or reason text with markup or a leading = is exported as text. |
| TC-TEN01-005-P05 | alternative flow | API | Tenant suspended: export still works (read only). |
| TC-TEN01-005-P06 | named error | API | RateLimitedError: Too many exports -> 429 with Retry-After |
| TC-TEN01-005-P07 | named error | API | UnauthorizedError: No valid session -> 401, logged |
| TC-TEN01-005-C01 | contract | contract | C-TEN01-05: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN01-006 - Check log is rolled up every minute and feeds the dashboard

Type INT | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-006-01 (AC-TEN-03-14) | Given the dashboard is open, when new checks arrive, then the 'data to' time on the page shows how fresh the figures are and the figures are refreshed at a stated interval (the roll-up job runs every minute). | TC-TEN01-006-E01 (end-to-end), TC-TEN01-006-P01 (API) | Proposed |
| AC-US-TEN01-006-02 (AC-TEN-03-02) | Given checks were made today, when the summary is read, then the figures equal the sum of the checks of the log for the same period, tenant and gate. | TC-TEN01-006-E02 (end-to-end), TC-TEN01-006-P02 (API) | Proposed |
| AC-US-TEN01-006-03 (AC-SEC-TEN-03-06) | Given a roll-up row, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-006-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-006-P03 | alternative flow | API | The job fails part-way: the earlier roll-ups stay and the next run continues from the last good time. |
| TC-TEN01-006-P04 | alternative flow | API | A reason code that is new: it appears in the roll-up without a code change. |
| TC-TEN01-006-P05 | alternative flow | API | Log rows older than 3 months (cloud option) are gone but the roll-ups stay (retention is open, OI-004). |

## US-TEN01-007 - Allowance figure of the month comes from the tenant usage view

Type INT | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-007-01 (AC-TEN-03-12) | Given the allowance meter, when the dashboard loads, then it shows checks so far against the monthly allowance using the usage figure of EPIC-TEN-08 (FR-010.1); the dashboard does not calculate usage itself. | TC-TEN01-007-E01 (end-to-end), TC-TEN01-007-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-007-P02 | alternative flow | API | EPIC-TEN-08 is not yet built: the meter is hidden and the rest of the page works. |
| TC-TEN01-007-P03 | alternative flow | API | The allowance is not set: the meter shows used only. |
| TC-TEN01-007-P04 | alternative flow | API | The call fails: the meter shows the standard message and the page stays usable. |
| TC-TEN01-007-C01 | contract | contract | C-TEN01-06: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN01-008 - Tenant user reads the dashboard tiles and chooses period and gate

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-008-01 (AC-TEN-03-01) | Given a Tenant Admin or Viewer has signed in, when the console opens, then the Tenant Dashboard is the landing page and shows the tiles checks this month, spoof attempts blocked, response time p95 against the 250 ms target and refused (all reasons), for the signed-in user's tenant. | TC-TEN01-008-E01 (end-to-end), TC-TEN01-008-J01 (unit) | Proposed |
| AC-US-TEN01-008-02 (AC-TEN-03-02) | Given checks were made today, when the summary is read, then the tile figures equal the values of the summary for the same period. | TC-TEN01-008-E02 (end-to-end), TC-TEN01-008-J02 (unit) | Proposed |
| AC-US-TEN01-008-03 (AC-TEN-03-03) | Given the user picks today, this week or this month and one gate, when the choice is applied, then every tile and panel shows only that period and gate; with 'All gates' the figures of all gates of the tenant are added up. | TC-TEN01-008-E03 (end-to-end), TC-TEN01-008-J03 (unit) | Proposed |
| AC-US-TEN01-008-04 (AC-TEN-03-04) | Given the user wants a period that is not today, week or month, when they choose a date range, then the dashboard shows that range. | TC-TEN01-008-E04 (end-to-end), TC-TEN01-008-J04 (unit) | Proposed |
| AC-US-TEN01-008-05 (AC-TEN-03-14) | Given the dashboard is open, when new checks arrive, then the 'data to' time on the page shows how fresh the figures are and the figures are refreshed at a stated interval. | TC-TEN01-008-E05 (end-to-end), TC-TEN01-008-J05 (unit) | Proposed |
| AC-US-TEN01-008-06 (AC-SEC-TEN-03-03) | Given a session idle for more than 15 minutes, when the user acts on the dashboard, then the request is refused and the user is taken to sign-in; after sign-out the dashboard data calls are refused. | TC-TEN01-008-S01 (security) | Proposed |
| AC-US-TEN01-008-07 (AC-SEC-TEN-03-05) | Given a gate name that contains markup, quotes or a leading = + - @, when it is shown on the dashboard, then it is shown as plain text. | TC-TEN01-008-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-008-E06 | alternative flow | end-to-end | The call fails: the standard message and no figures. |
| TC-TEN01-008-E07 | alternative flow | end-to-end | The session is idle for more than 15 minutes or has ended: the page goes to sign-in. |
| TC-TEN01-008-E08 | alternative flow | end-to-end | A gate or reason name with markup is shown as text. |
| TC-TEN01-008-E09 | alternative flow | end-to-end | The p95 is above 250 ms: the tile says the target is not met (wording to confirm). |
| TC-TEN01-008-E10 | alternative flow | end-to-end | The target is labelled as a target until ABC's validation run (OI-005). |
| TC-TEN01-008-E11 | named error | end-to-end | 401 UNAUTHORIZED: Session ended or idle -> Go to sign-in |
| TC-TEN01-008-E12 | named error | end-to-end | 400 VALIDATION_FAILED: Wrong period or gate -> Field message |
| TC-TEN01-008-E13 | named error | end-to-end | Any failure: Call fails -> Standard message |

## US-TEN01-009 - Tenant user reads the outcome mix and the refusals by reason

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-009-01 (AC-TEN-03-05) | Given checks exist in the period, when the panels load, then the outcome mix shows the shares verified, spoof blocked, passers-by filtered and no match adding up to 100%, and refusals by reason show the share per reason code. | TC-TEN01-009-E01 (end-to-end), TC-TEN01-009-J01 (unit) | Proposed |
| AC-US-TEN01-009-02 (AC-SEC-TEN-03-05) | Given a reason text that contains markup, quotes or a leading = + - @, when it is shown on the dashboard, then it is shown as plain text. | TC-TEN01-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-009-E02 | alternative flow | end-to-end | No data: the panel shows nothing drawn and the page shows 'No checks yet' (US-TEN01-014). |
| TC-TEN01-009-E03 | alternative flow | end-to-end | A reason code that is not in the table is shown as it comes. |
| TC-TEN01-009-E04 | alternative flow | end-to-end | The call fails: the standard message in the panel. |
| TC-TEN01-009-E05 | named error | end-to-end | Any failure: Call fails -> Standard message in the panel |

## US-TEN01-010 - Tenant user reads the response time over time

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-010-01 (AC-TEN-03-06) | Given checks exist in the period, when the response-time panel loads, then it shows the average and the p95 over time with the 250 ms target line. | TC-TEN01-010-E01 (end-to-end), TC-TEN01-010-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-010-E02 | alternative flow | end-to-end | No data: no chart. |
| TC-TEN01-010-E03 | alternative flow | end-to-end | The call fails: the standard message in the panel. |
| TC-TEN01-010-E04 | alternative flow | end-to-end | The target is shown as a target, not a commitment, until ABC's validation run (OI-005). |

## US-TEN01-011 - Tenant user reads the other panels of the FRD list

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-011-01 (AC-TEN-03-07) | Given FR-024.3 also names checks over time, spoofs stopped by reason, busiest minute (throughput) and server errors, when the dashboard is reviewed, then each is shown as a panel with a graph and a table view. | TC-TEN01-011-E01 (end-to-end), TC-TEN01-011-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-011-E02 | alternative flow | end-to-end | The panels are not drawn on the high-fidelity page: they are reviewed and drawn before build, or moved to EPIC-TEN-10 (Appendix B-02). |
| TC-TEN01-011-E03 | alternative flow | end-to-end | No data: no chart. |

## US-TEN01-012 - Tenant user switches a panel between graph and table

Type FE | workflow W16 | screens TEN-03, TEN-03-table

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-012-01 (AC-TEN-03-08) | Given any panel, when the user switches from Graph to Table, then the same numbers are listed as a table with the same period and gate, and switching back shows the graph again. | TC-TEN01-012-E01 (end-to-end), TC-TEN01-012-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-012-E02 | alternative flow | end-to-end | The panel has no data: the table is empty with the same message as the graph. |

## US-TEN01-013 - Tenant user exports a panel as a CSV file

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-013-01 (AC-TEN-03-09) | Given a panel in table view, when the user chooses Export CSV, then a CSV file of exactly that table is downloaded, with the same rows, period and gate. | TC-TEN01-013-E01 (end-to-end), TC-TEN01-013-J01 (unit) | Proposed |
| AC-US-TEN01-013-02 (AC-SEC-TEN-03-07) | Given repeated export requests beyond the stated rate or a period beyond the stated limit, when the server limits them, then the page shows the standard error and the user can try again later. | TC-TEN01-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-013-E02 | alternative flow | end-to-end | Too many exports: the message shows the retry time. |
| TC-TEN01-013-E03 | alternative flow | end-to-end | A Viewer exports: allowed (T-D9). |
| TC-TEN01-013-E04 | alternative flow | end-to-end | A suspended tenant exports: allowed (read only). |
| TC-TEN01-013-E05 | named error | end-to-end | 429 RATE_LIMITED: Too many exports -> Try again later message |
| TC-TEN01-013-E06 | named error | end-to-end | 401 UNAUTHORIZED: Session ended -> Go to sign-in |

## US-TEN01-014 - Tenant user sees 'No checks yet' with a link to API Keys

Type FE | workflow W16 | screens TEN-03, TEN-03-nodata

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-014-01 (AC-TEN-03-10) | Given the tenant has made no check yet, when the dashboard opens, then it shows 'No checks yet' with a button to API Keys instead of empty graphs. | TC-TEN01-014-E01 (end-to-end), TC-TEN01-014-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-014-E02 | alternative flow | end-to-end | A Viewer sees the message; whether the button is shown to a Viewer follows the API Keys page rule (EPIC-TEN-05). |
| TC-TEN01-014-E03 | alternative flow | end-to-end | The call fails: the standard message instead. |

## US-TEN01-015 - Tenant user sees the 'tenant is suspended' banner

Type FE | workflow W16 | screens TEN-03, TEN-03-susp

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-015-01 (AC-TEN-03-11) | Given the platform administrator has suspended the tenant, when a tenant user opens the dashboard, then a banner says the tenant is suspended, all figures can still be read and exported, and no control that changes data is offered (P-D4). | TC-TEN01-015-E01 (end-to-end), TC-TEN01-015-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-015-E02 | alternative flow | end-to-end | The tenant is reactivated: the banner goes at the next load. |

## US-TEN01-016 - Tenant user reads the allowance meter

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-016-01 (AC-TEN-03-12) | Given the allowance meter, when the dashboard loads, then it shows checks so far against the monthly allowance using the usage figure of EPIC-TEN-08 (FR-010.1); the dashboard does not calculate usage itself. | TC-TEN01-016-E01 (end-to-end), TC-TEN01-016-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-016-E02 | alternative flow | end-to-end | The usage call is not available: the meter is hidden and the rest of the page works. |
| TC-TEN01-016-E03 | alternative flow | end-to-end | The allowance is not set: used only. |

## US-TEN01-017 - Tenant Viewer reads the dashboard but cannot change anything

Type FE | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-017-01 (AC-TEN-03-13) | Given a user with the Viewer role, when they open the dashboard, then they see the same figures as a Tenant Admin, may switch Graph/Table and export CSV, and see the note that they cannot change anything (T-D9). | TC-TEN01-017-E01 (end-to-end), TC-TEN01-017-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-017-E02 | alternative flow | end-to-end | A direct call that changes data is refused by the server (EPIC-TEN-09 and the other tenant epics). |

## US-TEN01-018 - Test pack: dashboard calls refuse other tenants, ended sessions and platform roles

Type INT | workflow W16 | screens TEN-03

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-TEN01-018-01 (AC-SEC-TEN-03-01) | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a summary, series or export call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-018-S01 (security) | Proposed |
| AC-US-TEN01-018-02 (AC-SEC-TEN-03-02) | Given a caller with no valid sign-in or an expired one, when they call any dashboard data or export call, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-018-S02 (security) | Proposed |
| AC-US-TEN01-018-03 (AC-SEC-TEN-03-03) | Given a session idle for more than 15 minutes, when the user acts on the dashboard, then the request is refused and the user is taken to sign-in; after sign-out the dashboard data calls are refused. | TC-TEN01-018-S03 (security) | Proposed |
| AC-US-TEN01-018-04 (AC-SEC-TEN-03-04) | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list, when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-018-S04 (security) | Proposed |
| AC-US-TEN01-018-05 (AC-SEC-TEN-03-09) | Given a signed-in platform user (Platform Super Admin 10001 or Platform Support 10002), when they call the tenant dashboard data of a tenant through the tenant routes, then the call is refused unless the owner decides otherwise. | TC-TEN01-018-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN01-018-P01 | alternative flow | API | The audit log is down: the export is refused. |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

