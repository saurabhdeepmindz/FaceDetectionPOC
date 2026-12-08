# Test cases - EPIC-API-04 EPIC-API-04 Presence gate - user stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 7 |
| Acceptance criteria | 33 |
| Criteria with at least one proposed case | 33 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 106 |
| of which not tied to one criterion | 12 |
| of which proposed validation cases | 5 |
| Functional cases added by S21: error and edge | 23 |
| Functional cases added by S21: contract | 0 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 3, abuse 7, sweep 0, status matrix 0 | 10 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API04-001 - Gate rules: face size, one foreground face, centre zone and head angles

Type BE | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-001-01 (AC-API-04-01) | Given a check request whose largest face is smaller than the minimum face height (18% of the frame height, at least 80 pixels), when the check is sent, then the reply is refused with `ROAMING_TOO_FAR` and the hint 'step closer'; no match is attempted and no template is read. | TC-API04-001-J01 (unit), TC-API04-001-P01 (API) | Proposed |
| SC-API04-001-02 (AC-API-04-02) | Given a frame with several faces where the largest is at least 1.8 times the area of the next, when the check is sent, then the check runs for the largest face only; the smaller faces are ignored and their number is returned as `background_faces_ignored`. | TC-API04-001-J02 (unit), TC-API04-001-P02 (API) | Proposed |
| SC-API04-001-03 (AC-API-04-03) | Given a frame with two faces where the largest is less than 1.8 times the next, when the check is sent, then the reply is refused with `MULTIPLE_FOREGROUND_FACES` and the hint 'approach one at a time'. | TC-API04-001-J03 (unit), TC-API04-001-P03 (API) | Proposed |
| SC-API04-001-04 (AC-API-04-04) | Given a face whose centre lies outside 32% of the frame centre, when the check is sent, then the reply is refused with `FACE_OFF_CENTER`. | TC-API04-001-J04 (unit), TC-API04-001-P04 (API) | Proposed |
| SC-API04-001-05 (AC-API-04-05) | Given a face turned or tilted beyond 22 degrees (yaw, pitch) or 20 degrees (roll), when the check is sent, then the reply is refused with the head-pose code (`HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY` or `HEAD_TILTED_ROLL`) and the hint 'look at the camera'. | TC-API04-001-J05 (unit), TC-API04-001-P05 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-001-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API04-001-V01 | frame faces: at least one face with confidence 0.72 -> `NO_FACE` | Proposed |
| TC-API04-001-V02 | face height: at least 18% (20% enrolment) and 80 pixels -> `ROAMING_TOO_FAR` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-001-P06 | alternative flow | API | No face found: `NO_FACE` before the gate rules. |
| TC-API04-001-P07 | alternative flow | API | Two faces with ratio just under 1.8: `MULTIPLE_FOREGROUND_FACES`; just over 1.8: the smaller is ignored. |
| TC-API04-001-P08 | alternative flow | API | Face at the edge and too small: the first rule that fires decides; the order inside the gate is an LLD choice. |
| TC-API04-001-P09 | alternative flow | API | Enrolment mode: the 20% minimum applies. |

## US-API04-002 - Gate refusal reply, hand-on to the live-person step, fail closed and audit row

Type BE | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-002-01 (AC-API-04-06) | Given any refusal by the gate, when the reply is read, then it uses the standard reply shape (`outcome` = rejected, `error.code`, `error.message`, `error.hint`) with HTTP 422 and carries the gate figures in `data`; no stack or internal detail. | TC-API04-002-J01 (unit), TC-API04-002-P01 (API) | Proposed |
| SC-API04-002-02 (AC-API-04-07) | Given a frame that passes all gate rules, when the check is sent, then the check goes on to the live-person step; the gate never decides a match or a spoof itself. | TC-API04-002-J02 (unit), TC-API04-002-P02 (API) | Proposed |
| SC-API04-002-03 (AC-SEC-API-04-08) | Given the detector or pose model fails, or a model file does not match its stored checksum, when a check is sent, then the check is refused with 503 `SERVICE_UNAVAILABLE`; it never passes the gate by default. | TC-API04-002-S01 (security) | Proposed |
| SC-API04-002-04 (AC-SEC-API-04-09) | Given a check refused by the gate, when the check log is read, then a row exists with the request id, tenant, reason code, gate figures and time, and no image. | TC-API04-002-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-002-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-002-P03 | alternative flow | API | Detector or pose model fails or its stored checksum does not match: the check answers 503 `SERVICE_UNAVAILABLE`; it never passes by default. |
| TC-API04-002-P04 | alternative flow | API | Unknown internal error: standard failure body with no stack or detail. |
| TC-API04-002-P05 | named error | API | SERVICE_UNAVAILABLE: detector or pose model failed or checksum mismatch -> 503, check refused |
| TC-API04-002-P06 | named error | API | Gate code: a gate rule fired -> 422 with the standard body |

## US-API04-003 - Gate limits per group, with standard values when none are set

Type BE | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-003-01 (AC-API-04-08) | Given a tenant administrator has set a different minimum face height for one group, when a check for that group and a check for another group are sent with the same frame, then each check uses its own group's limit; the other group is unchanged. | TC-API04-003-J01 (unit), TC-API04-003-P01 (API) | Proposed |
| SC-API04-003-02 (AC-API-04-09) | Given no limit has been set for a group, when a check for that group is sent, then the standard limits of the service are used (18%, 32%, 22/22/20 degrees, 1.8 times). | TC-API04-003-J02 (unit), TC-API04-003-P02 (API) | Proposed |
| SC-API04-003-03 (AC-SEC-API-04-02) | Given a body or query that names another tenant or group of another tenant, when a gate check or inspect-frame is sent, then the tenant comes from the key only; the limits applied are those of the key's tenant and the foreign name is ignored or refused. | TC-API04-003-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-003-C03 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-003-P03 | alternative flow | API | Group not found for the tenant: `NOT_FOUND` handled by the call's epic. |
| TC-API04-003-P04 | alternative flow | API | A body or query naming another tenant's group: ignored or refused, the tenant comes from the key. |
| TC-API04-003-P05 | named error | API | NOT_FOUND: site or group not of the tenant -> 404 standard body |

## US-API04-004 - Protect gate-limit changes: platform range, roles and audit

Type BE | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-004-01 (AC-API-04-10) | Given a limit is set outside a range fixed by the platform, when the setting is saved, then it is refused with the standard error naming the field and the old value stays. | TC-API04-004-J01 (unit), TC-API04-004-P01 (API) | Proposed |
| SC-API04-004-02 (AC-SEC-API-04-03) | Given a terminal (device-scope) key, when it tries to change gate limits through the policy route, then the call is refused (403 `FORBIDDEN`) and logged; the limits are unchanged, whatever the screen shows. | TC-API04-004-S01 (security) | Proposed |
| SC-API04-004-03 (AC-SEC-API-04-04) | Given a Viewer (20002), Platform Support (10002) or any role other than Tenant Admin (20001), when it saves a gate limit directly on the API, then the call is refused and logged; Platform Super Admin (10001) may set limits only where EPIC-TEN-06 allows it. | TC-API04-004-S02 (security) | Proposed |
| SC-API04-004-04 (AC-SEC-API-04-10) | Given a limit saved for a group, when the audit log is read, then an entry shows who changed which limit from which value to which, and when. | TC-API04-004-S03 (security) | Proposed |
| SC-API04-004-05 (AC-SEC-API-04-11) | Given a gate limit set so wide that the gate no longer refuses anyone (for example a face height of 0%), when the setting is saved, then it is refused; the platform keeps a minimum range for every limit. | TC-API04-004-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-004-C04 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API04-004-V01 | each gate limit: inside the platform range -> 400 naming the field; old value stays | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-004-P02 | alternative flow | API | Device-scope key: 403 `FORBIDDEN`, logged; limits unchanged. |
| TC-API04-004-P03 | alternative flow | API | Viewer, Platform Support or other role: refused and logged Suggested: (Platform Super Admin may set limits only where EPIC-TEN-06 allows). |
| TC-API04-004-P04 | alternative flow | API | Session ended while the screen is open: 401, nothing saved. |
| TC-API04-004-P05 | alternative flow | API | A face height of 0% or a limit that stops refusing anyone: refused. |

## US-API04-005 - Inspect-frame guidance call

Type BE | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-005-01 (AC-API-04-11) | Given a terminal with a device key, when it posts one frame to `POST /v1/faces/inspect-frame` with `mode` verify or enroll, then the reply carries the gate figures and a hint to show the person, in about 15 ms for the call. | TC-API04-005-J01 (unit), TC-API04-005-P01 (API) | Proposed |
| SC-API04-005-02 (AC-API-04-12) | Given `mode` = enroll, when the frame is inspected, then the stricter enrolment minimum (20% of the frame height) is applied, as in the enrolment check. | TC-API04-005-J02 (unit), TC-API04-005-P02 (API) | Proposed |
| SC-API04-005-03 (AC-API-04-13) | Given an inspect-frame call, when it ends, then nothing about the call is written to the check log, and no image or template is kept. | TC-API04-005-J03 (unit), TC-API04-005-P03 (API) | Proposed |
| SC-API04-005-04 (AC-API-04-14) | Given an inspect-frame call, when it ends, then it is not counted as a check in the usage figures and does not use the monthly allowance. | TC-API04-005-J04 (unit), TC-API04-005-P04 (API) | Proposed |
| SC-API04-005-05 (AC-API-04-15) | Given the same frame is sent twice, with other frames in between, when the replies are compared, then the two replies are the same: FDAPI keeps no waiting time or earlier-frame state; the 0.6-second waiting rule is the terminal's. | TC-API04-005-J05 (unit), TC-API04-005-P05 (API) | Proposed |
| SC-API04-005-06 (AC-API-04-16) | Given a terminal that has sent only inspect-frame calls, when it has not sent a check, then no check, usage count or match is produced by FDAPI on its own. | TC-API04-005-J06 (unit), TC-API04-005-P06 (API) | Proposed |
| SC-API04-005-07 (AC-SEC-API-04-01) | Given a call to inspect-frame or a check with no key, a wrong key or a revoked key, when it is sent, then the server answers 401 with the standard error, does no image work and writes a security-log entry. | TC-API04-005-S01 (security) | Proposed |
| SC-API04-005-08 (AC-SEC-API-04-05) | Given an image that cannot be read, is not JPEG, PNG or WebP by content, is over the size cap, or a `mode` value not on the list, when inspect-frame or a check is sent, then it is refused with `INVALID_IMAGE` (400) or 413 and nothing is processed further. | TC-API04-005-S02 (security) | Proposed |
| SC-API04-005-09 (AC-SEC-API-04-06) | Given a key that has reached its per-minute limit, when inspect-frame or a check is sent, then the reply is 429 `RATE_LIMITED` with `Retry-After` and the rate-limit headers; the call is not processed. | TC-API04-005-S03 (security) | Proposed |
| SC-API04-005-10 (AC-SEC-API-04-07) | Given any gate or inspect-frame call, when the reply, the logs and the metrics are read, then no image, template or key appears; only codes, figures and the request id are kept. | TC-API04-005-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-005-C05 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API04-005-V01 | image: JPEG, PNG or WebP by content; under the size cap -> `INVALID_IMAGE` or 413 | Proposed |
| TC-API04-005-V02 | mode: `verify` or `enroll` -> `INVALID_IMAGE` 400 | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-005-P07 | alternative flow | API | Bad key: 401; unreadable image, wrong type or `mode`: 400 `INVALID_IMAGE`; body too large: 413; over the limit: 429 with `Retry-After`; model down: 503. |
| TC-API04-005-P08 | alternative flow | API | The same frame sent twice gives the same reply: no state is kept. |
| TC-API04-005-P09 | alternative flow | API | A terminal that only calls inspect-frame produces no check, usage count or match. |
| TC-API04-005-P10 | named error | API | UNAUTHORIZED: no, wrong or revoked key -> 401, security-log entry, no image work |
| TC-API04-005-P11 | named error | API | RATE_LIMITED: key over limit -> 429 with Retry-After and rate-limit headers |

## US-API04-006 - Terminal that cannot run the waiting rule still gets the full gate

Type INT | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-006-01 (AC-API-04-17) | Given a terminal that cannot run the waiting rule or show a guide (Q-002), when it sends checks without calling inspect-frame, then the check applies the full gate and refuses with the same codes, so the gate does not depend on the guide. | TC-API04-006-E01 (end-to-end), TC-API04-006-P01 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-006-C01 | contract | Proposed |
| TC-API04-006-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-006-P02 | alternative flow | API | Terminal supports the guide: the developer uses US-API04-005 with the 0.6-second rule on the terminal. |
| TC-API04-006-P03 | alternative flow | API | Terminal make and model still unknown: the fallback stays on. |

## US-API04-007 - Gate test pack and calibration run on ABC's pictures

Type INT | workflow W8 (Guide the person and trigger the check) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-007-01 (AC-API-04-01) | Given a check request whose largest face is smaller than the minimum face height (18% of the frame height, at least 80 pixels), when the check is sent, then the reply is refused with `ROAMING_TOO_FAR` and the hint 'step closer'; no match is attempted and no template is read. | TC-API04-007-E01 (end-to-end), TC-API04-007-P01 (API) | Proposed |
| SC-API04-007-02 (AC-API-04-02) | Given a frame with several faces where the largest is at least 1.8 times the area of the next, when the check is sent, then the check runs for the largest face only; the smaller faces are ignored and their number is returned as `background_faces_ignored`. | TC-API04-007-E02 (end-to-end), TC-API04-007-P02 (API) | Proposed |
| SC-API04-007-03 (AC-API-04-03) | Given a frame with two faces where the largest is less than 1.8 times the next, when the check is sent, then the reply is refused with `MULTIPLE_FOREGROUND_FACES` and the hint 'approach one at a time'. | TC-API04-007-E03 (end-to-end), TC-API04-007-P03 (API) | Proposed |
| SC-API04-007-04 (AC-API-04-04) | Given a face whose centre lies outside 32% of the frame centre, when the check is sent, then the reply is refused with `FACE_OFF_CENTER`. | TC-API04-007-E04 (end-to-end), TC-API04-007-P04 (API) | Proposed |
| SC-API04-007-05 (AC-API-04-05) | Given a face turned or tilted beyond 22 degrees (yaw, pitch) or 20 degrees (roll), when the check is sent, then the reply is refused with the head-pose code (`HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY` or `HEAD_TILTED_ROLL`) and the hint 'look at the camera'. | TC-API04-007-E05 (end-to-end), TC-API04-007-P05 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API04-007-C01 | contract | Proposed |
| TC-API04-007-C02 | contract | Proposed |
| TC-API04-007-C03 | contract | Proposed |
| TC-API04-007-C04 | contract | Proposed |
| TC-API04-007-C05 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API04-007-P06 | alternative flow | API | ABC pictures not yet supplied: the pack runs with the proof-of-concept pictures and says so. |

### Journey W8 added by S22 (TC-API04-007-E06)

Case TC-API04-007-E06 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey W8 - Guide the person and trigger the check (dwell).** Trigger: A person approaches the terminal. Precondition: Terminal can run the waiting rule (OI-002). Outcome: The full check (W6 or W7) is started only for a person who stays in position.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Biometric terminal (A5) | Sends a frame to the guidance call (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | the FDAPI platform | Returns position guidance in about 15 ms (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | Biometric terminal (A5) | Well placed for about 0.6 s? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 4; No: go to step 1 |
| 4 | Biometric terminal (A5) | Starts the full check (W6 or W7) (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | Biometric terminal (A5) | Full check fired (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The person only passes by - no full check is sent.

{blue}Negative steps (suggested, role by role): a revoked key, a key of tenant DMO02 on ABC01 data and a missing key: each refused with the standard error.{/blue}

Data: DS-01, DS-04, DS-05 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-API04-007-S01 | A05: N/A |  | `@owasp A05   (N/A)` |
| TC-API04-007-S02 | A06: N/A |  | `@owasp A06   (N/A)` |
| TC-API04-007-S03 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-API04-01 POST /v1/faces/{verify|identify|liveness|enroll}; C-API04-02 POST /v1/faces/{verify|identify|liveness|enroll}; C-API04-03 GET /admin/v1/sites/{id}/policy; C-API04-04 PUT /admin/v1/sites/{id}/policy; C-API04-05 POST /v1/faces/inspect-frame

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-API04-007-S04 | No credential | no key, an unknown key, a revoked key, or only a console cookie -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-API04-007-S05 | Wrong role or scope | a key without the scope of the route (the scope list of the route decides) -> 403 and nothing is changed (A01). |
| TC-API04-007-S06 | Wrong company | a key of tenant DMO02 calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-API04-007-S07 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-API04-007-S08 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-API04-007-S09 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-API04-007-S10 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | A call with no key, a wrong key or a revoked key is refused with 401 before any image work | AC-SEC-API-04-01 | TC-API04-005-S01 | `@owasp A01 AC-SEC-API-04-01  (A call with no key, a wrong key or a revoked key i)` |
| A01 | The tenant comes from the key only; a foreign tenant or group name is ignored | AC-SEC-API-04-02 | TC-API04-003-S01 | `@owasp A01 AC-SEC-API-04-02  (The tenant comes from the key only; a foreign tena)` |
| A01 | A device-scope key cannot change gate limits (403 and a log entry) | AC-SEC-API-04-03 | TC-API04-004-S01 | `@owasp A01 AC-SEC-API-04-03  (A device-scope key cannot change gate limits (403 )` |
| A01 | Only Tenant Admin (20001) may save a gate limit; Viewer and Platform Support are refused | AC-SEC-API-04-04 | TC-API04-004-S02 | `@owasp A01 AC-SEC-API-04-04  (Only Tenant Admin (20001) may save a gate limit; V)` |
| A02 | Reply and presenter carry only codes, figures and the request id; no image, template or key | AC-SEC-API-04-07 | TC-API04-005-S04 | `@owasp A02 AC-SEC-API-04-07  (Reply and presenter carry only codes, figures and )` |
| A03 | Image checked by content and size, `mode` checked against the list; refused with INVALID_IMAGE or 413 | AC-SEC-API-04-05 | TC-API04-005-S02 | `@owasp A03 AC-SEC-API-04-05  (Image checked by content and size, `mode` checked )` |
| A04 | Per-key rate limit with its own bucket for inspect-frame; 429 with Retry-After | AC-SEC-API-04-06 | TC-API04-005-S03 | `@owasp A04 AC-SEC-API-04-06  (Per-key rate limit with its own bucket for inspect)` |
| A04 | Model failure or checksum mismatch refuses the check with 503; never a pass by default | AC-SEC-API-04-08 | TC-API04-002-S01 | `@owasp A04 AC-SEC-API-04-08  (Model failure or checksum mismatch refuses the che)` |
| A04 | A gate limit outside the platform range is refused with the field named; the old value stays | AC-SEC-API-04-11 | TC-API04-004-S04 | `@owasp A04 AC-SEC-API-04-11  (A gate limit outside the platform range is refused)` |
| A05 | N/A |  | TC-API04-007-S01 | `@owasp A05   (N/A)` |
| A06 | N/A |  | TC-API04-007-S02 | `@owasp A06   (N/A)` |
| A07 | Key sign-in on inspect-frame and every check (key header, hashed key, revoke within 60 s) | AC-SEC-API-04-01 | TC-API04-005-S01 | `@owasp A07 AC-SEC-API-04-01  (Key sign-in on inspect-frame and every check (key )` |
| A08 | Model files are checked against their stored checksum on load; a mismatch fails closed | AC-SEC-API-04-08 | TC-API04-002-S01 | `@owasp A08 AC-SEC-API-04-08  (Model files are checked against their stored check)` |
| A09 | Every refused check writes a row with request id, tenant, code, figures and time; no image | AC-SEC-API-04-09 | TC-API04-002-S02 | `@owasp A09 AC-SEC-API-04-09  (Every refused check writes a row with request id, )` |
| A09 | Logs and metrics keep no image, template or key; inspect-frame is not logged | AC-SEC-API-04-07 | TC-API04-005-S04 | `@owasp A09 AC-SEC-API-04-07  (Logs and metrics keep no image, template or key; i)` |
| A09 | A saved limit leaves an audit entry: who, which limit, from which value to which, when | AC-SEC-API-04-10 | TC-API04-004-S03 | `@owasp A09 AC-SEC-API-04-10  (A saved limit leaves an audit entry: who, which li)` |
| A10 | N/A |  | TC-API04-007-S03 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

