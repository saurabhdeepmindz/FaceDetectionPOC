# Test cases - EPIC-API-06 EPIC-API-06 Operations and reports - user stories (v0.3)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 11 |
| Acceptance criteria | 41 |
| Criteria with at least one proposed case | 41 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 104 |
| of which not tied to one criterion | 20 |
| of which proposed validation cases | 2 |
| Functional cases added by S21: error and edge | 21 |
| Functional cases added by S21: contract | 0 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API06-001 - Liveness route

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-001-01 (AC-API-06-01) | Given the service process is running, when `GET /health/live` is called, then it answers 200 with a status; it does not test the database or other dependencies. | TC-API06-001-J01 (unit), TC-API06-001-P01 (API) | Proposed |
| SC-API06-001-02 (AC-SEC-API-06-01) | Given a caller with no key or session, when it calls `/health/live` or `/health/ready`, then the call is answered (these are on the written public list) and the body holds only a status: no version, host name, dependency address or error text. | TC-API06-001-S01 (security) | Proposed |
| SC-API06-001-03 (AC-SEC-API-06-05) | Given the production configuration, when the routes are listed, then no debug endpoint or default credential exists, and the health and metrics routes answer only on their paths. | TC-API06-001-S02 (security) | Proposed |
| SC-API06-001-04 (AC-SEC-API-06-06) | Given many calls to the public health routes from one source, when the limit is passed, then they are limited with 429 so the routes cannot be used to overload the service. | TC-API06-001-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-001-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-001-P02 | alternative flow | API | Many calls from one source: limited with 429 (suggested). |

## US-API06-002 - Readiness route that fails closed

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-002-01 (AC-API-06-02) | Given the models are loaded and the database can be reached, when `GET /health/ready` is called, then it answers 200 with a status. | TC-API06-002-J01 (unit), TC-API06-002-P01 (API) | Proposed |
| SC-API06-002-02 (AC-API-06-03) | Given the models are not yet loaded (start-up warm-up) or the database cannot be reached, when `GET /health/ready` is called, then it answers 503 with a status and no internal detail, so a load balancer holds back traffic (HLD 15.2 risk 5). | TC-API06-002-J02 (unit), TC-API06-002-P02 (API) | Proposed |
| SC-API06-002-03 (AC-SEC-API-06-07) | Given a failure inside the readiness check, when it is called, then it answers not ready (503), never ready by default. | TC-API06-002-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-002-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-002-P03 | alternative flow | API | Warm-up on a new instance: not ready until the models are loaded. |
| TC-API06-002-P04 | alternative flow | API | Redis down: reported as detail on the internal route only; ready stays on the database and models (Appendix B 6). |
| TC-API06-002-P05 | alternative flow | API | A failure inside the check itself: not ready. |

## US-API06-003 - Metrics route in Prometheus format

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-003-01 (AC-API-06-04) | Given the service has served checks, when `GET /metrics` is called by the monitoring tool, then it returns the metrics in Prometheus text format, including request counts, errors, spoof counters and latency histograms (HLD 15 observability). | TC-API06-003-J01 (unit), TC-API06-003-P01 (API) | Proposed |
| SC-API06-003-02 (AC-API-06-09) | Given a check has completed, when `/metrics` is read, then each stage time is recorded in a histogram, labelled by stage and without tenant secrets or personal data. | TC-API06-003-J02 (unit), TC-API06-003-P02 (API) | Proposed |
| SC-API06-003-03 (AC-SEC-API-06-02) | Given a caller from the public internet, when it calls `/metrics`, then the call is refused unless it comes from the monitoring network or carries a monitoring credential. | TC-API06-003-S01 (security) | Proposed |
| SC-API06-003-04 (AC-SEC-API-06-04) | Given the metrics, headers and logs of any call, when they are scanned, then no image, template, key, token, employee name or employee id appears as a value or label. | TC-API06-003-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-003-C03 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-003-P03 | alternative flow | API | A caller from the public internet without a credential: refused (suggested). |

## US-API06-004 - Request id and process time on every reply

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-004-01 (AC-API-06-05) | Given any call, accepted or refused (including 401, 413 and 429), when the reply headers are read, then `X-Request-Id` and `X-Process-Time-Ms` are present. | TC-API06-004-J01 (unit), TC-API06-004-P01 (API) | Proposed |
| SC-API06-004-02 (AC-API-06-06) | Given a call that sends its own valid `X-Request-Id`, when the reply is read, then the same id is returned in the header and in `request_id` of the body; without one, a new id is generated. | TC-API06-004-J02 (unit), TC-API06-004-P02 (API) | Proposed |
| SC-API06-004-03 (AC-API-06-07) | Given a request id quoted by ABC for a slow check, when the vendor support team searches the logs, then the log rows of that exact request are found by the id (FR-025 layman example). | TC-API06-004-J03 (unit), TC-API06-004-P03 (API) | Proposed |
| SC-API06-004-04 (AC-SEC-API-06-03) | Given a caller-supplied `X-Request-Id` with line breaks, over the length limit or unsafe characters, when the call is made, then it is replaced by a generated id; no extra header or log line appears. | TC-API06-004-S01 (security) | Proposed |
| SC-API06-004-05 (AC-SEC-API-06-04) | Given the metrics, headers and logs of any call, when they are scanned, then no image, template, key, token, employee name or employee id appears as a value or label. | TC-API06-004-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-004-C04 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-004-P04 | alternative flow | API | Id with line breaks, over the length limit or unsafe characters: replaced by a generated one; no extra header or log line appears. |
| TC-API06-004-P05 | alternative flow | API | Error replies (401, 413, 429, 503) still carry both headers. |

## US-API06-005 - Stage timings in each recognition reply

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-005-01 (AC-API-06-08) | Given a verify or identify reply, when it is read, then it carries the time of each stage of the check (stage names fixed in the OpenAPI file) and the total. | TC-API06-005-J01 (unit), TC-API06-005-P01 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-005-C05 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-005-P02 | alternative flow | API | A refused check: the stages that ran are timed; the others are absent. |

## US-API06-006 - Request a report

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-006-01 (AC-API-06-10) | Given a Tenant Admin (20001), when it requests a report of checks, refusals by reason or usage for a period (`POST /admin/v1/reports`), then a job is accepted and an id is returned; `GET /admin/v1/reports/{id}` shows its progress. | TC-API06-006-J01 (unit), TC-API06-006-P01 (API) | Proposed |
| SC-API06-006-02 (AC-API-06-13) | Given a report period older than the log retention (3 months in the cloud option), when the report is requested, then the report covers only the data still held and says so. | TC-API06-006-J02 (unit), TC-API06-006-P02 (API) | Proposed |
| SC-API06-006-03 (AC-SEC-API-06-08) | Given a device-scope key, a Platform user or any caller that is not a Tenant Admin, when it calls a report route, then 403 `FORBIDDEN` and a security-log entry; the routes follow the HLD role table (reports belong to the Tenant Admin). | TC-API06-006-S01 (security) | Proposed |
| SC-API06-006-04 (AC-SEC-API-06-09) | Given a Viewer (20002) of the tenant, when it requests or downloads a report directly on the API, then it is refused, whatever the console shows (the Viewer rule is not stated, Appendix B 10). | TC-API06-006-S02 (security) | Proposed |
| SC-API06-006-05 (AC-SEC-API-06-11) | Given a report type, period, format or sort name that is not on the list, or hostile strings in a field, when the report is requested, then 400 with the standard error naming the field; no job is created. | TC-API06-006-S03 (security) | Proposed |
| SC-API06-006-06 (AC-SEC-API-06-13) | Given the same report request sent twice (double click or retry with the same `Idempotency-Key`), when the second request arrives, then no second job is created; the first job id is returned. | TC-API06-006-S04 (security) | Proposed |
| SC-API06-006-07 (AC-SEC-API-06-18) | Given a report request, download, schedule change or failure, when the audit log is read, then an entry shows who, what, when and result, with no report content. | TC-API06-006-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-006-C06 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API06-006-V01 | type: one of the listed types -> 400 naming the field | Proposed |
| TC-API06-006-V02 | from, to: valid UTC days, to not before from, within the maximum period -> 400 naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-006-P03 | alternative flow | API | Device key, Platform user or other role: 403 and a security-log entry; a Viewer is refused Suggested: (rule open, Appendix B 10). |
| TC-API06-006-P04 | alternative flow | API | Hostile or unlisted type, period, format or filter: 400 naming the field; no job. |
| TC-API06-006-P05 | alternative flow | API | Same request twice (double click or retry with the same `Idempotency-Key`): the first job id is returned. |
| TC-API06-006-P06 | alternative flow | API | Period older than the log retention (3 months, cloud): the report covers only data still held and says so. |
| TC-API06-006-P07 | alternative flow | API | Session ended: 401, no job. |

## US-API06-007 - Report job, status and failure

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-007-01 (AC-API-06-12) | Given a report job that fails, when the job ends, then it is retried twice and then the requester is told the report failed, with no internal detail (HLD J5). | TC-API06-007-J01 (unit), TC-API06-007-P01 (API) | Proposed |
| SC-API06-007-02 (AC-SEC-API-06-10) | Given a report id that belongs to another tenant, when its status or download is requested, then `NOT_FOUND`; nothing of the other tenant is shown. | TC-API06-007-S01 (security) | Proposed |
| SC-API06-007-03 (AC-SEC-API-06-15) | Given a report job message in the queue, when the worker reads it, then it is plain data with a schema and carries no code or object type. | TC-API06-007-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-007-C07 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-007-P02 | alternative flow | API | Status asked for another tenant's report: `NOT_FOUND`. |
| TC-API06-007-P03 | alternative flow | API | Queue message that is not plain data: refused. |

## US-API06-008 - Download a report file safely

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-008-01 (AC-API-06-11) | Given a finished report job, when the Tenant Admin calls `GET /admin/v1/reports/{id}/download`, then the file is downloaded (CSV; PDF only if confirmed, Appendix B 3) and holds only that tenant's rows for the period, with no image or template. | TC-API06-008-J01 (unit), TC-API06-008-P01 (API) | Proposed |
| SC-API06-008-02 (AC-API-06-14) | Given a finished report, when 30 days have passed, then the file is removed from storage and the download is refused as not found (HLD 19.4). | TC-API06-008-J02 (unit), TC-API06-008-P02 (API) | Proposed |
| SC-API06-008-03 (AC-SEC-API-06-12) | Given a report cell that starts with `=`, `+`, `-` or `@`, when the CSV file is opened in a spreadsheet, then the cell is written as plain text and no formula runs. | TC-API06-008-S01 (security) | Proposed |
| SC-API06-008-04 (AC-SEC-API-06-14) | Given a report download link, when it is used after it has expired, or by another tenant, then it is refused; the response is marked not to be stored by browsers or proxies; the file lies in the tenant's own export folder. | TC-API06-008-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-008-C08 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-008-P03 | alternative flow | API | Link used after it expired or by another tenant: refused. |
| TC-API06-008-P04 | alternative flow | API | A cell starting with `=`, `+`, `-` or `@`: written as plain text. |

## US-API06-009 - Schedule a report for named users

Type BE | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-009-01 (AC-API-06-15) | Given a Tenant Admin who sets a schedule for a report and names users of the tenant, when the time arrives, then the named users receive the report (a link, Appendix B 4); a change or removal of the schedule stops further sends. | TC-API06-009-J01 (unit), TC-API06-009-P01 (API) | Proposed |
| SC-API06-009-02 (AC-SEC-API-06-16) | Given a schedule that names an address outside the tenant's users, when it is saved, then it is refused; only named users of the same tenant may receive a report, and the e-mail carries a link, not the file. | TC-API06-009-S01 (security) | Proposed |
| SC-API06-009-03 (AC-SEC-API-06-17) | Given the e-mail service is slow or down, when a scheduled report is sent, then the call times out, is retried with growing wait, the failure is recorded and no internal detail is returned. | TC-API06-009-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-009-C09 | contract | Proposed |
| TC-API06-009-C10 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-009-P02 | alternative flow | API | A recipient outside the tenant's users: refused. |
| TC-API06-009-P03 | alternative flow | API | E-mail service slow or down: timeout, retry with growing wait, failure recorded, no internal detail returned. |

## US-API06-010 - Monitoring hook-up: load balancer and metrics scraper

Type INT | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-010-01 (AC-API-06-03) | Given the models are not yet loaded (start-up warm-up) or the database cannot be reached, when `GET /health/ready` is called, then it answers 503 with a status and no internal detail, so a load balancer holds back traffic (HLD 15.2 risk 5). | TC-API06-010-E01 (end-to-end), TC-API06-010-P01 (API) | Proposed |
| SC-API06-010-02 (AC-API-06-04) | Given the service has served checks, when `GET /metrics` is called by the monitoring tool, then it returns the metrics in Prometheus text format, including request counts, errors, spoof counters and latency histograms (HLD 15 observability). | TC-API06-010-E02 (end-to-end), TC-API06-010-P02 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-010-C01 | contract | Proposed |
| TC-API06-010-C02 | contract | Proposed |
| TC-API06-010-C03 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-010-P03 | alternative flow | API | Thresholds and alert owner are not stated: they are Requires Customer Input (epic NFR table). |

## US-API06-011 - Operations and reports test pack

Type INT | workflow none (no workflow is drawn for FR-025 or FR-026; Appendix B 14) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API06-011-01 (AC-API-06-05) | Given any call, accepted or refused (including 401, 413 and 429), when the reply headers are read, then `X-Request-Id` and `X-Process-Time-Ms` are present. | TC-API06-011-E01 (end-to-end), TC-API06-011-P01 (API) | Proposed |
| SC-API06-011-02 (AC-API-06-06) | Given a call that sends its own valid `X-Request-Id`, when the reply is read, then the same id is returned in the header and in `request_id` of the body; without one, a new id is generated. | TC-API06-011-E02 (end-to-end), TC-API06-011-P02 (API) | Proposed |
| SC-API06-011-03 (AC-API-06-09) | Given a check has completed, when `/metrics` is read, then each stage time is recorded in a histogram, labelled by stage and without tenant secrets or personal data. | TC-API06-011-E03 (end-to-end), TC-API06-011-P03 (API) | Proposed |
| SC-API06-011-04 (AC-SEC-API-06-04) | Given the metrics, headers and logs of any call, when they are scanned, then no image, template, key, token, employee name or employee id appears as a value or label. | TC-API06-011-S01 (security) | Proposed |
| SC-API06-011-05 (AC-SEC-API-06-10) | Given a report id that belongs to another tenant, when its status or download is requested, then `NOT_FOUND`; nothing of the other tenant is shown. | TC-API06-011-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API06-011-C04 | contract | Proposed |
| TC-API06-011-C05 | contract | Proposed |
| TC-API06-011-C06 | contract | Proposed |
| TC-API06-011-C07 | contract | Proposed |
| TC-API06-011-C08 | contract | Proposed |
| TC-API06-011-C09 | contract | Proposed |
| TC-API06-011-C10 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API06-011-P04 | alternative flow | API | Reports tests are skipped while the phase of reports is undecided (Appendix B 1). |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

