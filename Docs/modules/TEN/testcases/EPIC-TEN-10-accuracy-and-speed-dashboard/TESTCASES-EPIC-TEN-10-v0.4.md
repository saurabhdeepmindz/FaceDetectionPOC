# Test cases - EPIC-TEN-10 EPIC-TEN-10 Accuracy and speed dashboard - User stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 86 |
| Criteria with at least one proposed case | 86 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 233 |
| of which not tied to one criterion | 18 |
| of which proposed validation cases | 12 |
| Functional cases added by S21: error and edge | 66 |
| Functional cases added by S21: contract | 0 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 2, abuse 7, sweep 0, status matrix 0 | 9 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN10-001 - Parameter table with the status set on the server

Type BE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-001.1 (AC-TEN-17-02) | Given live gate traffic, when the dashboard computes figures, then FAR, FRR, APCER and BPCER are never worked out from that traffic; they are read only from the latest evaluation run. | TC-TEN10-001-J01 (unit), TC-TEN10-001-P01 (API) | Proposed |
| TEN10-001.2 (AC-TEN-17-03) | Given a run, when the parameter table is returned, then each of FAR, FRR, APCER, BPCER, response time, p95, throughput and server errors carries its value, its target and a status of Met, Close to the limit or Not met. | TC-TEN10-001-J02 (unit), TC-TEN10-001-P02 (API) | Proposed |
| TEN10-001.3 (AC-TEN-17-04) | Given a value and a target, when the status is set, then it is Met when the value is inside the target, Close to the limit when it uses 80 percent or more of the allowed value, and Not met otherwise; the server sets it (clock-free pure function, tested on the edges). | TC-TEN10-001-J03 (unit), TC-TEN10-001-P03 (API) | Proposed |
| TEN10-001.4 (AC-TEN-17-05) | Given the table, when it is read, then every measure is named as FAR, FRR, APCER, BPCER, latency (response time in ms), p95 and throughput, with the target and how it is measured as in the FR-043 table. | TC-TEN10-001-J04 (unit), TC-TEN10-001-P04 (API) | Proposed |
| TEN10-001.5 (AC-TEN-17-06) | Given a run on ABC's pictures, when the recognition figures are returned, then FAR is compared with the target below 0.01 percent and FRR with the target below 1.5 percent, both at the chosen match threshold, and the status follows the rule. | TC-TEN10-001-J05 (unit), TC-TEN10-001-P05 (API) | Proposed |
| TEN10-001.6 (AC-TEN-17-07) | Given a run that includes spoof attempts, when the spoof-check figures are returned, then APCER on the burst check is compared with the target below 2 to 5 percent and BPCER with the target below 2 percent. | TC-TEN10-001-J06 (unit), TC-TEN10-001-P06 (API) | Proposed |
| TEN10-001.7 (AC-TEN-17-11) | Given the targets have not been validated on ABC's pictures, when they are returned, then they are marked as targets, not as commitments; a run on ABC's pictures is the only thing that gives a status to the four accuracy parameters. | TC-TEN10-001-J07 (unit), TC-TEN10-001-P07 (API) | Proposed |
| TEN10-001.8 (AC-SEC-TEN-17-01) | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the parameters call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-001-S01 (security) | Proposed |
| TEN10-001.9 (AC-SEC-TEN-17-04) | Given a Platform Super Admin or Platform Support user, when they call the parameters call through the tenant routes, then the server refuses them until a decision gives them a right. | TC-TEN10-001-S02 (security) | Proposed |
| TEN10-001.10 (AC-SEC-TEN-17-05) | Given a request to the parameters call, when the status of a parameter is returned, then it is the status computed by the server from the stored value and target; no request value can change a status or a target, and no status is returned for an accuracy parameter without a stored run. | TC-TEN10-001-S03 (security) | Proposed |
| TEN10-001.11 (AC-SEC-TEN-17-06) | Given a period with start after end or beyond the data kept, a gate that is not the tenant's, or a format other than JSON or CSV, when it is sent to the parameters call, then the server refuses it with the standard error naming the field. | TC-TEN10-001-S04 (security) | Proposed |
| TEN10-001.12 (AC-SEC-TEN-17-07) | Given hostile strings in the period or gate parameters of the parameters call, when they are sent, then they are plain text and no query is altered. | TC-TEN10-001-S05 (security) | Proposed |
| TEN10-001.13 (AC-SEC-TEN-17-15) | Given any failure of the parameters call, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-001-S06 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-001-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN10-001-V01 | period: Real dates, start not after end, within the data kept -> INVALID_REQUEST naming the field | Proposed |
| TC-TEN10-001-V02 | gate: A gate of the tenant -> INVALID_REQUEST or NOT_FOUND | Proposed |
| TC-TEN10-001-V03 | format: json or csv -> INVALID_REQUEST naming `format` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-001-P08 | alternative flow | API | No run stored: the four accuracy parameters have no value and no status; the live parameters are still returned. |
| TC-TEN10-001-P09 | alternative flow | API | A value without data yet (throughput before a busy minute, errors before a load test): value none, status not available. |
| TC-TEN10-001-P10 | alternative flow | API | A value exactly on a target or on 80 percent of it: the rule decides (Met inside the target; Close to the limit at 80 percent or more). |
| TC-TEN10-001-P11 | alternative flow | API | Two-sided target: lower end Met, upper end the limit. |
| TC-TEN10-001-P12 | alternative flow | API | Gate of another tenant: NOT_FOUND, recorded. |
| TC-TEN10-001-P13 | alternative flow | API | Session ended: UNAUTHORIZED. |
| TC-TEN10-001-P14 | named error | API | UNAUTHORIZED: No session -> 401 |
| TC-TEN10-001-P15 | named error | API | FORBIDDEN: Platform user -> 403, recorded |
| TC-TEN10-001-P16 | named error | API | NOT_FOUND: Gate or run of another tenant -> 404, recorded |
| TC-TEN10-001-P17 | named error | API | INVALID_REQUEST: Parameter rule broken -> 400 naming the field |

## US-TEN10-002 - Live speed figures: response time, p95, throughput, server errors and time per step

Type BE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-002.1 (AC-TEN-17-08) | Given the live check log, when latency is returned, then the average response time and the p95 are returned against the target of p95 under 250 ms, with the reference figures of about 32 ms, 61 ms and 104 ms (CPU) kept as the measured starting values; server errors under load are returned against none. | TC-TEN10-002-J01 (unit), TC-TEN10-002-P01 (API) | Proposed |
| TEN10-002.2 (AC-TEN-17-09) | Given the busiest minute of the live log and the latest load-test run, when throughput is returned, then it is compared with the target of the server class in use (15 to 25 checks per second on an 8-core server, 40 to 60 on a T4 GPU server). | TC-TEN10-002-J02 (unit), TC-TEN10-002-P02 (API) | Proposed |
| TEN10-002.3 (AC-TEN-17-17) | Given the speed-by-step series, when it is returned, then it gives the average time of decode, detect, live-person check, embed, search and record from the live check log, and their total. | TC-TEN10-002-J03 (unit), TC-TEN10-002-P03 (API) | Proposed |
| TEN10-002.4 (AC-SEC-TEN-17-01) | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the series call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-002-S01 (security) | Proposed |
| TEN10-002.5 (AC-SEC-TEN-17-06) | Given a metric name not on the allowed list, a period with start after end or beyond the data kept, a step other than hour or day, or a gate that is not the tenant's, when it is sent to the series call, then the server refuses it with the standard error naming the field. | TC-TEN10-002-S02 (security) | Proposed |
| TEN10-002.6 (AC-SEC-TEN-17-07) | Given hostile strings in the period or gate parameters of the series call, when they are sent, then they are plain text and no query is altered. | TC-TEN10-002-S03 (security) | Proposed |
| TEN10-002.7 (AC-SEC-TEN-17-09) | Given a series request for more points than the stated maximum or more requests than the rate limit, when it is sent, then it is refused or limited with the standard error and the wait time. | TC-TEN10-002-S04 (security) | Proposed |
| TEN10-002.8 (AC-SEC-TEN-17-10) | Given any series reply, when it is read, then it holds no photo, no face template, no employee ID and no identifier of a test picture; figures appear only as counts, rates and times. | TC-TEN10-002-S05 (security) | Proposed |
| TEN10-002.9 (AC-SEC-TEN-17-15) | Given any failure of the series call, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-002-S06 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-002-C03 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN10-002-V01 | metric: On the allowed list -> INVALID_REQUEST naming `metric` | Proposed |
| TC-TEN10-002-V02 | step: hour or day -> INVALID_REQUEST naming `step` | Proposed |
| TC-TEN10-002-V03 | period: Real dates, within data kept -> INVALID_REQUEST naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-002-P04 | alternative flow | API | No data for the period: an empty series, not an error. |
| TC-TEN10-002-P05 | alternative flow | API | Metric not on the list: refused. |
| TC-TEN10-002-P06 | alternative flow | API | More points than the maximum: refused with the limit stated. |
| TC-TEN10-002-P07 | alternative flow | API | Throughput with no busy minute yet: none, status not available. |
| TC-TEN10-002-P08 | named error | API | INVALID_REQUEST: Metric, step or period rule broken -> 400 naming the field |
| TC-TEN10-002-P09 | named error | API | RATE_LIMITED: Too many requests -> 429 with wait time |
| TC-TEN10-002-P10 | named error | API | NOT_FOUND: Gate of another tenant -> 404, recorded |

## US-TEN10-003 - Evaluation runs, curves and the age of the latest run

Type BE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-003.1 (AC-TEN-17-01) | Given at least one evaluation run, when the evaluations call is made, then it returns the date of the latest run and the number of labelled pictures it used, and marks the speed figures as live. | TC-TEN10-003-J01 (unit), TC-TEN10-003-P01 (API) | Proposed |
| TEN10-003.2 (AC-TEN-17-10) | Given no evaluation run has been stored for the tenant, when the call is made, then it returns no run, no accuracy figure and no status for FAR, FRR, APCER or BPCER. | TC-TEN10-003-J02 (unit), TC-TEN10-003-P02 (API) | Proposed |
| TEN10-003.3 (AC-TEN-17-12) | Given the latest run is older than 90 days (shared day helper, clock test at the 90th day), when the call is made, then the reply flags it with the run date; the figures of that run are still returned. | TC-TEN10-003-J03 (unit), TC-TEN10-003-P03 (API) | Proposed |
| TEN10-003.4 (AC-TEN-17-13) | Given a run, when the threshold curve is returned, then FAR and FRR are given against the match threshold together with the chosen threshold in force for the tenant (0.42 by default). | TC-TEN10-003-J04 (unit), TC-TEN10-003-P04 (API) | Proposed |
| TEN10-003.5 (AC-TEN-17-14) | Given a run, when the spoof curve is returned, then APCER and BPCER are given against the live-person score. | TC-TEN10-003-J05 (unit), TC-TEN10-003-P05 (API) | Proposed |
| TEN10-003.6 (AC-TEN-17-18) | Given any figure of the reply, when it is read, then it says whether it is live or measured, and for a measured figure the run date and size. | TC-TEN10-003-J06 (unit), TC-TEN10-003-P06 (API) | Proposed |
| TEN10-003.7 (AC-SEC-TEN-17-01) | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the evaluations call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-003-S01 (security) | Proposed |
| TEN10-003.8 (AC-SEC-TEN-17-04) | Given a Platform Super Admin or Platform Support user, when they call the evaluations call through the tenant routes, then the server refuses them until a decision gives them a right. | TC-TEN10-003-S02 (security) | Proposed |
| TEN10-003.9 (AC-SEC-TEN-17-06) | Given a run id that is not a number or not the tenant's, a gate that is not the tenant's, or a format other than JSON or CSV, when it is sent to the evaluations call, then the server refuses it with the standard error naming the field. | TC-TEN10-003-S03 (security) | Proposed |
| TEN10-003.10 (AC-SEC-TEN-17-07) | Given hostile strings in the run or gate parameters, when they are sent, then they are plain text and no query is altered. | TC-TEN10-003-S04 (security) | Proposed |
| TEN10-003.11 (AC-SEC-TEN-17-10) | Given any evaluations reply, when it is read, then it holds no photo, no face template, no employee ID and no identifier of a test picture; accuracy appears only as counts, rates and curve points. | TC-TEN10-003-S05 (security) | Proposed |
| TEN10-003.12 (AC-SEC-TEN-17-12) | Given a stored evaluation result, when anyone tries to change it through the console or the API, then it is refused; results are written only by the evaluation command, and a change made behind the application is detected. | TC-TEN10-003-S06 (security) | Proposed |
| TEN10-003.13 (AC-SEC-TEN-17-15) | Given any failure of the evaluations call, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-003-S07 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-003-C02 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN10-003-V01 | run_id: A number of a run of the tenant -> INVALID_REQUEST or NOT_FOUND | Proposed |
| TC-TEN10-003-V02 | limit: 1 to 200 -> INVALID_REQUEST naming `limit` | Proposed |
| TC-TEN10-003-V03 | format: json or csv -> INVALID_REQUEST naming `format` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-003-P07 | alternative flow | API | No run: empty `runs`, no curve, no figure. |
| TC-TEN10-003-P08 | alternative flow | API | A run before a model change: marked before the change (Annex E.9). |
| TC-TEN10-003-P09 | alternative flow | API | Strictness changed on TEN-13 after the run: the chosen threshold shows the strictness in force; the figures are those of the run. |
| TC-TEN10-003-P10 | alternative flow | API | A run on public benchmark pictures belongs to no tenant and is not returned (Appendix B point 8). |
| TC-TEN10-003-P11 | alternative flow | API | Run id of another tenant: NOT_FOUND, recorded. |
| TC-TEN10-003-P12 | named error | API | NOT_FOUND: Run or gate of another tenant -> 404, recorded |
| TC-TEN10-003-P13 | named error | API | INVALID_REQUEST: Parameter rule broken -> 400 naming the field |
| TC-TEN10-003-P14 | named error | API | FORBIDDEN: Platform user -> 403, recorded |

## US-TEN10-004 - CSV of the table behind each panel

Type BE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-004.1 (AC-TEN-17-16) | Given a table view, when the CSV of a panel is requested, then a CSV of the table behind the graph is returned and its values equal those the panel's call returns. | TC-TEN10-004-J01 (unit), TC-TEN10-004-P01 (API) | Proposed |
| TEN10-004.2 (AC-SEC-TEN-17-06) | Given a panel name not on the list or a format other than JSON or CSV, or a period, gate or run id that breaks its rule, when it is sent to the export, then the server refuses it with the standard error naming the field. | TC-TEN10-004-S01 (security) | Proposed |
| TEN10-004.3 (AC-SEC-TEN-17-07) | Given hostile strings in the period, gate or run parameters of the export, when they are sent, then they are plain text and no query is altered. | TC-TEN10-004-S02 (security) | Proposed |
| TEN10-004.4 (AC-SEC-TEN-17-08) | Given a group name that begins with =, +, - or @, when the table is exported to CSV, then the cell is neutralised so a spreadsheet does not run it. | TC-TEN10-004-S03 (security) | Proposed |
| TEN10-004.5 (AC-SEC-TEN-17-09) | Given repeated export requests above the rate limit or a table with more rows than the stated maximum, when it is sent, then it is refused or limited with the standard error and the wait time. | TC-TEN10-004-S04 (security) | Proposed |
| TEN10-004.6 (AC-SEC-TEN-17-10) | Given any export, when it is read, then it holds no photo, no face template, no employee ID and no identifier of a test picture. | TC-TEN10-004-S05 (security) | Proposed |
| TEN10-004.7 (AC-SEC-TEN-17-13) | Given a CSV export or a refused request, when it happens, then an administrator audit entry records who, what (panel, period), when and result. | TC-TEN10-004-S06 (security) | Proposed |
| TEN10-004.8 (AC-SEC-TEN-17-14) | Given a CSV download, when the reply headers are read, then they tell browsers and proxies not to store it. | TC-TEN10-004-S07 (security) | Proposed |
| TEN10-004.9 (AC-SEC-TEN-17-15) | Given any failure of the export, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-004-S08 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-004-C04 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN10-004-V01 | panel: parameters, evaluations or series -> INVALID_REQUEST naming `panel` | Proposed |
| TC-TEN10-004-V02 | format: csv -> INVALID_REQUEST naming `format` | Proposed |
| TC-TEN10-004-V03 | filters: As the panel's call -> INVALID_REQUEST naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-004-P02 | alternative flow | API | Panel with no data: the header row only. |
| TC-TEN10-004-P03 | alternative flow | API | Unknown panel: refused. |
| TC-TEN10-004-P04 | alternative flow | API | Too many exports: RATE_LIMITED. |
| TC-TEN10-004-P05 | alternative flow | API | Session ended: UNAUTHORIZED. |
| TC-TEN10-004-P06 | named error | API | INVALID_REQUEST: Panel, format or filter rule broken -> 400 |
| TC-TEN10-004-P07 | named error | API | RATE_LIMITED: Too many -> 429 with wait time |
| TC-TEN10-004-P08 | named error | API | FORBIDDEN: Platform user -> 403, recorded |

## US-TEN10-005 - Key-based telemetry calls for integrators

Type BE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-005.1 (AC-SEC-TEN-17-02) | Given the key-based calls under /v1/telemetry, when they are called with a missing, wrong, revoked or out-of-scope key, then they are refused (401 or 403) and the tenant is the tenant of the key. | TC-TEN10-005-S01 (security) | Proposed |
| TEN10-005.2 (AC-SEC-TEN-17-01) | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the /v1/telemetry parameters, series or evaluations calls, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-005-S02 (security) | Proposed |
| TEN10-005.3 (AC-SEC-TEN-17-06) | Given a metric name not on the list, a bad period, a step other than hour or day, a gate that is not the tenant's, a run id that is not a number or a format other than JSON or CSV, when it is sent to a /v1/telemetry call, then it is refused with the standard error naming the field. | TC-TEN10-005-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-005-C05 | contract | Proposed |
| TC-TEN10-005-C06 | contract | Proposed |
| TC-TEN10-005-C07 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-005-P01 | alternative flow | API | Missing, wrong, revoked or out-of-scope key: 401 or 403, nothing returned. |
| TC-TEN10-005-P02 | alternative flow | API | Console cookie used on a /v1 route: refused (different credential). |
| TC-TEN10-005-P03 | named error | API | UNAUTHORIZED / FORBIDDEN: Key missing, wrong, revoked or out of scope -> 401 or 403, nothing returned |
| TC-TEN10-005-P04 | named error | API | RATE_LIMITED: Over the key's limit -> 429 with Retry-After |

## US-TEN10-006 - Evaluation run is stored as counts only by the evaluation command

Type INT | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-006.1 (AC-TEN-17-06) | Given a run on ABC's labelled pictures, when the run is stored, then FAR and FRR are stored at the chosen match threshold together with the curve points. | TC-TEN10-006-E01 (end-to-end), TC-TEN10-006-P01 (API) | Proposed |
| TEN10-006.2 (AC-TEN-17-07) | Given a run that includes spoof attempts, when the run is stored, then APCER on the burst check and BPCER are stored with the curve points. | TC-TEN10-006-E02 (end-to-end), TC-TEN10-006-P02 (API) | Proposed |
| TEN10-006.3 (AC-SEC-TEN-17-11) | Given an evaluation run is finished, when the run is stored, then no test picture and no template made from it stays in the tenant's data; only the run, its results and its points are stored (rollback test: a failure part way leaves no partial run). | TC-TEN10-006-S01 (security) | Proposed |
| TEN10-006.4 (AC-SEC-TEN-17-12) | Given a stored evaluation result, when anyone tries to change it through the console or the API, then it is refused; results are written only by the evaluation command, and a change made behind the application is detected. | TC-TEN10-006-S02 (security) | Proposed |
| TEN10-006.5 (AC-SEC-TEN-17-13) | Given an evaluation run, when it starts, then an audit entry records who started it, when, the data set and the model versions. | TC-TEN10-006-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-006-P03 | alternative flow | API | A failure part way: nothing is stored. |
| TC-TEN10-006-P04 | alternative flow | API | Too few trials for FAR below 0.01 percent (30,000 impostor trials, Annex E.4): the run stores its sizes so the page can say so (Appendix B point 3). |
| TC-TEN10-006-P05 | alternative flow | API | A load-test run: stored with throughput and error figures (TBD-Future EPIC-API-09). |
| TC-TEN10-006-P06 | alternative flow | API | Pictures not supplied: no run; the dashboard shows No evaluation run yet. |

## US-TEN10-007 - Same graph/table switch and CSV rules as the Tenant Dashboard

Type INT | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-007.1 (AC-TEN-17-15) | Given the Tenant Dashboard (EPIC-TEN-01) and this dashboard (TEN-17), when the reader presses Table and then Graph on each, then the same switch behaves the same and every panel shows the same numbers as a table. | TC-TEN10-007-E01 (end-to-end), TC-TEN10-007-P01 (API) | Proposed |
| TEN10-007.2 (AC-TEN-17-16) | Given a table view on both dashboards, when the reader presses Export CSV, then the file rules (columns, headers, neutralised cells) are the same and its values equal those on the page. | TC-TEN10-007-E02 (end-to-end), TC-TEN10-007-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-007-P03 | alternative flow | API | The shared component changes: both pages are retested. |

## US-TEN10-008 - Accuracy and speed epic test pack: isolation, roles, no live accuracy, build checks

Type INT | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-008.1 (AC-TEN-17-02) | Given live gate traffic with known outcomes, when the dashboard figures are read, then FAR, FRR, APCER and BPCER do not move; only a stored run changes them. | TC-TEN10-008-E01 (end-to-end), TC-TEN10-008-P01 (API) | Proposed |
| TEN10-008.2 (AC-SEC-TEN-17-01) | Given users of two tenants, when each tries the other's gate, run id or figures on every call, then nothing of the other tenant is returned and every attempt is recorded. | TC-TEN10-008-S01 (security) | Proposed |
| TEN10-008.3 (AC-SEC-TEN-17-03) | Given a Viewer, when any call that stores, starts or changes an evaluation run or a target is tried, then the server refuses it; reading and exporting work. | TC-TEN10-008-S02 (security) | Proposed |
| TEN10-008.4 (AC-SEC-TEN-17-04) | Given a Platform Super Admin or Platform Support user, when they call the tenant routes, then the server refuses them. | TC-TEN10-008-S03 (security) | Proposed |
| TEN10-008.5 (AC-SEC-TEN-17-16) | Given the chart library added for the graphs (Recharts, MIT, suggested in HLD 20.4), when the build runs, then it comes only from the approved registry, is locked in the lock file, is in the bill of materials, and critical and high findings with a fix stop the build. | TC-TEN10-008-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-008-P02 | alternative flow | API | A failure blocks the release of the epic. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN10-008-S05 | A07: N/A |  | `@owasp A07   (N/A)` |
| TC-TEN10-008-S06 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN10-01 GET /admin/v1/kpis/parameters; C-TEN10-02 GET /admin/v1/kpis/evaluations; C-TEN10-03 GET /admin/v1/kpis/series; C-TEN10-04 GET /admin/v1/kpis/{panel}?format=csv; C-TEN10-05 GET /v1/telemetry/parameters; C-TEN10-06 GET /v1/telemetry/evaluations; C-TEN10-07 GET /v1/telemetry/series

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN10-008-S07 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN10-008-S08 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN10-008-S09 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN10-008-S10 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-TEN10-008-S11 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN10-008-S12 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN10-008-S13 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## US-TEN10-009 - Source line and parameter table with status

Type FE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-009.1 (AC-TEN-17-01) | Given at least one evaluation run, when the page opens, then the source line names the date of the latest run and the number of labelled pictures it used, and says that the speed figures are live. | TC-TEN10-009-E01 (end-to-end), TC-TEN10-009-J01 (unit) | Proposed |
| TEN10-009.2 (AC-TEN-17-03) | Given a run, when the parameter table is shown, then each of FAR, FRR, APCER, BPCER, response time, p95, throughput and server errors shows its value, its target and a status of Met, Close to the limit or Not met. | TC-TEN10-009-E02 (end-to-end), TC-TEN10-009-J02 (unit) | Proposed |
| TEN10-009.3 (AC-TEN-17-05) | Given the table, when it is read, then every measure is named as FAR, FRR, APCER, BPCER, latency (response time in ms), p95 and throughput, with the target and how it is measured as in the FR-043 table. | TC-TEN10-009-E03 (end-to-end), TC-TEN10-009-J03 (unit) | Proposed |
| TEN10-009.4 (AC-TEN-17-06) | Given a run on ABC's pictures, when the recognition figures are shown, then FAR is compared with the target below 0.01 percent and FRR with the target below 1.5 percent, both at the chosen match threshold, and the status is the one the server returned. | TC-TEN10-009-E04 (end-to-end), TC-TEN10-009-J04 (unit) | Proposed |
| TEN10-009.5 (AC-TEN-17-07) | Given a run that includes spoof attempts, when the spoof-check figures are shown, then APCER on the burst check is compared with the target below 2 to 5 percent and BPCER with the target below 2 percent. | TC-TEN10-009-E05 (end-to-end), TC-TEN10-009-J05 (unit) | Proposed |
| TEN10-009.6 (AC-TEN-17-08) | Given the live check log, when latency is shown, then the average response time and the p95 are shown against the target of p95 under 250 ms, with the reference figures of about 32 ms, 61 ms and 104 ms (CPU); server errors under load are shown against none. | TC-TEN10-009-E06 (end-to-end), TC-TEN10-009-J06 (unit) | Proposed |
| TEN10-009.7 (AC-TEN-17-09) | Given the busiest minute and the latest load-test run, when throughput is shown, then it is shown against the target of the server class in use (15 to 25 checks per second on an 8-core server, 40 to 60 on a T4 GPU server). | TC-TEN10-009-E07 (end-to-end), TC-TEN10-009-J07 (unit) | Proposed |
| TEN10-009.8 (AC-TEN-17-11) | Given the targets have not been validated on ABC's pictures, when they are shown, then they are shown as targets, not as commitments. | TC-TEN10-009-E08 (end-to-end), TC-TEN10-009-J08 (unit) | Proposed |
| TEN10-009.9 (AC-TEN-17-18) | Given any panel, when it is read, then it says whether its figure is live or measured, and for a measured figure the run date and size. | TC-TEN10-009-E09 (end-to-end), TC-TEN10-009-J09 (unit) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-009-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-009-E10 | alternative flow | end-to-end | No value yet: Not available. |
| TC-TEN10-009-E11 | alternative flow | end-to-end | Reply error: plain message instead of the table. |
| TC-TEN10-009-E12 | alternative flow | end-to-end | No run or an old run: US-TEN10-013. |
| TC-TEN10-009-E13 | named error | end-to-end | Contract errors: Any error of C-TEN10-01 -> Plain message in place of the table |

## US-TEN10-010 - Threshold curve and spoof-check curve

Type FE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-010.1 (AC-TEN-17-13) | Given a run, when the threshold curve is drawn, then FAR and FRR are drawn against the match threshold and the chosen threshold in force for the tenant is marked (0.42 in the page). | TC-TEN10-010-E01 (end-to-end), TC-TEN10-010-J01 (unit) | Proposed |
| TEN10-010.2 (AC-TEN-17-14) | Given a run, when the spoof curve is drawn, then APCER and BPCER are drawn against the live-person score. | TC-TEN10-010-E02 (end-to-end), TC-TEN10-010-J02 (unit) | Proposed |
| TEN10-010.3 (AC-TEN-17-18) | Given a curve panel, when it is read, then it says that its figure is measured and gives the run date and size. | TC-TEN10-010-E03 (end-to-end), TC-TEN10-010-J03 (unit) | Proposed |
| TEN10-010.4 (AC-SEC-TEN-17-16) | Given the chart library added for the graphs (Recharts, MIT), when the build runs, then it comes only from the approved registry, is locked in the lock file, is in the bill of materials, and critical and high findings with a fix stop the build. | TC-TEN10-010-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-010-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-010-E04 | alternative flow | end-to-end | No run: the panels are not drawn (US-TEN10-013). |
| TC-TEN10-010-E05 | alternative flow | end-to-end | Reply error: plain message in place of the chart. |
| TC-TEN10-010-E06 | alternative flow | end-to-end | Strictness changed after the run: the mark shows the strictness in force and the panel says the figures are those of the run. |
| TC-TEN10-010-E07 | named error | end-to-end | Contract errors: Any error of C-TEN10-02 -> Plain message in place of the chart |

## US-TEN10-011 - Speed by step and live figures panel

Type FE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state main), TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state no evaluation run yet)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-011.1 (AC-TEN-17-17) | Given the speed-by-step panel, when it is shown, then it gives the average time of decode, detect, live-person check, embed, search and record from the live check log, and their total (for example Total 186 ms on average). | TC-TEN10-011-E01 (end-to-end), TC-TEN10-011-J01 (unit) | Proposed |
| TEN10-011.2 (AC-TEN-17-18) | Given the speed panel, when it is read, then it says that its figures are live. | TC-TEN10-011-E02 (end-to-end), TC-TEN10-011-J02 (unit) | Proposed |
| TEN10-011.3 (AC-TEN-17-08) | Given the live check log, when latency is shown on the panel, then the average and the p95 are written with their targets and the reference figures. | TC-TEN10-011-E03 (end-to-end), TC-TEN10-011-J03 (unit) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-011-C03 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-011-E04 | alternative flow | end-to-end | No data yet: a message that no checks have been timed yet. |
| TC-TEN10-011-E05 | alternative flow | end-to-end | Reply error: plain message. |
| TC-TEN10-011-E06 | alternative flow | end-to-end | No evaluation run: this panel still shows (US-TEN10-013). |
| TC-TEN10-011-E07 | named error | end-to-end | Contract errors: Any error of C-TEN10-03 -> Plain message |

## US-TEN10-012 - Graph or table switch and Export CSV for every panel

Type FE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state main), TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state table view)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-012.1 (AC-TEN-17-15) | Given the page, when the reader presses Table, then every panel (parameters, both curves, speed by step) shows the same numbers as a table; pressing Graph returns to the charts. | TC-TEN10-012-E01 (end-to-end), TC-TEN10-012-J01 (unit) | Proposed |
| TEN10-012.2 (AC-TEN-17-16) | Given a table view, when the reader presses Export CSV, then a CSV of the table behind the graph is downloaded and its values equal those on the page. | TC-TEN10-012-E02 (end-to-end), TC-TEN10-012-J02 (unit) | Proposed |
| TEN10-012.3 (AC-SEC-TEN-17-09) | Given repeated Export CSV presses above the rate limit, when the server limits them, then the page shows the standard message with the wait time. | TC-TEN10-012-S01 (security) | Proposed |
| TEN10-012.4 (AC-SEC-TEN-17-14) | Given the downloaded file, when the reader opens it, then it is the file the server sent, with no copy kept by the page. | TC-TEN10-012-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-012-C01 | contract | Proposed |
| TC-TEN10-012-C02 | contract | Proposed |
| TC-TEN10-012-C03 | contract | Proposed |
| TC-TEN10-012-C04 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-012-E03 | alternative flow | end-to-end | Rate limited: wait time shown. |
| TC-TEN10-012-E04 | alternative flow | end-to-end | Panel without data: the table shows its header and a message; the CSV has only the header. |
| TC-TEN10-012-E05 | alternative flow | end-to-end | Session ended: sign-in. |
| TC-TEN10-012-E06 | named error | end-to-end | RATE_LIMITED: Too many exports -> Wait time shown |
| TC-TEN10-012-E07 | named error | end-to-end | Contract errors: Any other error of C-TEN10-04 -> Plain message |

## US-TEN10-013 - No evaluation run yet and evaluation older than 90 days

Type FE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state no evaluation run yet), TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state evaluation older than 90 days)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-013.1 (AC-TEN-17-10) | Given no evaluation run has been stored for the tenant, when the page opens, then it shows No evaluation run yet, shows no accuracy figure and no status for FAR, FRR, APCER or BPCER, says ABC supplies the pictures before go-live, and still shows the live speed panel. | TC-TEN10-013-E01 (end-to-end), TC-TEN10-013-J01 (unit) | Proposed |
| TEN10-013.2 (AC-TEN-17-12) | Given the latest run is older than 90 days, when the page opens, then a banner states the run date and asks for a new measurement every quarter and after any model change, and the figures of that run stay visible. | TC-TEN10-013-E02 (end-to-end), TC-TEN10-013-J02 (unit) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-013-C01 | contract | Proposed |
| TC-TEN10-013-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-013-E03 | alternative flow | end-to-end | A model change after the run: the banner says the run is from before the change (suggested). |
| TC-TEN10-013-E04 | alternative flow | end-to-end | Reply error: plain message. |
| TC-TEN10-013-E05 | named error | end-to-end | Contract errors: Any error of the two calls -> Plain message |

## US-TEN10-014 - Read-only view for a Viewer, refusals and end of session

Type FE | workflow W10 Review logs and usage (accuracy and speed check at the end of the flow) | screens TEN-17 Accuracy and Speed Dashboard (HF-TEN-17-accuracy-and-speed-dashboard.html, state main)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN10-014.1 (AC-TEN-17-19) | Given a Viewer, when they open the page, then the notice You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9). is shown, they can read, switch and export, and nothing on the page changes data. | TC-TEN10-014-E01 (end-to-end), TC-TEN10-014-J01 (unit) | Proposed |
| TEN10-014.2 (AC-SEC-TEN-17-01) | Given the server refuses a call because an identifier is not the tenant's, when the page receives the refusal, then it shows a plain message and nothing of another tenant. | TC-TEN10-014-S01 (security) | Proposed |
| TEN10-014.3 (AC-SEC-TEN-17-03) | Given a Viewer, when the page is shown, then it has no control that stores, starts or changes an evaluation run or a target; a refused call is shown as a plain message. | TC-TEN10-014-S02 (security) | Proposed |
| TEN10-014.4 (AC-SEC-TEN-17-04) | Given a platform user reaches the page, when the server refuses the calls, then the page shows a plain message and no tenant figure. | TC-TEN10-014-S03 (security) | Proposed |
| TEN10-014.5 (AC-SEC-TEN-17-15) | Given any failure of a telemetry call, when the page shows it, then only the plain message and the request id are shown, never a stack, query or path. | TC-TEN10-014-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN10-014-C01 | contract | Proposed |
| TC-TEN10-014-C04 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN10-014-E02 | alternative flow | end-to-end | Platform user by address: refusal message. |
| TC-TEN10-014-E03 | alternative flow | end-to-end | Another tenant's identifier in the address: the server refuses; the page shows the message only. |
| TC-TEN10-014-E04 | named error | end-to-end | UNAUTHORIZED: Session ended -> Sign-in |
| TC-TEN10-014-E05 | named error | end-to-end | FORBIDDEN: Platform user -> Plain message |

## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused | AC-SEC-TEN-17-01 | TC-TEN10-001-S01, TC-TEN10-002-S01, TC-TEN10-003-S01, TC-TEN10-005-S02, TC-TEN10-008-S01, TC-TEN10-014-S01 | `@owasp A01 AC-SEC-TEN-17-01  (A user of tenant A cannot read tenant B: the tenan)` |
| A01 | A run id of another tenant answers like an unknown id and is recorded | AC-SEC-TEN-17-01 | TC-TEN10-001-S01, TC-TEN10-002-S01, TC-TEN10-003-S01, TC-TEN10-005-S02, TC-TEN10-008-S01, TC-TEN10-014-S01 | `@owasp A01 AC-SEC-TEN-17-01  (A run id of another tenant answers like an unknown)` |
| A01 | Key-based calls are refused for a missing, wrong, revoked or out-of-scope key; the tenant is the tenant of the key | AC-SEC-TEN-17-02 | TC-TEN10-005-S01 | `@owasp A01 AC-SEC-TEN-17-02  (Key-based calls are refused for a missing, wrong, )` |
| A01 | A Viewer can read and export but no call stores, starts or changes a run or a target (none exists; write methods are refused) | AC-SEC-TEN-17-03 | TC-TEN10-008-S02, TC-TEN10-014-S02 | `@owasp A01 AC-SEC-TEN-17-03  (A Viewer can read and export but no call stores, s)` |
| A01 | Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right | AC-SEC-TEN-17-04 | TC-TEN10-001-S02, TC-TEN10-003-S02, TC-TEN10-008-S03, TC-TEN10-014-S03 | `@owasp A01 AC-SEC-TEN-17-04  (Platform Super Admin and Platform Support are refu)` |
| A02 | Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id | AC-SEC-TEN-17-10 | TC-TEN10-002-S05, TC-TEN10-003-S05, TC-TEN10-004-S05 | `@owasp A02 AC-SEC-TEN-17-10  (Replies and files hold counts, rates and times onl)` |
| A02 | No test picture and no template made from it stays in the tenant's data after a run | AC-SEC-TEN-17-11 | TC-TEN10-006-S01 | `@owasp A02 AC-SEC-TEN-17-11  (No test picture and no template made from it stays)` |
| A02 | A CSV download tells browsers and proxies not to store it | AC-SEC-TEN-17-14 | TC-TEN10-004-S07, TC-TEN10-012-S02 | `@owasp A02 AC-SEC-TEN-17-14  (A CSV download tells browsers and proxies not to s)` |
| A03 | Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field | AC-SEC-TEN-17-06 | TC-TEN10-001-S04, TC-TEN10-002-S02, TC-TEN10-003-S03, TC-TEN10-004-S01, TC-TEN10-005-S03 | `@owasp A03 AC-SEC-TEN-17-06  (Period, gate, panel, metric, step, run id and form)` |
| A03 | Hostile text in the parameters is plain text; queries are parameterised | AC-SEC-TEN-17-07 | TC-TEN10-001-S05, TC-TEN10-002-S03, TC-TEN10-003-S04, TC-TEN10-004-S02 | `@owasp A03 AC-SEC-TEN-17-07  (Hostile text in the parameters is plain text; quer)` |
| A03 | A group name that begins with =, +, - or @ is neutralised in the CSV | AC-SEC-TEN-17-08 | TC-TEN10-004-S03 | `@owasp A03 AC-SEC-TEN-17-08  (A group name that begins with =, +, - or @ is neut)` |
| A04 | The status of a parameter is computed on the server from the stored value and target; no request value changes it | AC-SEC-TEN-17-05 | TC-TEN10-001-S03 | `@owasp A04 AC-SEC-TEN-17-05  (The status of a parameter is computed on the serve)` |
| A04 | Repeated exports above the rate are limited with the wait time; exports above the row cap are refused | AC-SEC-TEN-17-09 | TC-TEN10-002-S04, TC-TEN10-004-S04, TC-TEN10-012-S01 | `@owasp A04 AC-SEC-TEN-17-09  (Repeated exports above the rate are limited with t)` |
| A04 | A series request for more points than the maximum is refused | AC-SEC-TEN-17-09 | TC-TEN10-002-S04, TC-TEN10-004-S04, TC-TEN10-012-S01 | `@owasp A04 AC-SEC-TEN-17-09  (A series request for more points than the maximum )` |
| A05 | Any failure answers with the standard failure body, no stack, query or path | AC-SEC-TEN-17-15 | TC-TEN10-001-S06, TC-TEN10-002-S06, TC-TEN10-003-S07, TC-TEN10-004-S08, TC-TEN10-014-S04 | `@owasp A05 AC-SEC-TEN-17-15  (Any failure answers with the standard failure body)` |
| A06 | Recharts comes only from the approved registry, is in the lock file and the bill of materials; critical and high findings with a fix stop the build | AC-SEC-TEN-17-16 | TC-TEN10-008-S04, TC-TEN10-010-S01 | `@owasp A06 AC-SEC-TEN-17-16  (Recharts comes only from the approved registry, is)` |
| A07 | N/A |  | TC-TEN10-008-S05 | `@owasp A07   (N/A)` |
| A08 | Stored evaluation results cannot be changed through the console or the API; a change made behind the application is detected by a digest | AC-SEC-TEN-17-12 | TC-TEN10-003-S06, TC-TEN10-006-S02 | `@owasp A08 AC-SEC-TEN-17-12  (Stored evaluation results cannot be changed throug)` |
| A09 | A CSV export and a refused request are audited: who, panel, period, when, result | AC-SEC-TEN-17-13 | TC-TEN10-004-S06, TC-TEN10-006-S03 | `@owasp A09 AC-SEC-TEN-17-13  (A CSV export and a refused request are audited: wh)` |
| A09 | The start of an evaluation run is audited: who, when, data set, model versions | AC-SEC-TEN-17-13 | TC-TEN10-004-S06, TC-TEN10-006-S03 | `@owasp A09 AC-SEC-TEN-17-13  (The start of an evaluation run is audited: who, wh)` |
| A10 | N/A |  | TC-TEN10-008-S06 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

