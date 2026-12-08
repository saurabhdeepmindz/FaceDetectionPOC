# Test cases - EPIC-API-01 User Stories · EPIC-API-01 Enrolment API (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 15 |
| Acceptance criteria | 49 |
| Criteria with at least one proposed case | 49 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 156 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 7 |
| Functional cases added by S21: error and edge | 66 |
| Functional cases added by S21: contract | 1 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 0, abuse 7, sweep 0, status matrix 0 | 7 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API01-001 - Integrator developer enrols an employee with one photo or a burst

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-001-01 (AC-API-01-01) | Given a valid key of the tenant and a request with external_user_id, full_name, group_id and one good photo (frames of 2 to 5, or image), when the caller posts to /v1/faces/enroll, then the reply is HTTP 200 with outcome enrolled and carries the template version, the quality figures and the live-person result, and the employee can then be verified and identified in that group. | TC-API01-001-J01 (unit), TC-API01-001-P01 (API) | Proposed |
| AC-US-API01-001-02 (AC-API-01-02) | Given optional custom details (metadata), when enrolment succeeds, then they are kept with the employee and are shown by the employee list (EPIC-TEN-02). | TC-API01-001-J02 (unit), TC-API01-001-P02 (API) | Proposed |
| AC-US-API01-001-03 (AC-API-01-03) | Given a burst of 2 to 5 photos, one single photo, or a photo with an infrared image (ir_image), when it is sent to the same call, then it is accepted and the reply states which live-person tier ran; a frames list with fewer than 2 or more than 5 photos is refused with 400 naming the field. | TC-API01-001-J03 (unit), TC-API01-001-P03 (API) | Proposed |
| AC-US-API01-001-04 (AC-SEC-API-01-04) | Given a request with a field of the wrong type, length, format or range (external_user_id, full_name, group_id, frames, metadata, challenge_id), when it is sent, then the server answers 400 naming the field and nothing is saved; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | TC-API01-001-S01 (security) | Proposed |
| AC-US-API01-001-05 (AC-SEC-API-01-06) | Given a request that carries a web address where an image is expected, when it is sent, then it is refused with INVALID_IMAGE and the server makes no outside call to that address. | TC-API01-001-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API01-001-V01 | external_user_id: required, plain text, Suggested: 1 to 64 characters -> 400 naming external_user_id | Proposed |
| TC-API01-001-V02 | full_name: required, plain text -> 400 naming full_name | Proposed |
| TC-API01-001-V03 | group_id: required, a group of the tenant -> 400 naming group_id | Proposed |
| TC-API01-001-V04 | frames / image: frames 2 to 5, or image alone; JPEG, PNG or WebP; at most 12 MB each -> 400 naming the field; INVALID_IMAGE; 413 | Proposed |
| TC-API01-001-V05 | challenge_id, metadata, require_liveness: types as in the contract -> 400 naming the field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-001-P04 | alternative flow | API | Fewer than 2 or more than 5 photos in frames: 400 naming the field; nothing is processed. |
| TC-API01-001-P05 | alternative flow | API | Both frames and image sent. |
| TC-API01-001-P06 | alternative flow | API | Frames wins (suggested, EPIC-API-03 Appendix B item 4). |
| TC-API01-001-P07 | alternative flow | API | A field of the wrong type, length or range: 400 naming the field; hostile text is kept as plain text. |
| TC-API01-001-P08 | alternative flow | API | A web address where an image is expected: refused as INVALID_IMAGE; the server makes no outside call (US-API01-007). |
| TC-API01-001-P09 | alternative flow | API | The employee ID already exists: the face is replaced (US-API01-005). |
| TC-API01-001-P10 | named error | API | BadRequest: A field is wrong or missing -> 400 with the field name |
| TC-API01-001-P11 | named error | API | PhotoRejected: The pipeline refuses the photo -> 422 with the reason code (US-API01-002, US-API01-003) |
| TC-API01-001-C01 | contract | contract | C-API01-01: request and response shape (fields, types, status codes); extra fields refused |

## US-API01-002 - Integrator developer gets a clear reason when a photo is not good enough

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-002-01 (AC-API-01-05) | Given a photo that is blurry, too dark, too bright, too small in the frame, off-centre or with the head turned or tilted beyond the limit, when it is enrolled, then the reply is HTTP 422 with outcome rejected and the matching code (TOO_BLURRY, TOO_DARK, TOO_BRIGHT, ROAMING_TOO_FAR, FACE_OFF_CENTER, HEAD_TURNED_AWAY, HEAD_TILTED_AWAY or HEAD_TILTED_ROLL), a message and a hint, and no employee or template is written. | TC-API01-002-J01 (unit), TC-API01-002-P01 (API) | Proposed |
| AC-US-API01-002-02 (AC-API-01-06) | Given a photo with no face, an unreadable image, or a second face whose area is 20 percent or more of the main face, when it is enrolled, then the reply is rejected with NO_FACE, INVALID_IMAGE or MULTIPLE_FACES and nothing is stored. | TC-API01-002-J02 (unit), TC-API01-002-P02 (API) | Proposed |
| AC-US-API01-002-03 (AC-API-01-08) | Given a photo that would pass a gate check at the gate, when the face is under 20 percent of the frame height or the sharpness is under 45, then it is refused at enrolment, because enrolment uses a stricter gate than a check (face height 20 percent instead of 18, sharpness 45 instead of 30). | TC-API01-002-J03 (unit), TC-API01-002-P03 (API) | Proposed |
| AC-US-API01-002-04 (AC-API-01-09) | Given any refusal, when the reply is made, then it carries a reason code from the rejection-code list (Annex D D.5), the person-facing message and the hint; there is never an empty or silent failure. | TC-API01-002-J04 (unit), TC-API01-002-P04 (API) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API01-002-V01 | Picture: face height >= 20 percent of the frame and >= 80 px; sharpness >= 45; brightness 38 to 225 -> 422 TOO_BLURRY, TOO_DARK, TOO_BRIGHT, ROAMING_TOO_FAR | Proposed |
| TC-API01-002-V02 | Face: one face; a second face under 20 percent of the main face; centred; head within limits -> 422 NO_FACE, MULTIPLE_FACES, FACE_OFF_CENTER, HEAD_TURNED_AWAY, HEAD_TILTED_AWAY, HEAD_TILTED_ROLL | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-002-P05 | alternative flow | API | No face or an unreadable image: NO_FACE or INVALID_IMAGE. |
| TC-API01-002-P06 | alternative flow | API | A second face whose area is 20 percent or more of the main face: MULTIPLE_FACES. |
| TC-API01-002-P07 | alternative flow | API | A photo that would pass a check at the gate (face 18 percent, sharpness 30) is refused at enrolment. |
| TC-API01-002-P08 | alternative flow | API | An employee already enrolled: a refused photo leaves the old face unchanged (US-API01-005). |
| TC-API01-002-P09 | alternative flow | API | Digital HR photos may be refused by the gate; the handling is an open decision (Appendix B item 11). |
| TC-API01-002-P10 | named error | API | PhotoRejectedException: Any gate check fails -> 422 rejected with code, message and hint; nothing written |

## US-API01-003 - Integrator developer is stopped from enrolling a photo of a photo or a phone screen

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-003-01 (AC-API-01-04) | Given the call is sent with a challenge_id, when the challenge is unknown, expired (older than 45 seconds) or already used, then the call is refused with INVALID_OR_REPLAYED_CHALLENGE and nothing is stored. | TC-API01-003-J01 (unit), TC-API01-003-P01 (API) | Proposed |
| AC-US-API01-003-02 (AC-API-01-07) | Given a photo of a photo or of a phone screen, when it is enrolled, then it is refused with SPOOF_DETECTED_PASSIVE_PAD (single photo), SPOOF_DETECTED_MULTI_FRAME_PAD, STATIC_REPLAY_DETECTED or SCREEN_GLARE_SPOOF_SUSPECTED (burst), or IR_NO_LIVE_FACE or IR_FLAT_SURFACE_SPOOF (infrared), and no template is computed or stored. | TC-API01-003-J02 (unit), TC-API01-003-P02 (API) | Proposed |
| AC-US-API01-003-03 (AC-SEC-API-01-14) | Given a caller who sets require_liveness to false, sends fewer photos than the tenant policy needs, or adds any field that would loosen a check, when the call is made, then the photo and live-person refusals that the tenant policy requires still apply; a caller can only make the checks stricter. | TC-API01-003-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-003-P03 | alternative flow | API | Single photo spoof: SPOOF_DETECTED_PASSIVE_PAD. Burst spoof: SPOOF_DETECTED_MULTI_FRAME_PAD, STATIC_REPLAY_DETECTED or SCREEN_GLARE_SPOOF_SUSPECTED. Infrared: IR_NO_LIVE_FACE or IR_FLAT_SURFACE_SPOOF. |
| TC-API01-003-P04 | alternative flow | API | Challenge older than 45 seconds, used before or unknown: INVALID_OR_REPLAYED_CHALLENGE and nothing is stored. |
| TC-API01-003-P05 | alternative flow | API | A caller sets require_liveness to false or sends fewer photos than the tenant policy needs: the policy still applies; a caller can only make checks stricter. |
| TC-API01-003-P06 | alternative flow | API | The live-person engine is not yet built: the pipeline works against the assumed port (see integrations). |
| TC-API01-003-P07 | named error | API | SpoofRejectedException: The live-person check refuses -> 422 with the spoof code, message and hint |
| TC-API01-003-P08 | named error | API | InvalidChallengeException: Challenge unknown, expired or used -> 422 INVALID_OR_REPLAYED_CHALLENGE |

## US-API01-004 - Integrator developer can trust that only a face template is kept, never the photo

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-004-01 (AC-API-01-10) | Given a successful enrolment, when the data is read back, then only the face template (versioned, length-normalised), its quality figures and the employee fields are stored; the photo, the burst and the infrared image are not written to disk, database, cache or log. | TC-API01-004-J01 (unit), TC-API01-004-P01 (API) | Proposed |
| AC-US-API01-004-02 (AC-API-01-11) | Given a stored template, when it is read, then it carries the model version (for example auraface-v1-r100-512d) and one template per employee is marked current; the template is never part of any reply. The size of the template (128 in the FRD, 512 in the HLD) is an open point (Appendix B, item 1). | TC-API01-004-J02 (unit), TC-API01-004-P02 (API) | Proposed |
| AC-US-API01-004-03 (AC-SEC-API-01-08) | Given any reply, error body, log line or trace of POST /v1/faces/enroll, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API01-004-S01 (security) | Proposed |
| AC-US-API01-004-04 (AC-SEC-API-01-16) | Given a database query that forgets the tenant (a defect), when the tenant tests run against two tenants, then every table returns nothing across tenants, so a face template of tenant B is never read or replaced by a call of tenant A. | TC-API01-004-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-004-P03 | alternative flow | API | The template size differs between the FRD (128 numbers) and the HLD (512, model auraface-v1-r100-512d); the build follows the HLD and the FRD wording is to be corrected (Appendix B item 1). |
| TC-API01-004-P04 | alternative flow | API | A later change of model needs re-enrolment of every employee (out of scope; HLD risk 7). |
| TC-API01-004-P05 | alternative flow | API | A database failure before the write ends the call with 503 and nothing is stored (US-API01-009). |
| TC-API01-004-P06 | named error | API | PersistenceException: The write fails -> 503 SERVICE_UNAVAILABLE, nothing stored |

## US-API01-005 - Integrator developer enrols an existing ID again and the face is replaced, all or nothing

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-005-01 (AC-API-01-12) | Given an employee already enrolled in the group under that external_user_id, when the same ID is enrolled again with an accepted photo, then the stored face is replaced (one current template), the number of employees is unchanged, and a later check matches the new face and no longer the old one. | TC-API01-005-J01 (unit), TC-API01-005-P01 (API) | Proposed |
| AC-US-API01-005-02 (AC-API-01-13) | Given an employee already enrolled and a new photo that is refused, when the call returns, then the face stored before is left unchanged and still matches. | TC-API01-005-J02 (unit), TC-API01-005-P02 (API) | Proposed |
| AC-US-API01-005-03 (AC-API-01-15) | Given the database is unavailable, when an enrolment is sent, then the reply is HTTP 503 SERVICE_UNAVAILABLE and nothing is half-written (employee and template are written together or not at all). | TC-API01-005-J03 (unit), TC-API01-005-P03 (API) | Proposed |
| AC-US-API01-005-04 (AC-SEC-API-01-11) | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API01-005-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-005-P04 | alternative flow | API | A refused photo for an existing employee leaves the old face unchanged and still matching. |
| TC-API01-005-P05 | alternative flow | API | The database is down: 503 SERVICE_UNAVAILABLE, nothing is half-written. |
| TC-API01-005-P06 | alternative flow | API | Two calls for the same new ID at the same moment: exactly one employee is created (US-API01-006). |
| TC-API01-005-P07 | alternative flow | API | Same ID in another group of the tenant: new employee or update is an open decision (Appendix B item 2). |
| TC-API01-005-P08 | alternative flow | API | A deactivated employee is enrolled again: refuse or reactivate is an open decision (Appendix B item 10). |
| TC-API01-005-P09 | named error | API | PersistenceException: A step of the write fails -> 503 SERVICE_UNAVAILABLE and a complete rollback |
| TC-API01-005-P10 | named error | API | DuplicateEmployeeException: Two calls create the same ID together -> The second call gets the first result or a refusal |

## US-API01-006 - Integrator developer can retry an enrolment safely

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-006-01 (AC-API-01-14) | Given the same Idempotency-Key is sent twice (retry or double send), when the second call arrives, then the first result is returned and no second employee, template or log entry is created. | TC-API01-006-J01 (unit), TC-API01-006-P01 (API) | Proposed |
| AC-US-API01-006-02 (AC-SEC-API-01-15) | Given two enrolment calls for the same new ID arrive at the same moment, when both are processed, then exactly one employee exists afterwards and the other call gets the first result or a refusal; the double send never creates two current templates. | TC-API01-006-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-006-P02 | alternative flow | API | No Idempotency-Key: the call runs normally. |
| TC-API01-006-P03 | alternative flow | API | Whether the key is required is open (Appendix B item 12). |
| TC-API01-006-P04 | alternative flow | API | The same key with a different body. |
| TC-API01-006-P05 | alternative flow | API | Refused with 400 (suggested). |
| TC-API01-006-P06 | alternative flow | API | The cache is unavailable: the call is not allowed through without the check; see US-API01-009. |
| TC-API01-006-P07 | named error | API | IdempotencyConflict: Same key with a different body -> 400 (suggested) |

## US-API01-007 - Integrator developer is refused unless the key, scope and tenant are right

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-007-01 (AC-API-01-16) | Given the tenant is suspended, when an enrolment is sent, then it is refused with TENANT_SUSPENDED and nothing is stored. | TC-API01-007-J01 (unit), TC-API01-007-P01 (API) | Proposed |
| AC-US-API01-007-02 (AC-SEC-API-01-01) | Given a call to POST /v1/faces/enroll with no key, an unknown key, a revoked key or only a console session cookie, when it is sent, then the server answers 401 UNAUTHORIZED with the standard failure body, nothing is stored, and writes a security-log entry; a key that is revoked is refused within 60 seconds and at once when the revoke call returns. | TC-API01-007-S01 (security) | Proposed |
| AC-US-API01-007-03 (AC-SEC-API-01-02) | Given a key whose scope does not allow this call (for example a key of another scope), when the call is made, then the server answers 403 FORBIDDEN, nothing is stored and the refusal is logged; the check is done on the route itself, not only by the caller's software. | TC-API01-007-S02 (security) | Proposed |
| AC-US-API01-007-04 (AC-SEC-API-01-03) | Given two tenants, when a key of tenant A sends POST /v1/faces/enroll (including a tenant name, a group of tenant B or an ID that exists only in tenant B in the body), then the tenant is taken from the key only, the employee is created or replaced only inside the tenant of the key, and nothing of tenant B is read, changed or described in the reply. | TC-API01-007-S03 (security) | Proposed |
| AC-US-API01-007-05 (AC-SEC-API-01-12) | Given repeated calls with wrong keys or a sudden jump in refusals from one key, when the stated threshold is passed, then the calls are limited, the reply does not say whether the key ID exists, and an alert goes to the operations list. | TC-API01-007-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-007-P02 | alternative flow | API | A key revoked just now is refused within 60 seconds and at once when the revoke call returns. |
| TC-API01-007-P03 | alternative flow | API | The reply to a wrong key does not say whether the key ID exists. |
| TC-API01-007-P04 | alternative flow | API | Repeated wrong keys from one source are limited and an alert goes to the operations list. |
| TC-API01-007-P05 | alternative flow | API | A database query that forgets the tenant is stopped by row-level security (US-API01-004). |
| TC-API01-007-P06 | named error | API | UnauthorizedException: Key missing, unknown, revoked -> 401 UNAUTHORIZED, standard body, security-log entry |
| TC-API01-007-P07 | named error | API | ForbiddenException: Scope not allowed -> 403 FORBIDDEN, logged |
| TC-API01-007-P08 | named error | API | TenantSuspendedException: Tenant is suspended -> TENANT_SUSPENDED, nothing stored |

## US-API01-008 - Integrator developer is protected by size, image-type and rate limits

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-008-01 (AC-API-01-17) | Given any reply, when it is received, then it carries X-Request-Id (the caller's own if sent) and the rate-limit headers X-RateLimit-Limit and X-RateLimit-Remaining. | TC-API01-008-J01 (unit), TC-API01-008-P01 (API) | Proposed |
| AC-US-API01-008-02 (AC-SEC-API-01-05) | Given an image that is not JPEG, PNG or WebP by its content, is damaged, is larger than 12 MB, or a request larger than 50 MB compressed, when it is sent, then damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | TC-API01-008-S01 (security) | Proposed |
| AC-US-API01-008-03 (AC-SEC-API-01-07) | Given a key that has used its requests per minute (default 600), when another call arrives in the same minute, then the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | TC-API01-008-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-008-P02 | alternative flow | API | The caller's own X-Request-Id is kept; the server makes one when it is missing. |
| TC-API01-008-P03 | alternative flow | API | A refused call does no image work and writes no file. |
| TC-API01-008-P04 | alternative flow | API | The count restarts with the next minute. |
| TC-API01-008-P05 | alternative flow | API | A test key (sk_test_...) works in the sandbox tenant only and is never visible to a live key (US-API01-012). |
| TC-API01-008-P06 | named error | API | PayloadTooLargeException: Image or request too large -> 413 |
| TC-API01-008-P07 | named error | API | RateLimitedException: Limit passed -> 429 with Retry-After |
| TC-API01-008-P08 | named error | API | AllowanceExceededException: Monthly allowance used -> ALLOWANCE_EXCEEDED |

## US-API01-009 - Integrator developer gets safe replies and no half-written data when something fails

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-009-01 (AC-API-01-15) | Given the database is unavailable, when an enrolment is sent, then the reply is HTTP 503 SERVICE_UNAVAILABLE and nothing is half-written (employee and template are written together or not at all). | TC-API01-009-J01 (unit), TC-API01-009-P01 (API) | Proposed |
| AC-US-API01-009-02 (AC-SEC-API-01-08) | Given any reply, error body, log line or trace of POST /v1/faces/enroll, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API01-009-S01 (security) | Proposed |
| AC-US-API01-009-03 (AC-SEC-API-01-09) | Given a request made over plain HTTP, when it reaches the entry point, then it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | TC-API01-009-S02 (security) | Proposed |
| AC-US-API01-009-04 (AC-SEC-API-01-11) | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API01-009-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-009-P02 | alternative flow | API | The database is unavailable: HTTP 503 SERVICE_UNAVAILABLE and nothing is half-written. |
| TC-API01-009-P03 | alternative flow | API | The cache is unavailable: limits and the challenge fail closed; the call is never allowed through. |
| TC-API01-009-P04 | alternative flow | API | The minimum TLS version is open (TLS 1.2 or higher is built; Appendix B item 9). |
| TC-API01-009-P05 | named error | API | ServiceUnavailableException: Database, cache or model is down -> 503 SERVICE_UNAVAILABLE, standard body, nothing written |

## US-API01-010 - Tenant Admin can see every enrolment in the log, including refusals and replaced faces

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-010-01 (AC-SEC-API-01-10) | Given each enrolment call is made, when it ends (accepted, refused or failed), then one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | TC-API01-010-S01 (security) | Proposed |
| AC-US-API01-010-02 (AC-SEC-API-01-17) | Given an enrolment replaces an existing face, when it completes, then the log entry records that a template was replaced (old and new template version, no template content), so that a changed face can be traced to a key and a time. | TC-API01-010-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-010-P01 | alternative flow | API | A refusal is logged as well as a success. |
| TC-API01-010-P02 | alternative flow | API | A failed call (503) is logged with the reason code SERVICE_UNAVAILABLE. |
| TC-API01-010-P03 | alternative flow | API | Whether an enrolment counts against the monthly allowance is open: suggested to log every enrolment and not count it (Appendix B item 6, Q-014). |

## US-API01-011 - Security reviewer sees the service refuse to start with a tampered model or a risky dependency

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-011-01 (AC-SEC-API-01-13) | Given the service starts or a build is made, when a model file differs from its recorded checksum, or a dependency has a known critical or high finding with a fix, then the service does not become ready, or the build stops. | TC-API01-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-011-P01 | alternative flow | API | A missing model file also keeps the service not ready. |
| TC-API01-011-P02 | alternative flow | API | A dependency finding without a fix is recorded and reviewed, not blocking. |

## US-API01-012 - Integrator developer can try enrolment with a test key in a sandbox

Type BE | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-012-01 (AC-API-01-18) | Given a test key (sk_test_...), when it enrols, then the employee is created in the sandbox tenant only and is never visible to a live key. | TC-API01-012-J01 (unit), TC-API01-012-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-012-P02 | alternative flow | API | A test key used on a live-only route is refused with 403. |
| TC-API01-012-P03 | alternative flow | API | Sandbox checks are not counted against the allowance (Annex D D.7). |

## US-API01-013 - Integrator developer checks the whole path: enrol, then verify and see the employee in the list

Type INT | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-013-01 (AC-API-01-01) | Given an employee enrolled through the call, when the same person is verified and identified in the group and the employee list is opened, then the match succeeds and the employee is shown with the custom details. | TC-API01-013-E01 (end-to-end), TC-API01-013-P01 (API) | Proposed |
| AC-US-API01-013-02 (AC-API-01-02) | Given custom details sent at enrolment, when the employee list of EPIC-TEN-02 is opened, then the details are shown for that employee. | TC-API01-013-E02 (end-to-end), TC-API01-013-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-013-P03 | alternative flow | API | The terminal make and model, and whether it enrols at all, are not known (OI-002, Q-002); the check runs with a test client, not the terminal. |
| TC-API01-013-P04 | alternative flow | API | If EPIC-API-03 or EPIC-API-04 are not yet built the check uses stand-in ports (see integrations). |

### Journey W5 added by S22 (TC-API01-013-E03)

Case TC-API01-013-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 8 steps | Proposed

**Journey W5 - Enroll an employee through the API.** Trigger: The customer's application has an employee ID and a photo. Precondition: API key exists. Outcome: Face record stored, or a reason code returned.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | Terminal or application (A5) | Sends the enrollment call with the API key (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 2 | the FDAPI platform | Checks the key, tenant and request limit (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | the FDAPI platform | Photo passes quality and live-person checks? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 4; No: go to step 6 |
| 4 | the FDAPI platform | Stores the face record against the user ID (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | Terminal or application (A5) | Receives the enrolled confirmation (end) | - | outcome of the journey holds |
| 6 | the FDAPI platform | Returns the reason code, for example TOO_BLURRY (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 7 | Terminal or application (A5) | Application asks for another photo (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: Photo refused - the reply carries a reason code such as TOO_BLURRY.

Check in the other module after the last step (dependency rows): reads M4 · M2; writes M3 employee.

{blue}Negative steps (suggested, role by role): a revoked key, a key of tenant DMO02 on ABC01 data and a missing key: each refused with the standard error.{/blue}

Data: DS-01, DS-04, DS-05 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-API01-014 - Security reviewer runs the key, tenant and input tests on the enrolment call

Type INT | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-014-01 (AC-SEC-API-01-03) | Given two tenants with a key each, when tenant A enrols with the name, a group or an ID of tenant B in the body, then the employee is created only inside tenant A and nothing of tenant B is read, changed or described. | TC-API01-014-S01 (security) | Proposed |
| AC-US-API01-014-02 (AC-SEC-API-01-16) | Given a query that forgets the tenant, when the tenant tests run against two tenants, then every table returns nothing across tenants. | TC-API01-014-S02 (security) | Proposed |
| AC-US-API01-014-03 (AC-SEC-API-01-01) | Given no key, an unknown key, a revoked key or only a console cookie, when enrolment is called, then 401 is returned and a security-log entry is written. | TC-API01-014-S03 (security) | Proposed |
| AC-US-API01-014-04 (AC-SEC-API-01-04) | Given wrong types, lengths, ranges and hostile text in every text field, when the call is made, then 400 names the field and nothing is saved. | TC-API01-014-S04 (security) | Proposed |
| AC-US-API01-014-05 (AC-SEC-API-01-15) | Given two enrolment calls for the same new ID at the same moment, when both are processed, then exactly one employee exists afterwards. | TC-API01-014-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-014-P01 | alternative flow | API | A failing test blocks the release. |

### Security cases added by S23 (letter S, with the @owasp tag)

#### Abuse cases for the routes of this epic

Routes: C-API01-01 POST /v1/faces/enroll

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-API01-014-S06 | No credential | no key, an unknown key, a revoked key, or only a console cookie -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-API01-014-S07 | Wrong role or scope | a key without the scope of the route (the scope list of the route decides) -> 403 and nothing is changed (A01). |
| TC-API01-014-S08 | Wrong company | a key of tenant DMO02 calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-API01-014-S09 | Forged id in the path | These routes carry no id in the path; the case then checks the ids and filters in the query and the body the same way (A01). |
| TC-API01-014-S10 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-API01-014-S11 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-API01-014-S12 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## US-API01-015 - Test engineer measures the quality gate and the enrolment time on ABC pictures

Type INT | workflow W5 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API01-015-01 (AC-API-01-05) | Given pictures that are blurry, dark, bright, small or off-centre, when each is enrolled, then the matching code is returned for each and no employee or template is written. | TC-API01-015-E01 (end-to-end), TC-API01-015-P01 (API) | Proposed |
| AC-US-API01-015-02 (AC-API-01-06) | Given pictures with no face, a damaged file or a second face of 20 percent or more, when each is enrolled, then NO_FACE, INVALID_IMAGE or MULTIPLE_FACES is returned and nothing is stored. | TC-API01-015-E02 (end-to-end), TC-API01-015-P02 (API) | Proposed |
| AC-US-API01-015-03 (AC-API-01-07) | Given printed photos and phone screens, when each is enrolled, then a spoof code is returned and no template is stored. | TC-API01-015-E03 (end-to-end), TC-API01-015-P03 (API) | Proposed |
| AC-US-API01-015-04 (AC-API-01-19) | Given 1,000 enrolment requests on a warm service on the reference server, when they are timed, then the mean, p50, p95, p99 and the stage times are reported; no target time is stated for enrolment (Requires Customer Input). | TC-API01-015-E04 (end-to-end), TC-API01-015-P04 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API01-015-P05 | alternative flow | API | No target time is stated for enrolment (Requires Customer Input). |

## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | A key with no scope for this route is refused 403; the scope is checked on the route itself, not by the caller's software | AC-SEC-API-01-02 | TC-API01-007-S02 | `@owasp A01 AC-SEC-API-01-02  (A key with no scope for this route is refused 403;)` |
| A01 | No key, unknown key, revoked key or only a console cookie is refused with the same 401 body | AC-SEC-API-01-01 | TC-API01-007-S01, TC-API01-014-S03 | `@owasp A01 AC-SEC-API-01-01  (No key, unknown key, revoked key or only a console)` |
| A01 | The tenant is taken from the key only; a tenant name or foreign group in the body is refused or finds nothing | AC-SEC-API-01-03 | TC-API01-007-S03, TC-API01-014-S01 | `@owasp A01 AC-SEC-API-01-03  (The tenant is taken from the key only; a tenant na)` |
| A01 | Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced | AC-SEC-API-01-16 | TC-API01-004-S02, TC-API01-014-S02 | `@owasp A01 AC-SEC-API-01-16  (Tenant filter in every query plus row-level securi)` |
| A01 | The server decides the liveness requirement; the caller's flag can only make checks stricter | AC-SEC-API-01-14 | TC-API01-003-S01 | `@owasp A01 AC-SEC-API-01-14  (The server decides the liveness requirement; the c)` |
| A02 | No template, vector, photo or key secret in any reply; the presenter builds the reply from named fields only | AC-SEC-API-01-08 | TC-API01-004-S01, TC-API01-009-S01 | `@owasp A02 AC-SEC-API-01-08  (No template, vector, photo or key secret in any re)` |
| A02 | Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport | AC-SEC-API-01-09 | TC-API01-009-S02 | `@owasp A02 AC-SEC-API-01-09  (Plain HTTP is refused or redirected before any ima)` |
| A03 | Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused | AC-SEC-API-01-04 | TC-API01-001-S01, TC-API01-014-S04 | `@owasp A03 AC-SEC-API-01-04  (Every field has type, length, format and range; ho)` |
| A03 | An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise; nothing is written to disk | AC-SEC-API-01-05 | TC-API01-008-S01 | `@owasp A03 AC-SEC-API-01-05  (An image is accepted only by content (JPEG, PNG, W)` |
| A04 | Request over 50 MB compressed is refused 413 before the body is read | AC-SEC-API-01-05 | TC-API01-008-S01 | `@owasp A04 AC-SEC-API-01-05  (Request over 50 MB compressed is refused 413 befor)` |
| A04 | 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done | AC-SEC-API-01-07 | TC-API01-008-S02 | `@owasp A04 AC-SEC-API-01-07  (600 requests a minute per key by default (429 with)` |
| A04 | Employee and template are written together or not at all; a refused photo leaves the old face | AC-SEC-API-01-11 | TC-API01-005-S01, TC-API01-009-S03 | `@owasp A04 AC-SEC-API-01-11  (Employee and template are written together or not )` |
| A04 | A repeated Idempotency-Key returns the first result; two calls for the same new ID create one employee (key claim plus row lock) | AC-SEC-API-01-15 | TC-API01-006-S01, TC-API01-014-S05 | `@owasp A04 AC-SEC-API-01-15  (A repeated Idempotency-Key returns the first resul)` |
| A04 | A caller cannot switch a check off or send fewer photos than the tenant policy needs | AC-SEC-API-01-14 | TC-API01-003-S01 | `@owasp A04 AC-SEC-API-01-14  (A caller cannot switch a check off or send fewer p)` |
| A05 | One standard failure body; no stack, query, path or library name in a reply, error or trace | AC-SEC-API-01-08 | TC-API01-004-S01, TC-API01-009-S01 | `@owasp A05 AC-SEC-API-01-08  (One standard failure body; no stack, query, path o)` |
| A05 | An error inside the key, scope or cache check refuses or answers 503; it never allows the call | AC-SEC-API-01-11 | TC-API01-005-S01, TC-API01-009-S03 | `@owasp A05 AC-SEC-API-01-11  (An error inside the key, scope or cache check refu)` |
| A06 | The build stops on a critical or high dependency finding that has a fix | AC-SEC-API-01-13 | TC-API01-011-S01 | `@owasp A06 AC-SEC-API-01-13  (The build stops on a critical or high dependency f)` |
| A07 | Unknown, revoked and malformed keys get one identical reply; a revoked key is refused within 60 seconds; repeated wrong keys are limited and alerted | AC-SEC-API-01-12 | TC-API01-007-S04 | `@owasp A07 AC-SEC-API-01-12  (Unknown, revoked and malformed keys get one identi)` |
| A07 | Key lookup compares a hash in constant time; the reply never says whether the key id exists | AC-SEC-API-01-01 | TC-API01-007-S01, TC-API01-014-S03 | `@owasp A07 AC-SEC-API-01-01  (Key lookup compares a hash in constant time; the r)` |
| A08 | Model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready | AC-SEC-API-01-13 | TC-API01-011-S01 | `@owasp A08 AC-SEC-API-01-13  (Model files are checked against their recorded che)` |
| A09 | One unchangeable log row per call, accepted, refused or failed, with no image or template | AC-SEC-API-01-10 | TC-API01-010-S01 | `@owasp A09 AC-SEC-API-01-10  (One unchangeable log row per call, accepted, refus)` |
| A09 | A replaced face is logged with the old and new template version (no template content) | AC-SEC-API-01-17 | TC-API01-010-S02 | `@owasp A09 AC-SEC-API-01-17  (A replaced face is logged with the old and new tem)` |
| A09 | Refused keys and scopes are written to the security log and counted for the alert | AC-SEC-API-01-12 | TC-API01-007-S04 | `@owasp A09 AC-SEC-API-01-12  (Refused keys and scopes are written to the securit)` |
| A10 | A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address | AC-SEC-API-01-06 | TC-API01-001-S02 | `@owasp A10 AC-SEC-API-01-06  (A web address where an image is expected is refuse)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

