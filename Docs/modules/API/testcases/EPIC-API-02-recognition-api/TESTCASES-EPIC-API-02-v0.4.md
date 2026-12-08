# Test cases - EPIC-API-02 User Stories · EPIC-API-02 Recognition API (verify, identify, decision) (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 17 |
| Acceptance criteria | 49 |
| Criteria with at least one proposed case | 49 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 135 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 8 |
| Functional cases added by S21: error and edge | 43 |
| Functional cases added by S21: contract | 2 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 3 |
| Security cases added by S23: control 0, abuse 7, sweep 0, status matrix 0 | 7 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API02-001 - Integrator developer verifies a person against one named employee

Type BE | workflow W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-001-01 (AC-API-02-01) | Given a valid key, an enrolled external_user_id, a group_id and live photos, when the caller posts to /v1/faces/verify, then the reply is HTTP 200 and decides matched or not matched for that one employee only; only that employee's stored face is compared. | TC-API02-001-J01 (unit), TC-API02-001-P01 (API) | Proposed |
| AC-US-API02-001-02 (AC-API-02-02) | Given an external_user_id that is not enrolled in the tenant (or is enrolled only in another tenant), when it is verified, then the reply is a refusal with USER_NOT_ENROLLED and no comparison is made. The HTTP status (404 or 422) is an open point. | TC-API02-001-J02 (unit), TC-API02-001-P02 (API) | Proposed |
| AC-US-API02-001-03 (AC-API-02-03) | Given a completed verification, when the reply is read, then it holds a clear yes or no (matched), the closeness score from 0.0 to 1.0, the threshold used, the live-person result and the stage timings. | TC-API02-001-J03 (unit), TC-API02-001-P03 (API) | Proposed |
| AC-US-API02-001-04 (AC-API-02-07) | Given a person whose face is not close enough to the named employee, when the check completes, then the reply is HTTP 200 with matched no and the score; a non-match is a normal result, not an error. | TC-API02-001-J04 (unit), TC-API02-001-P04 (API) | Proposed |
| AC-US-API02-001-05 (AC-SEC-API-02-16) | Given an ID that exists only in tenant B, when tenant A verifies it, then the reply is identical to the reply for an ID that exists nowhere (USER_NOT_ENROLLED), so a key cannot probe other tenants' staff lists. | TC-API02-001-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API02-001-V01 | external_user_id: required, plain text -> 400 naming the field | Proposed |
| TC-API02-001-V02 | group_id: required, a group of the tenant -> 400 naming the field | Proposed |
| TC-API02-001-V03 | frames / image: 2 to 5 photos, or one; JPEG, PNG or WebP; 12 MB each -> 400, INVALID_IMAGE or 413 | Proposed |
| TC-API02-001-V04 | threshold: number 0.0 to 1.0 -> 400 naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-001-P05 | alternative flow | API | The employee is not enrolled in the tenant, or only in another tenant: USER_NOT_ENROLLED and no comparison; the reply is the same as for an ID that exists nowhere. |
| TC-API02-001-P06 | alternative flow | API | The person is not close enough: HTTP 200 with matched no and the score; a non-match is a normal result, not an error. |
| TC-API02-001-P07 | alternative flow | API | A refusal before the comparison (presence, live person, challenge) ends the call with its reason code (US-API02-002, US-API02-007). |
| TC-API02-001-P08 | alternative flow | API | The HTTP status of USER_NOT_ENROLLED (404 or 422) is an open decision (Appendix B item 4). |
| TC-API02-001-P09 | named error | API | UserNotEnrolledException: No such employee in the tenant -> USER_NOT_ENROLLED, no comparison, identical for tenant B IDs |
| TC-API02-001-P10 | named error | API | CheckRefusedException: Presence, live person or challenge refuses -> 422 with the reason code |
| TC-API02-001-C01 | contract | contract | C-API02-01: request and response shape (fields, types, status codes); extra fields refused |

## US-API02-002 - Integrator developer gets presence and live-person checks before any comparison

Type BE | workflow W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-002-01 (AC-API-02-04) | Given a burst of photos, one photo, or one photo plus an infrared image, when it is sent, then the same call handles all three and the reply states which live-person tier ran. | TC-API02-002-J01 (unit), TC-API02-002-P01 (API) | Proposed |
| AC-US-API02-002-02 (AC-API-02-05) | Given the tenant policy has the presence checks (FR-021) and live-person checks (M005) on, when a verification is sent, then both run before any comparison; if either refuses, the reply is rejected with its reason code and the employee's face is not compared. | TC-API02-002-J02 (unit), TC-API02-002-P02 (API) | Proposed |
| AC-US-API02-002-03 (AC-API-02-06) | Given the tenant policy switches the presence check or the live-person check off, when a verification is sent, then the reply states that the check was not run. | TC-API02-002-J03 (unit), TC-API02-002-P03 (API) | Proposed |
| AC-US-API02-002-04 (AC-SEC-API-02-17) | Given the tenant policy turns the presence or live-person check off, when the policy value is changed, then the change is an audited administrator action (who, when, old and new value) and every reply made while it is off states the check was not run; a key cannot switch a check off by itself. | TC-API02-002-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-002-P04 | alternative flow | API | The tenant policy has switched the presence or live-person check off: the reply states that the check was not run. |
| TC-API02-002-P05 | alternative flow | API | A key cannot switch a check off by itself; only the tenant policy can, as an audited administrator action. |
| TC-API02-002-P06 | alternative flow | API | The terminal cannot send 3 photos: the single-photo tier runs and is marked weaker (OI-002). |
| TC-API02-002-P07 | alternative flow | API | Frames with fewer than 2 or more than 5 photos: 400. |
| TC-API02-002-P08 | named error | API | CheckRefusedException: Presence gate or live-person check refuses -> 422 rejected with the code, message and hint; no comparison |

## US-API02-003 - Integrator developer identifies a person in one group

Type BE | workflow W6 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-003-01 (AC-API-02-08) | Given a valid key, a group_id and live photos, when the caller posts to /v1/faces/identify, then the reply holds the matched user (when the best score reaches the threshold) and the ranked top candidates, each with its similarity; top_k is 1 to 10. | TC-API02-003-J01 (unit), TC-API02-003-P01 (API) | Proposed |
| AC-US-API02-003-02 (AC-API-02-09) | Given employees enrolled in other groups or other tenants, when an identification is made, then only the faces of the tenant behind the key and only the group named in the request are searched; a better score elsewhere is never returned. | TC-API02-003-J02 (unit), TC-API02-003-P02 (API) | Proposed |
| AC-US-API02-003-03 (AC-API-02-11) | Given an identification, when the reply is read, then it includes the live-person result, the presence results (including how many background faces were ignored) and the stage timings. | TC-API02-003-J03 (unit), TC-API02-003-P03 (API) | Proposed |
| AC-US-API02-003-04 (AC-API-02-12) | Given no stored face reaches the threshold, when the check completes, then the reply is HTTP 200 not matched with the best score, and the presence or live-person refusal paths are unchanged. | TC-API02-003-J04 (unit), TC-API02-003-P04 (API) | Proposed |
| AC-US-API02-003-05 (AC-SEC-API-02-15) | Given the reply of any identify or verify call, when it is read, then it names only employees of the caller's tenant and group, holds no face template and no vector, and the similarity is clamped to 0.0 to 1.0. | TC-API02-003-S01 (security) | Proposed |
| AC-US-API02-003-06 (AC-SEC-API-02-18) | Given a not-matched result, when the reply is read, then it shows the best score but does not name the closest other person to the terminal; the names of the ranked candidates are shown to a key only where the tenant policy allows (suggested: administrator-scope keys and the console log). | TC-API02-003-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API02-003-V01 | group_id: required, a group of the tenant -> 400 naming the field | Proposed |
| TC-API02-003-V02 | top_k: integer 1 to 10 -> 400 naming top_k | Proposed |
| TC-API02-003-V03 | frames / image: 2 to 5 photos, or one; JPEG, PNG or WebP; 12 MB each -> 400, INVALID_IMAGE or 413 | Proposed |
| TC-API02-003-V04 | threshold: number 0.0 to 1.0 -> 400 naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-003-P05 | alternative flow | API | No stored face reaches the threshold: HTTP 200 matched no with the best score. |
| TC-API02-003-P06 | alternative flow | API | Employees of other groups or other tenants with a better score are never returned. |
| TC-API02-003-P07 | alternative flow | API | Two people equally close to the camera: MULTIPLE_FOREGROUND_FACES from the presence gate (EPIC-API-04). |
| TC-API02-003-P08 | alternative flow | API | A non-match shows the best score but does not name the closest other person to a device key; candidate names go to administrator-scope keys and the console log (Appendix B item 6). |
| TC-API02-003-P09 | alternative flow | API | Group is required (suggested); a whole-tenant search is an open decision (Appendix B item 1). |
| TC-API02-003-P10 | named error | API | CheckRefusedException: Presence, live person or challenge refuses -> 422 with the reason code |
| TC-API02-003-C01 | contract | contract | C-API02-02: request and response shape (fields, types, status codes); extra fields refused |

## US-API02-004 - Integrator developer gets a fast search that stays inside the tenant and group

Type BE | workflow W6 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-004-01 (AC-API-02-10) | Given a tenant with 100,000 or more faces, when identifications are timed on the reference server, then the vector-index search stage is under 5 ms and recall is at or above 99 percent compared with an exact scan (target, to be validated on the Annex E runs). | TC-API02-004-J01 (unit), TC-API02-004-P01 (API) | Proposed |
| AC-US-API02-004-02 (AC-SEC-API-02-20) | Given the search is run for a tenant, when a defect leaves out the tenant filter, then the row-level security of the database still returns only that tenant's faces (tested with two tenants and with an identical embedding in each). | TC-API02-004-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-004-P02 | alternative flow | API | A defect that leaves out the tenant filter is stopped by row-level security: only that tenant's faces are returned (tested with two tenants and an identical embedding in each). |
| TC-API02-004-P03 | alternative flow | API | The index loses recall on small filtered groups: the iterative scan and the exact scan for small groups protect it. |
| TC-API02-004-P04 | named error | API | SearchUnavailableException: The database is down -> 503 SERVICE_UNAVAILABLE |

## US-API02-005 - Integrator developer is sure a deactivated employee is never recognised

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-005-01 (AC-API-02-13) | Given a deactivated employee (FR-013.3), when an identification or verification is made, then that employee is not recognised. | TC-API02-005-J01 (unit), TC-API02-005-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-005-P02 | alternative flow | API | The employee is activated again: recognised again. |

## US-API02-006 - Integrator developer gets the decision in the same call, with the threshold named

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-006-01 (AC-API-02-14) | Given a check that completes, when the reply is sent, then the decision (matched, not matched, or refused with a reason code) is in that same reply; the terminal does not wait for a later message or poll. | TC-API02-006-J01 (unit), TC-API02-006-P01 (API) | Proposed |
| AC-US-API02-006-02 (AC-API-02-15) | Given a full check of 3 photos on the reference server, when it is timed, then the server time is about 145 to 180 ms on CPU and 20 to 30 ms on a GPU, and p95 is under 250 ms (targets, to be validated on ABC's site; the wait shown to the person is Q-007). | TC-API02-006-J02 (unit), TC-API02-006-P02 (API) | Proposed |
| AC-US-API02-006-03 (AC-API-02-19) | Given no threshold in the request, when a decision is made, then the site's match threshold applies (default 0.42, cosine similarity, higher is stricter) and the reply names the threshold used. | TC-API02-006-J03 (unit), TC-API02-006-P03 (API) | Proposed |
| AC-US-API02-006-04 (AC-SEC-API-02-14) | Given a request that carries its own threshold, when the value is below the lowest the platform allows for the tenant (FR-009.1), then it is refused or raised to the limit, the reply names the threshold used, and the use is logged; a caller cannot make matching looser than the tenant policy. | TC-API02-006-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-006-P04 | alternative flow | API | A request threshold below the lowest value the platform allows for the tenant: refused or raised to the limit, the reply names the threshold used. |
| TC-API02-006-P05 | alternative flow | API | A score close to the threshold: the score is shown, no name is given on a non-match. |
| TC-API02-006-P06 | alternative flow | API | A full check of 3 photos takes about 145 to 180 ms on CPU and 20 to 30 ms on a GPU, p95 under 250 ms (targets, validated on ABC's site). |

## US-API02-007 - Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-007-01 (AC-API-02-16) | Given any reply, when it is received, then it carries the request ID (header X-Request-Id and field request_id; the caller's own ID is kept if sent), the processing time and the rate-limit headers X-RateLimit-Limit and X-RateLimit-Remaining. | TC-API02-007-J01 (unit), TC-API02-007-P01 (API) | Proposed |
| AC-US-API02-007-02 (AC-API-02-17) | Given a refused check (presence, live-person, challenge, key or limit), when the reply is made, then it carries a reason code from the rejection-code list (FR-031) and a message; there is no silent failure and no bare 500. | TC-API02-007-J02 (unit), TC-API02-007-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-007-P03 | alternative flow | API | An unexpected error is turned into SERVICE_UNAVAILABLE with the standard body. |
| TC-API02-007-P04 | alternative flow | API | Code names differ between the FRD, the HLD and Annex D (for example RATE_LIMIT_EXCEEDED and RATE_LIMITED); the build follows Annex D D.5 until one list is fixed (Appendix B item 5). |

## US-API02-008 - Tenant Admin sees every check in the log and the count, whatever the result

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-008-01 (AC-API-02-18) | Given each result (matched, not matched, refused), when the call ends, then one check-log row and one usage count are written; the status codes are 200 for a completed check, 400 bad request, 401 or 403 credentials or scope, 422 refused check, 429 rate limit, 503 dependency down. | TC-API02-008-J01 (unit), TC-API02-008-P01 (API) | Proposed |
| AC-US-API02-008-02 (AC-SEC-API-02-10) | Given each verify or identify call is made, when it ends (accepted, refused or failed), then one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | TC-API02-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-008-P02 | alternative flow | API | A refusal is logged as well as a success. |
| TC-API02-008-P03 | alternative flow | API | A refused check counts once like any processed check (Q-014 suggestion). |

## US-API02-009 - Integrator developer is refused unless the key, scope and tenant are right

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-009-01 (AC-SEC-API-02-01) | Given a call to POST /v1/faces/verify or /v1/faces/identify with no key, an unknown key, a revoked key or only a console session cookie, when it is sent, then the server answers 401 UNAUTHORIZED with the standard failure body, no image is processed and no search is made, and writes a security-log entry; a key that is revoked is refused within 60 seconds and at once when the revoke call returns. | TC-API02-009-S01 (security) | Proposed |
| AC-US-API02-009-02 (AC-SEC-API-02-02) | Given a key whose scope does not allow this call (for example a key of another scope), when the call is made, then the server answers 403 FORBIDDEN, no image is processed and no search is made and the refusal is logged; the check is done on the route itself, not only by the caller's software. | TC-API02-009-S02 (security) | Proposed |
| AC-US-API02-009-03 (AC-SEC-API-02-03) | Given two tenants, when a key of tenant A sends POST /v1/faces/verify or /v1/faces/identify (including a tenant name, a group of tenant B or an ID that exists only in tenant B in the body), then the tenant is taken from the key only, only that tenant's faces are searched or compared, and nothing of tenant B is read, changed or described in the reply. | TC-API02-009-S03 (security) | Proposed |
| AC-US-API02-009-04 (AC-SEC-API-02-12) | Given repeated calls with wrong keys or a sudden jump in refusals from one key, when the stated threshold is passed, then the calls are limited, the reply does not say whether the key ID exists, and an alert goes to the operations list. | TC-API02-009-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-009-P01 | alternative flow | API | A key revoked just now is refused within 60 seconds and at once when the revoke call returns. |
| TC-API02-009-P02 | alternative flow | API | The reply never says whether a key ID exists. |
| TC-API02-009-P03 | alternative flow | API | A suspended tenant is refused with TENANT_SUSPENDED. |

## US-API02-010 - Integrator developer gets clean validation of every field and image

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-010-01 (AC-SEC-API-02-04) | Given a request with a field of the wrong type, length, format or range (external_user_id, group_id, frames, threshold, top_k outside 1 to 10, challenge_id), when it is sent, then the server answers 400 naming the field and no search is made; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | TC-API02-010-S01 (security) | Proposed |
| AC-US-API02-010-02 (AC-SEC-API-02-05) | Given an image that is not JPEG, PNG or WebP by its content, is damaged, is larger than 12 MB, or a request larger than 50 MB compressed, when it is sent, then damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | TC-API02-010-S02 (security) | Proposed |
| AC-US-API02-010-03 (AC-SEC-API-02-06) | Given a request that carries a web address where an image is expected, when it is sent, then it is refused with INVALID_IMAGE and the server makes no outside call to that address. | TC-API02-010-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-010-P01 | alternative flow | API | Hostile text (quotes, comment marks, line breaks, script) in a text field is kept as plain text and changes no query and no log line. |
| TC-API02-010-P02 | alternative flow | API | gzip bodies are accepted up to 50 MB. |

## US-API02-011 - Integrator developer is limited by a per-minute rate and a monthly allowance

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-011-01 (AC-SEC-API-02-07) | Given a key that has used its requests per minute (default 600), when another call arrives in the same minute, then the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | TC-API02-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-011-P01 | alternative flow | API | Redis is down: the rate limit falls back to the in-process counter (DR-15); a burst whose challenge cannot be checked is refused (HLD 13.4). |

## US-API02-012 - Integrator developer gets safe replies, secure transport and failures that never allow a check

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-012-01 (AC-SEC-API-02-08) | Given any reply, error body, log line or trace of POST /v1/faces/verify or /v1/faces/identify, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API02-012-S01 (security) | Proposed |
| AC-US-API02-012-02 (AC-SEC-API-02-09) | Given a request made over plain HTTP, when it reaches the entry point, then it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | TC-API02-012-S02 (security) | Proposed |
| AC-US-API02-012-03 (AC-SEC-API-02-11) | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API02-012-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-012-P01 | alternative flow | API | Redis down: key lookups go to the database; limits and challenges fail closed for the burst tier. |
| TC-API02-012-P02 | alternative flow | API | The minimum TLS version is open (Appendix B item 17). |

## US-API02-013 - Integrator developer cannot replay a captured request

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-013-01 (AC-SEC-API-02-19) | Given a captured valid request is sent again, when it carries a challenge that was already used or has expired, then it is refused with INVALID_OR_REPLAYED_CHALLENGE and no decision is returned (rules in EPIC-API-03). | TC-API02-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-013-P01 | alternative flow | API | The challenge rules (45 seconds, single use) belong to EPIC-API-03. |

## US-API02-014 - Security reviewer sees the service refuse to start with a tampered model or a risky dependency

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-014-01 (AC-SEC-API-02-13) | Given the service starts or a build is made, when a model file differs from its recorded checksum, or a dependency has a known critical or high finding with a fix, then the service does not become ready, or the build stops. | TC-API02-014-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-014-P01 | alternative flow | API | A missing model file keeps the service not ready. |

## US-API02-015 - Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system

Type INT | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-015-01 (AC-API-02-14) | Given a completed check, when the reply is sent, then the decision is in that same reply and the terminal receives no later message and has to poll nothing. | TC-API02-015-E01 (end-to-end), TC-API02-015-P01 (API) | Proposed |
| AC-US-API02-015-02 (AC-API-02-20) | Given the terminal receives the result, when attendance is recorded, then FDAPI returns only the recognition result and attendance, shifts and late marks stay in ABC's system. | TC-API02-015-E02 (end-to-end), TC-API02-015-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-015-P03 | alternative flow | API | The terminal cannot send 3 photos: the single-photo tier runs and is marked weaker (OI-002). |
| TC-API02-015-P04 | alternative flow | API | No webhook is sent by FDAPI (Q-009 suggestion); a webhook would change the secure coding baseline. |
| TC-API02-015-P05 | alternative flow | API | FDAPI unreachable: the gate falls back to manual entry (assumed, Q-017). |

### Journey W6 added by S22 (TC-API02-015-E03)

Case TC-API02-015-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 13 steps | Proposed

**Journey W6 - Identify a person at the gate (one-to-many).** Trigger: A person stands at the terminal. Precondition: Employee is enrolled; terminal has an API key. Outcome: A decision is returned in the same call and recorded.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Biometric terminal (A5) | Waits about 0.6 s in position (W8), then sends 3 photos (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | Biometric terminal (A5) | Sends the identify call with the API key (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | the FDAPI platform | Checks the key, tenant and request limit (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 4 | the FDAPI platform | Presence gate passed (size, centre, facing)? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 5; No: go to step 9 |
| 5 | the FDAPI platform | Live person, not a photo or screen? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 6; No: go to step 10 |
| 6 | the FDAPI platform | Searches the group for the closest stored face (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 7 | the FDAPI platform | Close enough to a stored face? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 8; No: go to step 11 |
| 8 | the FDAPI platform | Returns the matched user, score and timings (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 9 | the FDAPI platform | Returns the presence reason (too far, off-centre, turned away) (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 10 | the FDAPI platform | Returns the spoof reason, for example static replay (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 11 | the FDAPI platform | Returns "not matched" with the score (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 12 | Biometric terminal (A5) | Shows the result; passes it to attendance (W12) (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: Presence refused - reply with the reason (too far, off-centre, turned away). / Live-person refused - reply with the spoof reason. / No close match - reply "not matched" with the score.

Check in the other module after the last step (dependency rows): reads M4 · M2; reads M3; writes T1 log · T2 usage; writes T1 · T2; writes T1 · T2; writes T1 · T2.

{blue}Negative steps (suggested, role by role): a revoked key, a key of tenant DMO02 on ABC01 data and a missing key: each refused with the standard error.{/blue}

Data: DS-01, DS-04, DS-05, DS-06 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Journey W7 added by S22 (TC-API02-015-E04)

Case TC-API02-015-E04 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 10 steps | Proposed

**Journey W7 - Verify a person against an employee ID (one-to-one).** Trigger: A person taps a card or enters an employee number. Precondition: Employee is enrolled. Outcome: Verified yes or no is returned and recorded.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Biometric terminal (A5) | Sends the verify call with photos and employee ID (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | the FDAPI platform | Checks the key, tenant and request limit (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | the FDAPI platform | Presence and live-person checks passed? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 4; No: go to step 7 |
| 4 | the FDAPI platform | Compares with that employee's stored face (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | the FDAPI platform | Close enough? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 6; No: go to step 8 |
| 6 | the FDAPI platform | Returns verified yes with the score (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 7 | the FDAPI platform | Returns the refusal reason (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 8 | the FDAPI platform | Returns verified no with the score (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 9 | Biometric terminal (A5) | Shows the result; passes it to attendance (W12) (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: Presence or live-person refused - reply with the reason.

Check in the other module after the last step (dependency rows): reads M4 · M2; reads M3; writes T1 · T2; writes T1 · T2; writes T1 · T2.

{blue}Negative steps (suggested, role by role): a revoked key, a key of tenant DMO02 on ABC01 data and a missing key: each refused with the standard error.{/blue}

Data: DS-01, DS-04, DS-05, DS-06 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Journey IBW2 added by S22 (TC-API02-015-E05)

Case TC-API02-015-E05 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey IBW2 - A shift start with a refusal and a dispute.** Trigger: Shift starts at 9 a.m. Precondition: Employees are enrolled; the terminal is connected. Outcome: Attendance recorded for the people matched; the dispute settled; strictness adjusted if needed.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Biometric terminal (A5) | Guides each person and waits for position (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | the FDAPI platform | Identifies each person (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | Biometric terminal (A5) | Passes each result to attendance (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 4 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Reviews refusals and disputes in the log (person acts) | Runs journey W10 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 5 | Tenant Admin | Adjusts match strictness if needed (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: A person is refused as turned away - they look at the camera and try again.

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-04, DS-05, DS-06 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-API02-016 - Security reviewer runs the key, tenant and search-boundary tests on verify and identify

Type INT | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-016-01 (AC-SEC-API-02-01) | Given no key, an unknown key, a revoked key or only a console cookie, when verify or identify is called, then 401 is returned, no image is processed and no search is made. | TC-API02-016-S01 (security) | Proposed |
| AC-US-API02-016-02 (AC-SEC-API-02-02) | Given a key of another scope, when either route is called, then 403 is returned and no image is processed. | TC-API02-016-S02 (security) | Proposed |
| AC-US-API02-016-03 (AC-SEC-API-02-03) | Given two tenants, when tenant A names a group or an ID of tenant B in the body, then only tenant A's faces are searched or compared and nothing of tenant B is described. | TC-API02-016-S03 (security) | Proposed |
| AC-US-API02-016-04 (AC-SEC-API-02-15) | Given any reply of verify or identify, when it is read, then it names only employees of the caller's tenant and group, holds no template and no vector, and the similarity is within 0.0 to 1.0. | TC-API02-016-S04 (security) | Proposed |
| AC-US-API02-016-05 (AC-SEC-API-02-16) | Given an ID that exists only in tenant B, when tenant A verifies it, then the reply is identical to the reply for an ID that exists nowhere. | TC-API02-016-S05 (security) | Proposed |
| AC-US-API02-016-06 (AC-SEC-API-02-20) | Given a search with the tenant filter left out by a defect, when run with two tenants and an identical embedding in each, then row-level security still returns only that tenant's faces. | TC-API02-016-S06 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-016-P01 | alternative flow | API | A failing test blocks the release. |

### Security cases added by S23 (letter S, with the @owasp tag)

#### Abuse cases for the routes of this epic

Routes: C-API02-01 POST /v1/faces/verify; C-API02-02 POST /v1/faces/identify

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-API02-016-S07 | No credential | no key, an unknown key, a revoked key, or only a console cookie -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-API02-016-S08 | Wrong role or scope | a key without the scope of the route (the scope list of the route decides) -> 403 and nothing is changed (A01). |
| TC-API02-016-S09 | Wrong company | a key of tenant DMO02 calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-API02-016-S10 | Forged id in the path | These routes carry no id in the path; the case then checks the ids and filters in the query and the body the same way (A01). |
| TC-API02-016-S11 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-API02-016-S12 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-API02-016-S13 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## US-API02-017 - Test engineer measures speed, search time and accuracy of the two routes

Type INT | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-017-01 (AC-API-02-10) | Given a tenant with 100,000 or more faces, when identifications are timed, then the search stage is under 5 ms and recall is at or above 99 percent compared with an exact scan. | TC-API02-017-E01 (end-to-end), TC-API02-017-P01 (API) | Proposed |
| AC-US-API02-017-02 (AC-API-02-15) | Given a full check of 3 photos on the reference server, when it is timed, then the server time is about 145 to 180 ms on CPU and 20 to 30 ms on a GPU and p95 is under 250 ms. | TC-API02-017-E02 (end-to-end), TC-API02-017-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API02-017-P03 | alternative flow | API | The figures are targets (OI-005) until validated on ABC's site; end-to-end wait at the gate is a query (Q-007). |

## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | No key, unknown key, revoked key or a console cookie is refused 401 with the same body; no image is processed and no search is made | AC-SEC-API-02-01 | TC-API02-009-S01, TC-API02-016-S01 | `@owasp A01 AC-SEC-API-02-01  (No key, unknown key, revoked key or a console cook)` |
| A01 | A key whose scope does not allow the route is refused 403 on the route itself | AC-SEC-API-02-02 | TC-API02-009-S02, TC-API02-016-S02 | `@owasp A01 AC-SEC-API-02-02  (A key whose scope does not allow the route is refu)` |
| A01 | The tenant comes from the key only; a tenant name or a foreign group in the body finds nothing | AC-SEC-API-02-03 | TC-API02-009-S03, TC-API02-016-S03 | `@owasp A01 AC-SEC-API-02-03  (The tenant comes from the key only; a tenant name )` |
| A01 | An ID that exists only in another tenant gets the same reply as an ID that exists nowhere (USER_NOT_ENROLLED) | AC-SEC-API-02-16 | TC-API02-001-S01, TC-API02-016-S05 | `@owasp A01 AC-SEC-API-02-16  (An ID that exists only in another tenant gets the )` |
| A01 | The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0 | AC-SEC-API-02-15 | TC-API02-003-S01, TC-API02-016-S04 | `@owasp A01 AC-SEC-API-02-15  (The reply names only employees of the caller's ten)` |
| A01 | Names of ranked candidates go only to administrator-scope keys; a device key sees the best score and the decision | AC-SEC-API-02-18 | TC-API02-003-S02 | `@owasp A01 AC-SEC-API-02-18  (Names of ranked candidates go only to administrato)` |
| A01 | The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten | AC-SEC-API-02-20 | TC-API02-004-S01, TC-API02-016-S06 | `@owasp A01 AC-SEC-API-02-20  (The search is filtered by tenant, group and active)` |
| A01 | A request threshold below the platform minimum is raised or refused; a caller cannot loosen matching | AC-SEC-API-02-14 | TC-API02-006-S01 | `@owasp A01 AC-SEC-API-02-14  (A request threshold below the platform minimum is )` |
| A02 | No template, vector, photo, key secret or token in a reply, error or log line; the presenter builds the reply from named fields only | AC-SEC-API-02-08 | TC-API02-012-S01 | `@owasp A02 AC-SEC-API-02-08  (No template, vector, photo, key secret or token in)` |
| A02 | Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport | AC-SEC-API-02-09 | TC-API02-012-S02 | `@owasp A02 AC-SEC-API-02-09  (Plain HTTP is refused or redirected before any ima)` |
| A02 | Similarity is clamped and no vector leaves the database or the server | AC-SEC-API-02-15 | TC-API02-003-S01, TC-API02-016-S04 | `@owasp A02 AC-SEC-API-02-15  (Similarity is clamped and no vector leaves the dat)` |
| A02 | The names of lookalike staff are not shown to a device key on a non-match | AC-SEC-API-02-18 | TC-API02-003-S02 | `@owasp A02 AC-SEC-API-02-18  (The names of lookalike staff are not shown to a de)` |
| A03 | Every field has type, length, format and range (top_k 1 to 10, threshold range); hostile text stays plain text; unknown fields are refused | AC-SEC-API-02-04 | TC-API02-010-S01 | `@owasp A03 AC-SEC-API-02-04  (Every field has type, length, format and range (to)` |
| A03 | An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise | AC-SEC-API-02-05 | TC-API02-010-S02 | `@owasp A03 AC-SEC-API-02-05  (An image is accepted only by content (JPEG, PNG, W)` |
| A04 | A request over 50 MB compressed is refused 413 before the body is read | AC-SEC-API-02-05 | TC-API02-010-S02 | `@owasp A04 AC-SEC-API-02-05  (A request over 50 MB compressed is refused 413 bef)` |
| A04 | 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done | AC-SEC-API-02-07 | TC-API02-011-S01 | `@owasp A04 AC-SEC-API-02-07  (600 requests a minute per key by default (429 with)` |
| A04 | Log row and usage count commit together; a failed multi-step write is undone completely | AC-SEC-API-02-11 | TC-API02-012-S03 | `@owasp A04 AC-SEC-API-02-11  (Log row and usage count commit together; a failed )` |
| A04 | A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned | AC-SEC-API-02-19 | TC-API02-013-S01 | `@owasp A04 AC-SEC-API-02-19  (A captured request replayed with a used or expired)` |
| A04 | No request field can switch a check off or loosen it; unknown fields are refused | AC-SEC-API-02-17 | TC-API02-002-S01 | `@owasp A04 AC-SEC-API-02-17  (No request field can switch a check off or loosen )` |
| A05 | One standard failure body; no stack, query, path or library name | AC-SEC-API-02-08 | TC-API02-012-S01 | `@owasp A05 AC-SEC-API-02-08  (One standard failure body; no stack, query, path o)` |
| A05 | An error inside the key, scope or cache check refuses or answers 503; it never allows the check | AC-SEC-API-02-11 | TC-API02-012-S03 | `@owasp A05 AC-SEC-API-02-11  (An error inside the key, scope or cache check refu)` |
| A06 | The build stops on a critical or high dependency finding that has a fix | AC-SEC-API-02-13 | TC-API02-014-S01 | `@owasp A06 AC-SEC-API-02-13  (The build stops on a critical or high dependency f)` |
| A07 | Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds | AC-SEC-API-02-12 | TC-API02-009-S04 | `@owasp A07 AC-SEC-API-02-12  (Repeated wrong keys are limited and alerted; the r)` |
| A07 | Key lookup compares a hash in constant time; unknown, revoked and malformed keys get one identical reply | AC-SEC-API-02-01 | TC-API02-009-S01, TC-API02-016-S01 | `@owasp A07 AC-SEC-API-02-01  (Key lookup compares a hash in constant time; unkno)` |
| A08 | Model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready | AC-SEC-API-02-13 | TC-API02-014-S01 | `@owasp A08 AC-SEC-API-02-13  (Model files are checked against their recorded che)` |
| A09 | One unchangeable log row per check, accepted, refused or failed, with no image or template | AC-SEC-API-02-10 | TC-API02-008-S01 | `@owasp A09 AC-SEC-API-02-10  (One unchangeable log row per check, accepted, refu)` |
| A09 | Refused keys and scopes go to the security log and to the alert counter | AC-SEC-API-02-12 | TC-API02-009-S04 | `@owasp A09 AC-SEC-API-02-12  (Refused keys and scopes go to the security log and)` |
| A09 | Every reply and log row made while a presence or live-person check is off says the check was not run; the policy change itself is an audited action of EPIC-TEN-06 | AC-SEC-API-02-17 | TC-API02-002-S01 | `@owasp A09 AC-SEC-API-02-17  (Every reply and log row made while a presence or l)` |
| A10 | A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address | AC-SEC-API-02-06 | TC-API02-010-S03 | `@owasp A10 AC-SEC-API-02-06  (A web address where an image is expected is refuse)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

