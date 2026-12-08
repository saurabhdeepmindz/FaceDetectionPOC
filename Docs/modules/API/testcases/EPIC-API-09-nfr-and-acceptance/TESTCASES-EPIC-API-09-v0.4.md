# Test cases - EPIC-API-09 EPIC-API-09 Non-functional requirements and acceptance - User stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 19 |
| Acceptance criteria | 43 |
| Criteria with at least one proposed case | 43 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 98 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 2 |
| Functional cases added by S21: error and edge | 24 |
| Functional cases added by S21: contract | 1 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 3, abuse 0, sweep 0, status matrix 0 | 3 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API09-001 - Request size and rate limits on every call

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-001-01 (AC-API-09-13) | Oversized image refused. Given an image over 12 MB or a compressed body over 50 MB, when it is sent, then the answer is HTTP 413 and nothing is processed. | TC-API09-001-J01 (unit), TC-API09-001-P01 (API) | Proposed |
| AC-API09-001-02 (AC-API-09-14) | Large image downscaled. Given an image with a longest side over 1280 pixels and within the size limit, when it is processed, then it is downscaled to 1280 pixels before use and the result is returned as normal. | TC-API09-001-J02 (unit), TC-API09-001-P02 (API) | Proposed |
| AC-API09-001-03 (AC-API-09-15) | Rate limit per key. Given a key sends more than its limit in a minute (default 600), when the next call arrives, then the answer is 429 `RATE_LIMITED` with `Retry-After`; every reply carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`. | TC-API09-001-J03 (unit), TC-API09-001-P03 (API) | Proposed |
| AC-API09-001-04 (AC-SEC-API-09-09) | Compressed body cannot hide size. Given a gzip body within 50 MB compressed that expands far beyond a safe size, when it is read, then reading stops at the decompressed limit and the request is refused. | TC-API09-001-S01 (security) | Proposed |
| AC-API09-001-05 (AC-SEC-API-09-10) | Limits are per key. Given one key floods the service, when another tenant's key calls, then the other key is not slowed by the first key's limit. | TC-API09-001-S02 (security) | Proposed |
| AC-API09-001-06 (AC-SEC-API-09-11) | Standard error for every refusal. Given a 401, 403, 413 or 429 answer, when the body is read, then it is the standard failure body with no stack, path, query or library name. | TC-API09-001-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API09-001-V01 | Image: At most 12 MB; longest side downscaled to 1280 px -> 413 or downscaled | Proposed |
| TC-API09-001-V02 | Body: At most 50 MB compressed -> 413 | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-001-P04 | alternative flow | API | A gzip body within 50 MB that expands far beyond a safe size: reading stops at the decompressed limit and the request is refused (suggested). |
| TC-API09-001-P05 | alternative flow | API | One key floods the service: another tenant's key is not slowed. |
| TC-API09-001-P06 | alternative flow | API | Whether 12 MB is per image or per request is open (Appendix B B-05). |
| TC-API09-001-P07 | named error | API | RATE_LIMITED: Over the key's limit -> 429, `Retry-After` |
| TC-API09-001-P08 | named error | API | Payload too large: Image or body over the limit -> 413, nothing processed |
| TC-API09-001-C01 | contract | contract | C-API09-01: request and response shape (fields, types, status codes); extra fields refused |

## US-API09-002 - Heavy image work does not block other requests

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-002-01 (AC-API-09-07) | Heavy work does not block. Given several heavy image requests are running, when a light request (health, key list) arrives, then it is answered without waiting for the image work; the figures are reported. | TC-API09-002-J01 (unit), TC-API09-002-P01 (API) | Proposed |
| AC-API09-002-02 (AC-SEC-API-09-01) | Bounded work under attack. Given many concurrent large requests, when they exceed the work pool, then the excess is refused with 429 or 503 in the standard body, the service stays up and health calls still answer. | TC-API09-002-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-002-P02 | alternative flow | API | A spike beyond one server's capacity is absorbed by added instances or answered 429 or 503, never with a crash (Appendix B B-02). |

## US-API09-003 - No session state on a server; instances can be added

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-003-01 (AC-API-09-05) | No session state on a server. Given two instances, when one is stopped between two requests of the same caller, then the next request succeeds on the other without a new sign-in or a lost state. | TC-API09-003-J01 (unit), TC-API09-003-P01 (API) | Proposed |
| AC-API09-003-02 (AC-API-09-06) | Scale out. Given the service runs on 2 instances under rising load, when instances are added, then throughput rises and latency falls, with no change to any caller. | TC-API09-003-J02 (unit), TC-API09-003-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-003-P03 | alternative flow | API | Cache and database are shared; nothing is kept in instance memory between requests. |

## US-API09-004 - Search stays fast as employees grow and never crosses tenants

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-004-01 (AC-API-09-08) | Search stays fast as employees grow. Given 10,000, 100,000 and 1,000,000 enrolled templates, when 1:N searches run, then search time grows slowly and recall holds, including for a very small group with a tenant filter; the figures are reported. | TC-API09-004-J01 (unit), TC-API09-004-P01 (API) | Proposed |
| AC-API09-004-02 (AC-SEC-API-09-03) | Search never crosses tenants. Given a vector search by tenant A, when the group filter is small or absent, then no candidate of tenant B is ever returned. | TC-API09-004-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-004-P02 | alternative flow | API | Recall loss in a very small filtered group is a known risk (HLD 15.2 risk 4). |

## US-API09-005 - Monthly allowance and suspended tenants are refused cleanly

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-005-01 (AC-API-09-01) | Monthly volume. Given a tenant with a monthly allowance of 300,000 and a day of 10,000 checks, when the month runs, then no check is refused for allowance before the allowance is reached; the unit (checks or photos) follows the answer to Q-001. | TC-API09-005-J01 (unit), TC-API09-005-P01 (API) | Proposed |
| AC-API09-005-02 (AC-SEC-API-09-02) | Allowance refusal is controlled. Given a tenant over its allowance or suspended, when a check is sent, then it is refused with `ALLOWANCE_EXCEEDED` or `TENANT_SUSPENDED` in the standard body and writes no partial result. | TC-API09-005-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-005-P02 | alternative flow | API | Whether 300,000 counts checks or photos is open (Appendix B B-01); the unit follows Q-001. |

## US-API09-006 - Revoked keys stop at once and keys are stored as hashes

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-006-01 (AC-API-09-09) | Revocation at once. Given a key was revoked, when it is used again, then the call is refused with `UNAUTHORIZED` at once (and never later than 60 seconds, the cache life). | TC-API09-006-J01 (unit), TC-API09-006-P01 (API) | Proposed |
| AC-API09-006-02 (AC-SEC-API-09-07) | Key shown once, stored as hash. Given a key was created, when the database and every later reply are read, then the secret is not present; only the SHA-256 hash is stored. | TC-API09-006-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-006-P02 | alternative flow | API | A key is revoked while requests are in flight: later requests are refused. |

## US-API09-007 - Key scope and test keys are enforced

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-007-01 (AC-SEC-API-09-05) | Key scope is enforced. Given a device-scope key, when it calls an administrator-scope route (key management), then the server refuses with `FORBIDDEN` and logs it. | TC-API09-007-S01 (security) | Proposed |
| AC-API09-007-02 (AC-SEC-API-09-06) | Test keys never reach live data. Given a sandbox key (`sk_test_...`), when it is used against live data, then it is refused; a live key (`sk_live_...`) does not work in the sandbox. | TC-API09-007-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-007-P01 | alternative flow | API | Sandbox checks are not counted against the allowance (Annex D.7). |

## US-API09-008 - Alert on repeated refusals

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-008-01 (AC-SEC-API-09-12) | Alerts on repeated refusals. Given repeated failed key use or refusals above the stated threshold, when it happens, then an alert goes to the named owner. | TC-API09-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-008-P01 | alternative flow | API | Threshold and owner are to be confirmed. |

## US-API09-009 - Every query is limited to the key's tenant, with one negative test per resource

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-009-01 (AC-API-09-10) | Every query is limited to the key's tenant. Given a verified key of tenant A, when any call reads or writes data, then only rows of tenant A are touched and the tenant is never read from the request. | TC-API09-009-J01 (unit), TC-API09-009-P01 (API) | Proposed |
| AC-API09-009-02 (AC-SEC-API-09-04) | Cross-tenant test per resource. Given keys of tenant A and tenant B, when A reads, changes or deletes B's employees, keys, logs or figures by changing any id in a call, then nothing of B is returned or changed; one negative test exists for every resource. | TC-API09-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-009-P02 | alternative flow | API | Tenant id sent in path, query or body is ignored or refused. |

## US-API09-010 - Encryption, memory-only photos and clean logs are proved

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-010-01 (AC-API-09-11) | Encrypted connection and storage. Given the entry point and the storage settings, when they are checked, then connections use the TLS version fixed in Appendix B (FR-044.2 says 1.3) and stored data and backups are encrypted with AES-256. | TC-API09-010-J01 (unit), TC-API09-010-P01 (API) | Proposed |
| AC-API09-010-02 (AC-API-09-12) | Live photos in memory only. Given photos sent to any call, when the call ends, then no image is on disk (proved by AC-API-07-07 to 09). | TC-API09-010-J02 (unit), TC-API09-010-P02 (API) | Proposed |
| AC-API09-010-03 (AC-SEC-API-09-14) | Keys and images never logged. Given the logs of a test run, when they are scanned, then no key, secret, image or template is present. | TC-API09-010-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-010-P03 | alternative flow | API | The TLS minimum is open (Appendix B B-04). |

## US-API09-011 - Check administrator second factor and sign-in limits

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-011-01 (AC-API-09-16) | Administrator second factor. Given an administrator with the right password, when no valid second code is given, then no session is created (built and tested in EPIC-LGN-01). | TC-API09-011-E01 (end-to-end), TC-API09-011-P01 (API) | Proposed |
| AC-API09-011-02 (AC-SEC-API-09-08) | Sign-in limits. Given 5 wrong sign-ins or repeated sign-in calls, when another is tried, then the account is locked and the answer does not say whether the account exists. | TC-API09-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-011-P02 | alternative flow | API | The build is in EPIC-LGN-01; a failure is a defect there. |
| TC-API09-011-P03 | alternative flow | API | The HLD sentence about recovery codes conflicts with decision L-D4 (Appendix B B-14). |

## US-API09-012 - Release security gates

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-012-01 (AC-API-09-17) | Release security checks. Given a release candidate, when the release gate runs, then container scan, dependency audit, the API checklist and the key and tenant boundary test have all run and their reports are stored; a critical or high finding with a fix stops the release. | TC-API09-012-J01 (unit), TC-API09-012-P01 (API) | Proposed |
| AC-API09-012-02 (AC-SEC-API-09-13) | Scans stop the release. Given a build with a critical or high finding that has a fix, when the pipeline runs, then the release is stopped; a bill of materials exists for each release. | TC-API09-012-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-012-P02 | alternative flow | API | The API Top 10 checklist is mapped to the baseline controls (Appendix B B-07). |

## US-API09-013 - Environments start from one release and hold no live data

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-013-01 (AC-API-09-18) | Environments exist. Given the four environments of FR-045.1 (local proof of concept, staging, production cloud on CPU or GPU, customer on-premise), when each is deployed from the same release, then each starts and answers its ready probe; their naming against HLD 7.7 is fixed in Appendix B. | TC-API09-013-E01 (end-to-end), TC-API09-013-P01 (API) | Proposed |
| AC-API09-013-02 (AC-SEC-API-09-16) | No live data in test environments. Given the preview and test environments, when their data is checked, then it is synthetic or the agreed customer test set; live keys and live tenants are absent. | TC-API09-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-013-P02 | alternative flow | API | Names differ from HLD 7.7 (Appendix B B-03). |

## US-API09-014 - Automated functional test run

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-014-01 (AC-API-09-19) | Automated functional tests. Given a release candidate, when the automated suite runs, then every API group (faces, liveness, keys, telemetry, health, console calls) is exercised and the pass report is stored. | TC-API09-014-E01 (end-to-end), TC-API09-014-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-014-P02 | alternative flow | API | A failing test stops acceptance. |

## US-API09-015 - Recognition and spoof evaluation on ABC's pictures

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-015-01 (AC-API-09-20) | Recognition and spoof evaluation on ABC's data. Given ABC's labelled pictures, when the evaluation runs, then a report states data set, picture counts, model versions, threshold, FAR, FRR, APCER, BPCER, curves and every miss, against the FR-043 targets (display in EPIC-TEN-10). | TC-API09-015-E01 (end-to-end), TC-API09-015-P01 (API) | Proposed |
| AC-API09-015-02 (AC-SEC-API-09-15) | Test pictures are protected. Given pictures supplied by ABC for evaluation, when the report is finished, then the pictures are deleted, were used only under a signed test agreement, and appear in no log or report. | TC-API09-015-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-015-P02 | alternative flow | API | Pictures arrive late or too few (CQ-07; minimum counts in HLD 15.3). |

## US-API09-016 - Load test and spike

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-016-01 (AC-API-09-02) | Peak rate. Given a load of 10 to 15 checks a second held for 30 minutes with 100,000 templates, when the load test runs, then there are no server errors and p95 stays under 250 ms (the p95 target belongs to FR-043). | TC-API09-016-E01 (end-to-end), TC-API09-016-P01 (API) | Proposed |
| AC-API09-016-02 (AC-API-09-21) | Load test. Given the test environment, when 15 checks a second are held for 30 minutes, then there are no server errors and p95 is under 250 ms. | TC-API09-016-E02 (end-to-end), TC-API09-016-P02 (API) | Proposed |
| AC-API09-016-03 (AC-API-09-22) | Spike. Given the same environment, when the load jumps to 50 checks a second, then the behaviour is recorded: instances are added, no check is lost silently, and refusals carry 429 or 503; the pass rule is set in Appendix B. | TC-API09-016-E03 (end-to-end), TC-API09-016-P03 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-016-P04 | alternative flow | API | Spike value (50 a second against 6 times) and its pass rule are open (Appendix B B-02). |

## US-API09-017 - Throughput on one 8-core server and one T4 GPU server

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-017-01 (AC-API-09-03) | One 8-core server. Given one 8-core server, when load is ramped, then the sustained checks a second are measured and reported against the target of 15 to 25; it is a target until measured on ABC's pictures. | TC-API09-017-E01 (end-to-end), TC-API09-017-P01 (API) | Proposed |
| AC-API09-017-02 (AC-API-09-04) | One T4 GPU server. Given a GPU claim is offered, when the same load is run on one T4 server, then the sustained checks a second are reported against the target of 40 to 60; if no GPU claim is made, the report says 'not measured'. | TC-API09-017-E02 (end-to-end), TC-API09-017-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-017-P03 | alternative flow | API | There is no pass rule yet (Appendix B B-12). |

## US-API09-018 - Security test run and route inventory

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-018-01 (AC-API-09-23) | Security test. Given the release candidate, when the security test runs, then it covers tenant boundaries, key scope, size and rate limits, error bodies and the route inventory; the report states it is Deepmindz's own test and not an independent penetration test or a certification. | TC-API09-018-E01 (end-to-end), TC-API09-018-P01 (API) | Proposed |
| AC-API09-018-02 (AC-SEC-API-09-18) | Route inventory proves guards. Given the security test, when the list of routes is compared with the written public list, then every route other than the public list has a guard and a refusal test. | TC-API09-018-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-018-P02 | alternative flow | API | A route without a guard fails the inventory. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-API09-018-S02 | A03: N/A |  | `@owasp A03   (N/A)` |
| TC-API09-018-S03 | A08: N/A |  | `@owasp A08   (N/A)` |
| TC-API09-018-S04 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases

This epic owns no route of its own; the routes it uses are covered by the abuse cases of their owner epic and by the route sweep of EPIC-SEC-01.


## US-API09-019 - Keep acceptance reports and answer the compliance question

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API09-019-01 (AC-API-09-24) | Compliance as in FR-030. Given the compliance questions of the Digital Personal Data Protection Act, 2023 and GDPR, when ABC asks what Phase 1 covers, then the answer is the list of FR-030.1 (deletion, memory-only, template-only) and the later-phase list of FR-030.2. | TC-API09-019-E01 (end-to-end), TC-API09-019-P01 (API) | Proposed |
| AC-API09-019-02 (AC-API-09-25) | Reused in the HLD. Given the High-Level Design, when section 15 and its test table are read, then they carry the targets and the proof methods of this epic. | TC-API09-019-E02 (end-to-end), TC-API09-019-P02 (API) | Proposed |
| AC-API09-019-03 (AC-SEC-API-09-17) | Test results are kept. Given an acceptance run, when it ends, then the report is stored with date, release, environment and who ran it. | TC-API09-019-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API09-019-P03 | alternative flow | API | Whether GDPR applies is asked in Q-015 (Appendix B B-09). |

## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Vector search by tenant A never returns a candidate of tenant B, with a small or absent group filter | AC-SEC-API-09-03 | TC-API09-004-S01 | `@owasp A01 AC-SEC-API-09-03  (Vector search by tenant A never returns a candidat)` |
| A01 | One negative cross-tenant test exists for every resource (read, change, delete) | AC-SEC-API-09-04 | TC-API09-009-S01 | `@owasp A01 AC-SEC-API-09-04  (One negative cross-tenant test exists for every re)` |
| A01 | A device-scope key is refused on an administrator-scope route and the refusal is logged | AC-SEC-API-09-05 | TC-API09-007-S01 | `@owasp A01 AC-SEC-API-09-05  (A device-scope key is refused on an administrator-)` |
| A01 | A sandbox key never reaches live data; a live key does not work in the sandbox | AC-SEC-API-09-06 | TC-API09-007-S02 | `@owasp A01 AC-SEC-API-09-06  (A sandbox key never reaches live data; a live key )` |
| A01 | Every route other than the written public list has a guard and a refusal test | AC-SEC-API-09-18 | TC-API09-018-S01 | `@owasp A01 AC-SEC-API-09-18  (Every route other than the written public list has)` |
| A02 | The key secret is not in the database or any later reply; only the SHA-256 hash is stored | AC-SEC-API-09-07 | TC-API09-006-S01 | `@owasp A02 AC-SEC-API-09-07  (The key secret is not in the database or any later)` |
| A02 | ABC's evaluation pictures are deleted after the report and appear in no log or report | AC-SEC-API-09-15 | TC-API09-015-S01 | `@owasp A02 AC-SEC-API-09-15  (ABC's evaluation pictures are deleted after the re)` |
| A02 | No key, secret, image or template in the logs of a full test run | AC-SEC-API-09-14 | TC-API09-010-S01 | `@owasp A02 AC-SEC-API-09-14  (No key, secret, image or template in the logs of a)` |
| A04 | Bounded work under attack: excess refused with 429 or 503, service stays up, health answers | AC-SEC-API-09-01 | TC-API09-002-S01 | `@owasp A04 AC-SEC-API-09-01  (Bounded work under attack: excess refused with 429)` |
| A04 | Over-allowance or suspended tenant is refused with a controlled code and no partial result | AC-SEC-API-09-02 | TC-API09-005-S01 | `@owasp A04 AC-SEC-API-09-02  (Over-allowance or suspended tenant is refused with)` |
| A04 | A gzip body within 50 MB compressed cannot expand past the decompressed limit | AC-SEC-API-09-09 | TC-API09-001-S01 | `@owasp A04 AC-SEC-API-09-09  (A gzip body within 50 MB compressed cannot expand )` |
| A04 | One key's flood does not slow another tenant's key | AC-SEC-API-09-10 | TC-API09-001-S02 | `@owasp A04 AC-SEC-API-09-10  (One key's flood does not slow another tenant's key)` |
| A05 | Every 401, 403, 413 and 429 uses the standard failure body without stack, path, query or library name | AC-SEC-API-09-11 | TC-API09-001-S03 | `@owasp A05 AC-SEC-API-09-11  (Every 401, 403, 413 and 429 uses the standard fail)` |
| A05 | Test and preview environments hold only synthetic or agreed test data; no live key or tenant | AC-SEC-API-09-16 | TC-API09-013-S01 | `@owasp A05 AC-SEC-API-09-16  (Test and preview environments hold only synthetic )` |
| A06 | A critical or high finding with a fix stops the release; a bill of materials exists per release | AC-SEC-API-09-13 | TC-API09-012-S01 | `@owasp A06 AC-SEC-API-09-13  (A critical or high finding with a fix stops the re)` |
| A07 | Five wrong sign-ins lock the account and the answer does not say whether the account exists | AC-SEC-API-09-08 | TC-API09-011-S01 | `@owasp A07 AC-SEC-API-09-08  (Five wrong sign-ins lock the account and the answe)` |
| A09 | Repeated refusals above the stated threshold alert the named owner | AC-SEC-API-09-12 | TC-API09-008-S01 | `@owasp A09 AC-SEC-API-09-12  (Repeated refusals above the stated threshold alert)` |
| A09 | Logs of a full test run hold no key, secret, image or template (scan) | AC-SEC-API-09-14 | TC-API09-010-S01 | `@owasp A09 AC-SEC-API-09-14  (Logs of a full test run hold no key, secret, image)` |
| A09 | Each acceptance run stores a report with date, release, environment and who ran it | AC-SEC-API-09-17 | TC-API09-019-S01 | `@owasp A09 AC-SEC-API-09-17  (Each acceptance run stores a report with date, rel)` |
| A03 | N/A |  | TC-API09-018-S02 | `@owasp A03   (N/A)` |
| A08 | N/A |  | TC-API09-018-S03 | `@owasp A08   (N/A)` |
| A10 | N/A |  | TC-API09-018-S04 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

