# Test cases - EPIC-API-02 User Stories · EPIC-API-02 Recognition API (verify, identify, decision) (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 17 |
| Acceptance criteria | 49 |
| Criteria with at least one proposed case | 49 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 80 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 8 |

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

## US-API02-002 - Integrator developer gets presence and live-person checks before any comparison

Type BE | workflow W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-002-01 (AC-API-02-04) | Given a burst of photos, one photo, or one photo plus an infrared image, when it is sent, then the same call handles all three and the reply states which live-person tier ran. | TC-API02-002-J01 (unit), TC-API02-002-P01 (API) | Proposed |
| AC-US-API02-002-02 (AC-API-02-05) | Given the tenant policy has the presence checks (FR-021) and live-person checks (M005) on, when a verification is sent, then both run before any comparison; if either refuses, the reply is rejected with its reason code and the employee's face is not compared. | TC-API02-002-J02 (unit), TC-API02-002-P02 (API) | Proposed |
| AC-US-API02-002-03 (AC-API-02-06) | Given the tenant policy switches the presence check or the live-person check off, when a verification is sent, then the reply states that the check was not run. | TC-API02-002-J03 (unit), TC-API02-002-P03 (API) | Proposed |
| AC-US-API02-002-04 (AC-SEC-API-02-17) | Given the tenant policy turns the presence or live-person check off, when the policy value is changed, then the change is an audited administrator action (who, when, old and new value) and every reply made while it is off states the check was not run; a key cannot switch a check off by itself. | TC-API02-002-S01 (security) | Proposed |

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

## US-API02-004 - Integrator developer gets a fast search that stays inside the tenant and group

Type BE | workflow W6 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-004-01 (AC-API-02-10) | Given a tenant with 100,000 or more faces, when identifications are timed on the reference server, then the vector-index search stage is under 5 ms and recall is at or above 99 percent compared with an exact scan (target, to be validated on the Annex E runs). | TC-API02-004-J01 (unit), TC-API02-004-P01 (API) | Proposed |
| AC-US-API02-004-02 (AC-SEC-API-02-20) | Given the search is run for a tenant, when a defect leaves out the tenant filter, then the row-level security of the database still returns only that tenant's faces (tested with two tenants and with an identical embedding in each). | TC-API02-004-S01 (security) | Proposed |

## US-API02-005 - Integrator developer is sure a deactivated employee is never recognised

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-005-01 (AC-API-02-13) | Given a deactivated employee (FR-013.3), when an identification or verification is made, then that employee is not recognised. | TC-API02-005-J01 (unit), TC-API02-005-P01 (API) | Proposed |

## US-API02-006 - Integrator developer gets the decision in the same call, with the threshold named

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-006-01 (AC-API-02-14) | Given a check that completes, when the reply is sent, then the decision (matched, not matched, or refused with a reason code) is in that same reply; the terminal does not wait for a later message or poll. | TC-API02-006-J01 (unit), TC-API02-006-P01 (API) | Proposed |
| AC-US-API02-006-02 (AC-API-02-15) | Given a full check of 3 photos on the reference server, when it is timed, then the server time is about 145 to 180 ms on CPU and 20 to 30 ms on a GPU, and p95 is under 250 ms (targets, to be validated on ABC's site; the wait shown to the person is Q-007). | TC-API02-006-J02 (unit), TC-API02-006-P02 (API) | Proposed |
| AC-US-API02-006-03 (AC-API-02-19) | Given no threshold in the request, when a decision is made, then the site's match threshold applies (default 0.42, cosine similarity, higher is stricter) and the reply names the threshold used. | TC-API02-006-J03 (unit), TC-API02-006-P03 (API) | Proposed |
| AC-US-API02-006-04 (AC-SEC-API-02-14) | Given a request that carries its own threshold, when the value is below the lowest the platform allows for the tenant (FR-009.1), then it is refused or raised to the limit, the reply names the threshold used, and the use is logged; a caller cannot make matching looser than the tenant policy. | TC-API02-006-S01 (security) | Proposed |

## US-API02-007 - Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-007-01 (AC-API-02-16) | Given any reply, when it is received, then it carries the request ID (header X-Request-Id and field request_id; the caller's own ID is kept if sent), the processing time and the rate-limit headers X-RateLimit-Limit and X-RateLimit-Remaining. | TC-API02-007-J01 (unit), TC-API02-007-P01 (API) | Proposed |
| AC-US-API02-007-02 (AC-API-02-17) | Given a refused check (presence, live-person, challenge, key or limit), when the reply is made, then it carries a reason code from the rejection-code list (FR-031) and a message; there is no silent failure and no bare 500. | TC-API02-007-J02 (unit), TC-API02-007-P02 (API) | Proposed |

## US-API02-008 - Tenant Admin sees every check in the log and the count, whatever the result

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-008-01 (AC-API-02-18) | Given each result (matched, not matched, refused), when the call ends, then one check-log row and one usage count are written; the status codes are 200 for a completed check, 400 bad request, 401 or 403 credentials or scope, 422 refused check, 429 rate limit, 503 dependency down. | TC-API02-008-J01 (unit), TC-API02-008-P01 (API) | Proposed |
| AC-US-API02-008-02 (AC-SEC-API-02-10) | Given each verify or identify call is made, when it ends (accepted, refused or failed), then one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | TC-API02-008-S01 (security) | Proposed |

## US-API02-009 - Integrator developer is refused unless the key, scope and tenant are right

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-009-01 (AC-SEC-API-02-01) | Given a call to POST /v1/faces/verify or /v1/faces/identify with no key, an unknown key, a revoked key or only a console session cookie, when it is sent, then the server answers 401 UNAUTHORIZED with the standard failure body, no image is processed and no search is made, and writes a security-log entry; a key that is revoked is refused within 60 seconds and at once when the revoke call returns. | TC-API02-009-S01 (security) | Proposed |
| AC-US-API02-009-02 (AC-SEC-API-02-02) | Given a key whose scope does not allow this call (for example a key of another scope), when the call is made, then the server answers 403 FORBIDDEN, no image is processed and no search is made and the refusal is logged; the check is done on the route itself, not only by the caller's software. | TC-API02-009-S02 (security) | Proposed |
| AC-US-API02-009-03 (AC-SEC-API-02-03) | Given two tenants, when a key of tenant A sends POST /v1/faces/verify or /v1/faces/identify (including a tenant name, a group of tenant B or an ID that exists only in tenant B in the body), then the tenant is taken from the key only, only that tenant's faces are searched or compared, and nothing of tenant B is read, changed or described in the reply. | TC-API02-009-S03 (security) | Proposed |
| AC-US-API02-009-04 (AC-SEC-API-02-12) | Given repeated calls with wrong keys or a sudden jump in refusals from one key, when the stated threshold is passed, then the calls are limited, the reply does not say whether the key ID exists, and an alert goes to the operations list. | TC-API02-009-S04 (security) | Proposed |

## US-API02-010 - Integrator developer gets clean validation of every field and image

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-010-01 (AC-SEC-API-02-04) | Given a request with a field of the wrong type, length, format or range (external_user_id, group_id, frames, threshold, top_k outside 1 to 10, challenge_id), when it is sent, then the server answers 400 naming the field and no search is made; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | TC-API02-010-S01 (security) | Proposed |
| AC-US-API02-010-02 (AC-SEC-API-02-05) | Given an image that is not JPEG, PNG or WebP by its content, is damaged, is larger than 12 MB, or a request larger than 50 MB compressed, when it is sent, then damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | TC-API02-010-S02 (security) | Proposed |
| AC-US-API02-010-03 (AC-SEC-API-02-06) | Given a request that carries a web address where an image is expected, when it is sent, then it is refused with INVALID_IMAGE and the server makes no outside call to that address. | TC-API02-010-S03 (security) | Proposed |

## US-API02-011 - Integrator developer is limited by a per-minute rate and a monthly allowance

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-011-01 (AC-SEC-API-02-07) | Given a key that has used its requests per minute (default 600), when another call arrives in the same minute, then the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | TC-API02-011-S01 (security) | Proposed |

## US-API02-012 - Integrator developer gets safe replies, secure transport and failures that never allow a check

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-012-01 (AC-SEC-API-02-08) | Given any reply, error body, log line or trace of POST /v1/faces/verify or /v1/faces/identify, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API02-012-S01 (security) | Proposed |
| AC-US-API02-012-02 (AC-SEC-API-02-09) | Given a request made over plain HTTP, when it reaches the entry point, then it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | TC-API02-012-S02 (security) | Proposed |
| AC-US-API02-012-03 (AC-SEC-API-02-11) | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API02-012-S03 (security) | Proposed |

## US-API02-013 - Integrator developer cannot replay a captured request

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-013-01 (AC-SEC-API-02-19) | Given a captured valid request is sent again, when it carries a challenge that was already used or has expired, then it is refused with INVALID_OR_REPLAYED_CHALLENGE and no decision is returned (rules in EPIC-API-03). | TC-API02-013-S01 (security) | Proposed |

## US-API02-014 - Security reviewer sees the service refuse to start with a tampered model or a risky dependency

Type BE | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-014-01 (AC-SEC-API-02-13) | Given the service starts or a build is made, when a model file differs from its recorded checksum, or a dependency has a known critical or high finding with a fix, then the service does not become ready, or the build stops. | TC-API02-014-S01 (security) | Proposed |

## US-API02-015 - Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system

Type INT | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-015-01 (AC-API-02-14) | Given a completed check, when the reply is sent, then the decision is in that same reply and the terminal receives no later message and has to poll nothing. | TC-API02-015-E01 (end-to-end), TC-API02-015-P01 (API) | Proposed |
| AC-US-API02-015-02 (AC-API-02-20) | Given the terminal receives the result, when attendance is recorded, then FDAPI returns only the recognition result and attendance, shifts and late marks stay in ABC's system. | TC-API02-015-E02 (end-to-end), TC-API02-015-P02 (API) | Proposed |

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

## US-API02-017 - Test engineer measures speed, search time and accuracy of the two routes

Type INT | workflow W6, W7 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API02-017-01 (AC-API-02-10) | Given a tenant with 100,000 or more faces, when identifications are timed, then the search stage is under 5 ms and recall is at or above 99 percent compared with an exact scan. | TC-API02-017-E01 (end-to-end), TC-API02-017-P01 (API) | Proposed |
| AC-US-API02-017-02 (AC-API-02-15) | Given a full check of 3 photos on the reference server, when it is timed, then the server time is about 145 to 180 ms on CPU and 20 to 30 ms on a GPU and p95 is under 250 ms. | TC-API02-017-E02 (end-to-end), TC-API02-017-P02 (API) | Proposed |

