# Test cases - EPIC-API-05 EPIC-API-05 REST contract and terminal link - user stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 15 |
| Acceptance criteria | 47 |
| Criteria with at least one proposed case | 47 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 142 |
| of which not tied to one criterion | 29 |
| of which proposed validation cases | 2 |
| Functional cases added by S21: error and edge | 26 |
| Functional cases added by S21: contract | 0 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 2 |
| Security cases added by S23: control 0, abuse 7, sweep 0, status matrix 0 | 7 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API05-001 - Reply envelope, status codes and the fixed list of reason codes

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-001-01 (AC-API-05-01) | Given the endpoint list of FR-031.1, when the OpenAPI description is read, then each listed method and path is present under `/v1` and answers with the standard reply shape. | TC-API05-001-J01 (unit), TC-API05-001-P01 (API) | Proposed |
| SC-API05-001-02 (AC-API-05-06) | Given a refused check, when the reply is read, then `error.code` is one of the fixed codes of Annex D.5 (the FR-031.3 list plus the spoof codes of FR-017 to FR-019), with `message` and `hint`, and the code text is the same in every release. | TC-API05-001-J02 (unit), TC-API05-001-P02 (API) | Proposed |
| SC-API05-001-03 (AC-API-05-07) | Given a completed check that does not match, when the reply is read, then it is HTTP 200 with `matched` false: a non-match is a normal result, not an error. | TC-API05-001-J03 (unit), TC-API05-001-P03 (API) | Proposed |
| SC-API05-001-04 (AC-API-05-08) | Given a key that is wrong, a body over the size cap, or a key over its limit, when the call is made, then the reply is 401, 413 or 429 (with `Retry-After`) and a fixed code from the list. | TC-API05-001-J04 (unit), TC-API05-001-P04 (API) | Proposed |
| SC-API05-001-05 (AC-SEC-API-05-09) | Given a failure of any kind, including an unknown route, when the reply is read, then the body is the standard failure body without stack, query, path or library names. | TC-API05-001-S01 (security) | Proposed |
| SC-API05-001-06 (AC-SEC-API-05-11) | Given any reply or log line of any call, when it is scanned, then no image, face template, key secret, password or token appears. | TC-API05-001-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-001-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-001-P05 | alternative flow | API | A code refused in one release keeps its text in the next; new codes are added, none renamed. |
| TC-API05-001-P06 | alternative flow | API | FRD list and Annex D.5 differ: Annex D.5 is the master list (Appendix B 2). |
| TC-API05-001-P07 | named error | API | any failure: unknown route, exception, dependency down -> standard failure body, correct status |

## US-API05-002 - Key sign-in: tenant and scope from the key, revoke within 60 seconds

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-002-01 (AC-API-05-02) | Given a valid `X-API-Key: <key_id>.<secret>`, when a listed call is made, then the tenant and the scope (`device` or `admin`) come from the key and the call is processed for that tenant only. | TC-API05-002-J01 (unit), TC-API05-002-P01 (API) | Proposed |
| SC-API05-002-02 (AC-SEC-API-05-01) | Given any listed route called with no key, a wrong key or a revoked key, when the call is made, then 401 with the standard error, no work done, a security-log entry written; only the written public routes (health) need no key. | TC-API05-002-S01 (security) | Proposed |
| SC-API05-002-03 (AC-SEC-API-05-02) | Given a body, path or query that names another tenant, or an employee id or key id of another tenant, when the call is made, then the tenant comes from the key only; the record is not found (`NOT_FOUND`) and nothing of the other tenant is shown or changed. | TC-API05-002-S02 (security) | Proposed |
| SC-API05-002-04 (AC-SEC-API-05-04) | Given a key just revoked, when it is used within 60 seconds and after, then it is refused at once on revoke (cache cleared) and in any case within 60 seconds; the stored value is a hash and the secret was shown once. | TC-API05-002-S03 (security) | Proposed |
| SC-API05-002-05 (AC-SEC-API-05-12) | Given any call (accepted or refused), when the logs are read, then an entry exists with request id, tenant, key id (not the secret), route, outcome and time; failed key checks are logged. | TC-API05-002-S04 (security) | Proposed |
| SC-API05-002-06 (AC-SEC-API-05-13) | Given the key cache or database check fails, when a call is made, then the call is refused (never allowed by default); limits and challenge values fail closed for the burst tier. | TC-API05-002-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-002-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-002-P02 | alternative flow | API | No, wrong or revoked key: 401, no work done, security-log entry. |
| TC-API05-002-P03 | alternative flow | API | Key cache or database check fails: the call is refused, never allowed by default. |
| TC-API05-002-P04 | alternative flow | API | Key just revoked: refused at once on revoke and in any case within 60 seconds. |

## US-API05-003 - Photo inputs: frames, single image, infrared image and the tier that ran

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-003-01 (AC-API-05-03) | Given a request with `frames` (2 to 5 images), when it is sent to verify, identify, liveness or enrol, then the burst check runs and the reply states the tier that ran (Tier 2). | TC-API05-003-J01 (unit), TC-API05-003-P01 (API) | Proposed |
| SC-API05-003-02 (AC-API-05-04) | Given a request with `image` only, when it is sent, then the single-photo check runs and the reply states Tier 1 (weaker). | TC-API05-003-J02 (unit), TC-API05-003-P02 (API) | Proposed |
| SC-API05-003-03 (AC-API-05-05) | Given a request with `ir_image` as well, when it is sent, then the infrared check is added and the reply states Tier 3; the same call and the same reply shape serve all three. | TC-API05-003-J03 (unit), TC-API05-003-P03 (API) | Proposed |
| SC-API05-003-04 (AC-API-05-09) | Given a request that holds an image inline (base64 in JSON; binary if the OpenAPI file allows it), when it is sent, then it is accepted; a request that holds a link instead of an image is refused with `INVALID_IMAGE` and nothing is fetched. | TC-API05-003-J04 (unit), TC-API05-003-P04 (API) | Proposed |
| SC-API05-003-05 (AC-API-05-21) | Given a terminal that sends 2 to 5 frames, when the check runs, then all counts in that range are accepted; 3 is recommended; another count is refused with the standard error. | TC-API05-003-J05 (unit), TC-API05-003-P05 (API) | Proposed |
| SC-API05-003-06 (AC-SEC-API-05-08) | Given an image given as a link, including an internal address, when the call is made, then it is refused and the server opens no connection to the address. | TC-API05-003-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-003-C03 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API05-003-V01 | frames: 2 to 5 images -> standard error naming the field | Proposed |
| TC-API05-003-V02 | image: JPEG, PNG or WebP by content, not a link -> `INVALID_IMAGE` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-003-P06 | alternative flow | API | `frames` of 1 or 6 images: refused with the standard error. |
| TC-API05-003-P07 | alternative flow | API | An image given as a link, including an internal address: refused with `INVALID_IMAGE`; no connection is opened. |
| TC-API05-003-P08 | alternative flow | API | All three sent: the strongest tier runs and the reply says which. |

## US-API05-004 - Body size, gzip and safe header values

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-004-01 (AC-API-05-10) | Given a request body compressed with gzip (`Content-Encoding: gzip`, up to 50 MB), when it is sent, then it is accepted; a reply is compressed when the caller asks for it (Appendix B 8). | TC-API05-004-J01 (unit), TC-API05-004-P01 (API) | Proposed |
| SC-API05-004-02 (AC-SEC-API-05-06) | Given a body over 50 MB after decompression or an image over the longest-side cap, when it is sent, then 413 or `INVALID_IMAGE`; the service does not read the whole body into work memory first. | TC-API05-004-S01 (security) | Proposed |
| SC-API05-004-03 (AC-SEC-API-05-07) | Given a wrong type, length, format or range in any field, an image of the wrong type by content, or an unknown field value, when the call is made, then 400 with the standard error naming the field; nothing is saved. | TC-API05-004-S02 (security) | Proposed |
| SC-API05-004-04 (AC-SEC-API-05-18) | Given a caller-supplied `X-Request-Id` or `Idempotency-Key` that has line breaks, is too long or has unsafe characters, when the call is made, then it is refused or replaced; no extra header or log line appears. | TC-API05-004-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-004-C04 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-004-P02 | alternative flow | API | Image over the longest-side cap: 413 or `INVALID_IMAGE`. |
| TC-API05-004-P03 | alternative flow | API | Unsafe `X-Request-Id`: replaced by a generated id; no extra header or log line appears. |
| TC-API05-004-P04 | alternative flow | API | Reply compression is added when the caller sends `Accept-Encoding`. |

## US-API05-005 - Rate limit headers and HTTPS-only rule

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-005-01 (AC-SEC-API-05-05) | Given a key above its per-minute limit (default 600), when a call is made, then 429 `RATE_LIMITED` with `Retry-After`; every reply carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`. | TC-API05-005-S01 (security) | Proposed |
| SC-API05-005-02 (AC-SEC-API-05-10) | Given a request over plain HTTP, when it reaches the entry point, then it is refused or redirected; responses that carry a key secret are marked not to be stored. | TC-API05-005-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-005-C05 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-005-P01 | alternative flow | API | Replies that carry a key secret are marked not to be stored. |

## US-API05-006 - Idempotency-Key and paging on list calls

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-006-01 (AC-API-05-12) | Given the same `Idempotency-Key` on an enrolment or bulk call, when it is sent twice, then the second call returns the first result and creates nothing new (HLD 5.5). Rollback test: when the call fails after the marker is written, no marker is left and the retry runs again. | TC-API05-006-J01 (unit), TC-API05-006-P01 (API) | Proposed |
| SC-API05-006-02 (AC-API-05-13) | Given a list call (`GET /v1/faces`, logs), when `limit` and `cursor` are used, then default 50 and maximum 200 per page; a `limit` above 200 is refused or cut to 200; the cursor is opaque (Annex D.1). | TC-API05-006-J02 (unit), TC-API05-006-P02 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-006-C06 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-006-P03 | alternative flow | API | `limit` above 200: refused or cut to 200. |
| TC-API05-006-P04 | alternative flow | API | A terminal retries verify or identify after a network failure: not covered by the header in Annex D.1; open (Appendix B 11). |

## US-API05-007 - Key routes need an admin-scope key

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-007-01 (AC-SEC-API-05-03) | Given a device-scope key, when it calls the key-management routes (`/v1/api-keys`), then 403 `FORBIDDEN` and a log entry; only an admin-scope key may call them (Annex D.3). | TC-API05-007-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-007-C07 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-007-P01 | alternative flow | API | The same key on `/admin/v1` routes is refused: console routes need a session. |

## US-API05-008 - Test keys: sample data only, not counted, marked as test

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-008-01 (AC-API-05-17) | Given a Tenant Admin (20001), when it creates a test key (`sk_test_...`), then the key works on separate sample data only; it is shown once, like a live key. | TC-API05-008-J01 (unit), TC-API05-008-P01 (API) | Proposed |
| SC-API05-008-02 (AC-API-05-18) | Given a call made with a test key, when usage and logs are read, then the call is not counted in usage (FR-004) and its log row is marked as test. | TC-API05-008-J02 (unit), TC-API05-008-P02 (API) | Proposed |
| SC-API05-008-03 (AC-SEC-API-05-14) | Given a test key, when it names a live employee or group, and a live key names sample data, then each is refused as not found; test and live data never mix. | TC-API05-008-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-008-C07 | contract | Proposed |
| TC-API05-008-C08 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-008-P03 | alternative flow | API | Sandbox as a flag on a key or as a separate sandbox tenant is undecided (Appendix B 7). |

## US-API05-009 - Versioned paths and the OpenAPI file generated from code

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-009-01 (AC-API-05-11) | Given the interface, when a breaking change is released, then it is published under a new version path, and `/v1` keeps working for a notice period (the length is open, Appendix B 9). | TC-API05-009-J01 (unit), TC-API05-009-P01 (API) | Proposed |
| SC-API05-009-02 (AC-API-05-15) | Given a release build, when the pipeline runs, then the OpenAPI 3 file is generated from the code, committed in `docs/openapi/` and equals the live description; a difference fails the build. | TC-API05-009-J02 (unit), TC-API05-009-P02 (API) | Proposed |
| SC-API05-009-03 (AC-SEC-API-05-17) | Given the reference page libraries, when the build runs, then they come from the lock file and the dependency audit passes (critical and high findings with a fix stop the build). | TC-API05-009-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-009-C09 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-009-P03 | alternative flow | API | Notice period has no value in Annex D (Appendix B 9). |

## US-API05-010 - Interactive reference page at /docs

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-010-01 (AC-API-05-14) | Given a non-production environment, when `/docs` is opened, then an interactive reference lists every call, request, reply and code and can send a sample call with a test key. | TC-API05-010-J01 (unit), TC-API05-010-P01 (API) | Proposed |
| SC-API05-010-02 (AC-SEC-API-05-16) | Given the production configuration, when `/docs` and the OpenAPI description are requested, then they follow the decision on documentation in production (Appendix B 5); no debug endpoint is present. | TC-API05-010-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-010-C10 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-010-P02 | alternative flow | API | Production: the page follows the decision on documentation (Appendix B 5); no debug endpoint is present. |

## US-API05-011 - Integration guide for ABC's developers

Type INT | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-011-01 (AC-API-05-16) | Given the integration guide, when it is read by ABC's developer, then it holds request and reply examples, the code list and capture guidelines (distance, lighting, number of photos), and walks through get a key, enrol one employee, run a check. | TC-API05-011-E01 (end-to-end), TC-API05-011-P01 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-011-C10 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-011-P02 | alternative flow | API | ABC supplies the wording of person-facing messages in its language. |

## US-API05-012 - Result block for the terminal: recognition result only

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-012-01 (AC-API-05-19) | Given a matched check, when the reply is read, then it carries the recognition result (outcome, employee id, similarity, tier, timings) and no attendance, shift or late-mark field; FDAPI stores no attendance. | TC-API05-012-J01 (unit), TC-API05-012-P01 (API) | Proposed |
| SC-API05-012-02 (AC-API-05-20) | Given a burst of 3 photos sent in one request, when the check completes, then the result is in the same reply, while the person is at the terminal; no polling is needed. | TC-API05-012-J02 (unit), TC-API05-012-P02 (API) | Proposed |
| SC-API05-012-03 (AC-API-05-24) | Given a check with no match, when the reply is read (W12 alternative path), then it carries the reason so the terminal can show it, and no employee is recorded by FDAPI. | TC-API05-012-J03 (unit), TC-API05-012-P03 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-012-C11 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-012-P04 | alternative flow | API | Frame count outside 2 to 5: refused with the standard error. |

## US-API05-013 - Optional signed webhook after a matched check

Type BE | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-013-01 (AC-API-05-23) | Given ABC chooses the webhook way (Q-009), when a check ends matched, then a signed `check.completed` message is posted to ABC's HTTPS address with no photo or template, retried with back-off for 24 hours and recorded in a delivery log the tenant can read (Annex D.6). | TC-API05-013-J01 (unit), TC-API05-013-P01 (API) | Proposed |
| SC-API05-013-02 (AC-SEC-API-05-15) | Given a webhook address set by a tenant, when a delivery is made, then only an HTTPS address chosen by the Tenant Admin (never by a device call) and not an internal address is used; the message is signed (HMAC-SHA256 with timestamp) and holds no photo or template; the call times out and failures are retried with growing wait. | TC-API05-013-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-013-C12 | contract | Proposed |
| TC-API05-013-C13 | contract | Proposed |
| TC-API05-013-C14 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-013-P02 | alternative flow | API | Address that is not HTTPS or is an internal address: refused when saved. |
| TC-API05-013-P03 | alternative flow | API | ABC's address down for more than 24 hours: marked failed; the operator replays it. |

## US-API05-014 - Terminal link end to end for burst and single-photo terminals

Type INT | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-014-01 (AC-API-05-22) | Given ABC has not yet confirmed the terminal, the way it calls FDAPI or the photos per check, when the contract is used, then it works for a terminal that sends a burst and for one that sends a single photo, and the result is returned in the reply for the terminal to pass on (W12 steps 2 and 3). | TC-API05-014-E01 (end-to-end), TC-API05-014-P01 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-014-C11 | contract | Proposed |
| TC-API05-014-C12 | contract | Proposed |
| TC-API05-014-C13 | contract | Proposed |
| TC-API05-014-C14 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-014-P02 | alternative flow | API | Terminal sends one photo: Tier 1 runs and the result is marked weaker. |
| TC-API05-014-P03 | alternative flow | API | Webhook chosen: the same result also arrives by webhook. |

### Journey W12 added by S22 (TC-API05-014-E02)

Case TC-API05-014-E02 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 4 steps | Proposed

**Journey W12 - Pass the result to ABC's attendance system.** Trigger: FDAPI returns a matched result (W6 or W7). Precondition: ABC's terminal and attendance system are connected (OI-002). Outcome: ABC's attendance system records the entry.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Biometric terminal (A5) | Reads the employee ID and time from the reply (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | ABC attendance system | Records entry, shift and late mark in its own system (optional) | - |  |
| 3 | Biometric terminal (A5) | Terminal opens the gate (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: No match - the terminal shows the reason and records nothing.

{blue}Negative steps (suggested, role by role): a revoked key, a key of tenant DMO02 on ABC01 data and a missing key: each refused with the standard error.{/blue}

Data: DS-01, DS-04, DS-05, DS-06 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Journey IBW3 added by S22 (TC-API05-014-E03)

Case TC-API05-014-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey IBW3 - An employee joins through the API, enters with card and face, and leaves.** Trigger: A new employee joins. Precondition: The customer's HR application calls the enrollment API; the door terminal reads cards (OI-002). Outcome: The employee is registered, verified at the door and later deleted.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Customer HR application (A5) | Enrolls the employee through the API (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | a key of tenant ABC01 from DS-04 (device or integration caller) | Taps the card at the sensitive door (person acts) | Runs journey W7 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | the FDAPI platform | Verifies the face against that employee (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 4 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Deletes the data when the employee leaves (person acts) | Runs journey W9 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 5 | Tenant Admin | Employee can no longer be recognised (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The photo is refused - the application asks for another (W5).

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-04, DS-05 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-API05-015 - Contract conformance test pack

Type INT | workflow W12 (Terminal passes the result to attendance) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API05-015-01 (AC-API-05-01) | Given the endpoint list of FR-031.1, when the OpenAPI description is read, then each listed method and path is present under `/v1` and answers with the standard reply shape. | TC-API05-015-E01 (end-to-end), TC-API05-015-P01 (API) | Proposed |
| SC-API05-015-02 (AC-API-05-02) | Given a valid `X-API-Key: <key_id>.<secret>`, when a listed call is made, then the tenant and the scope (`device` or `admin`) come from the key and the call is processed for that tenant only. | TC-API05-015-E02 (end-to-end), TC-API05-015-P02 (API) | Proposed |
| SC-API05-015-03 (AC-API-05-06) | Given a refused check, when the reply is read, then `error.code` is one of the fixed codes of Annex D.5 (the FR-031.3 list plus the spoof codes of FR-017 to FR-019), with `message` and `hint`, and the code text is the same in every release. | TC-API05-015-E03 (end-to-end), TC-API05-015-P03 (API) | Proposed |
| SC-API05-015-04 (AC-API-05-07) | Given a completed check that does not match, when the reply is read, then it is HTTP 200 with `matched` false: a non-match is a normal result, not an error. | TC-API05-015-E04 (end-to-end), TC-API05-015-P04 (API) | Proposed |
| SC-API05-015-05 (AC-API-05-08) | Given a key that is wrong, a body over the size cap, or a key over its limit, when the call is made, then the reply is 401, 413 or 429 (with `Retry-After`) and a fixed code from the list. | TC-API05-015-E05 (end-to-end), TC-API05-015-P05 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API05-015-C01 | contract | Proposed |
| TC-API05-015-C02 | contract | Proposed |
| TC-API05-015-C03 | contract | Proposed |
| TC-API05-015-C04 | contract | Proposed |
| TC-API05-015-C05 | contract | Proposed |
| TC-API05-015-C06 | contract | Proposed |
| TC-API05-015-C07 | contract | Proposed |
| TC-API05-015-C08 | contract | Proposed |
| TC-API05-015-C09 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API05-015-P06 | alternative flow | API | A route without a guard and not on the public list fails the pack. |

### Security cases added by S23 (letter S, with the @owasp tag)

#### Abuse cases for the routes of this epic

Routes: C-API05-03 POST /v1/faces/{verify|identify|liveness|enroll}; C-API05-07 POST /v1/api-keys; C-API05-08 GET /v1/telemetry/logs; C-API05-09 GET /openapi.json; C-API05-10 GET /docs; C-API05-11 POST /v1/faces/{verify|identify}; C-API05-13 PUT /admin/v1/webhook; C-API05-14 GET /admin/v1/webhook-deliveries

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-API05-015-S01 | No credential | no key, an unknown key, a revoked key, or only a console cookie -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-API05-015-S02 | Wrong role or scope | a key without the scope of the route (the scope list of the route decides) -> 403 and nothing is changed (A01). |
| TC-API05-015-S03 | Wrong company | a key of tenant DMO02 calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-API05-015-S04 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-API05-015-S05 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-API05-015-S06 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-API05-015-S07 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Any call with no key, a wrong key or a revoked key gets 401, does no work and is logged | AC-SEC-API-05-01 | TC-API05-002-S01 | `@owasp A01 AC-SEC-API-05-01  (Any call with no key, a wrong key or a revoked key)` |
| A01 | The tenant comes from the key only; another tenant's record gives NOT_FOUND | AC-SEC-API-05-02 | TC-API05-002-S02 | `@owasp A01 AC-SEC-API-05-02  (The tenant comes from the key only; another tenant)` |
| A01 | A device-scope key cannot call the key-management routes (403 and a log entry) | AC-SEC-API-05-03 | TC-API05-007-S01 | `@owasp A01 AC-SEC-API-05-03  (A device-scope key cannot call the key-management )` |
| A01 | Test and live data never mix: each is NOT_FOUND to the other kind of key | AC-SEC-API-05-14 | TC-API05-008-S01 | `@owasp A01 AC-SEC-API-05-14  (Test and live data never mix: each is NOT_FOUND to)` |
| A02 | Key secret stored as a hash and shown once; a revoked key is refused at once | AC-SEC-API-05-04 | TC-API05-002-S03 | `@owasp A02 AC-SEC-API-05-04  (Key secret stored as a hash and shown once; a revo)` |
| A02 | Plain HTTP is refused; replies that carry a key secret are marked not to be stored | AC-SEC-API-05-10 | TC-API05-005-S02 | `@owasp A02 AC-SEC-API-05-10  (Plain HTTP is refused; replies that carry a key se)` |
| A02 | No image, template, key secret, password or token in any reply or log line | AC-SEC-API-05-11 | TC-API05-001-S02 | `@owasp A02 AC-SEC-API-05-11  (No image, template, key secret, password or token )` |
| A02 | The webhook secret is stored encrypted and never returned or logged | AC-SEC-API-05-15 | TC-API05-013-S01 | `@owasp A02 AC-SEC-API-05-15  (The webhook secret is stored encrypted and never r)` |
| A03 | Caller-supplied X-Request-Id and Idempotency-Key with line breaks, over the length or unsafe are replaced or refused | AC-SEC-API-05-18 | TC-API05-004-S03 | `@owasp A03 AC-SEC-API-05-18  (Caller-supplied X-Request-Id and Idempotency-Key w)` |
| A03 | Wrong type, length, format or range, or an image of the wrong type by content, gives 400 naming the field | AC-SEC-API-05-07 | TC-API05-004-S02 | `@owasp A03 AC-SEC-API-05-07  (Wrong type, length, format or range, or an image o)` |
| A03 | An image over the longest-side cap is refused before it is read whole | AC-SEC-API-05-06 | TC-API05-004-S01 | `@owasp A03 AC-SEC-API-05-06  (An image over the longest-side cap is refused befo)` |
| A04 | A body over 50 MB after decompression is stopped while it is read | AC-SEC-API-05-06 | TC-API05-004-S01 | `@owasp A04 AC-SEC-API-05-06  (A body over 50 MB after decompression is stopped w)` |
| A04 | A key above its per-minute limit gets 429 with Retry-After and the rate headers | AC-SEC-API-05-05 | TC-API05-005-S01 | `@owasp A04 AC-SEC-API-05-05  (A key above its per-minute limit gets 429 with Ret)` |
| A04 | If the key cache and the database both fail, the call is refused (503), never allowed | AC-SEC-API-05-13 | TC-API05-002-S05 | `@owasp A04 AC-SEC-API-05-13  (If the key cache and the database both fail, the c)` |
| A05 | A failure of any kind, or an unknown route, gets the standard failure body with no stack, query, path or library names | AC-SEC-API-05-09 | TC-API05-001-S01 | `@owasp A05 AC-SEC-API-05-09  (A failure of any kind, or an unknown route, gets t)` |
| A05 | In production `/docs` and the OpenAPI description are off or behind a key; no debug route | AC-SEC-API-05-16 | TC-API05-010-S01 | `@owasp A05 AC-SEC-API-05-16  (In production `/docs` and the OpenAPI description )` |
| A06 | Reference-page libraries come from the lock file and the dependency audit stops the build on critical and high findings | AC-SEC-API-05-17 | TC-API05-009-S01 | `@owasp A06 AC-SEC-API-05-17  (Reference-page libraries come from the lock file a)` |
| A07 | Key header sign-in; revoke clears the cache so a revoked key is refused within 60 seconds | AC-SEC-API-05-04 | TC-API05-002-S03 | `@owasp A07 AC-SEC-API-05-04  (Key header sign-in; revoke clears the cache so a r)` |
| A08 | A webhook message is signed (HMAC-SHA256 with timestamp) and holds no photo or template | AC-SEC-API-05-15 | TC-API05-013-S01 | `@owasp A08 AC-SEC-API-05-15  (A webhook message is signed (HMAC-SHA256 with time)` |
| A09 | Every call (accepted or refused) leaves an entry: request id, tenant, key id (not the secret), route, outcome, time | AC-SEC-API-05-12 | TC-API05-002-S04 | `@owasp A09 AC-SEC-API-05-12  (Every call (accepted or refused) leaves an entry: )` |
| A09 | Sensitive fields are masked in replies and logs | AC-SEC-API-05-11 | TC-API05-001-S02 | `@owasp A09 AC-SEC-API-05-11  (Sensitive fields are masked in replies and logs)` |
| A10 | An image given as a link, including an internal address, is refused and no connection is opened | AC-SEC-API-05-08 | TC-API05-003-S01 | `@owasp A10 AC-SEC-API-05-08  (An image given as a link, including an internal ad)` |
| A10 | A webhook address must be https, chosen by the Tenant Admin, and not internal; delivery has timeout, retry and breaker | AC-SEC-API-05-15 | TC-API05-013-S01 | `@owasp A10 AC-SEC-API-05-15  (A webhook address must be https, chosen by the Ten)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

