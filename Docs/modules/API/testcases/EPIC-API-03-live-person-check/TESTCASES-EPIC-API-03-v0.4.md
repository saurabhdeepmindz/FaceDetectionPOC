# Test cases - EPIC-API-03 User Stories · EPIC-API-03 Live-person check (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 16 |
| Acceptance criteria | 51 |
| Criteria with at least one proposed case | 51 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 156 |
| of which not tied to one criterion | 21 |
| of which proposed validation cases | 5 |
| Functional cases added by S21: error and edge | 46 |
| Functional cases added by S21: contract | 0 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 0, abuse 7, sweep 0, status matrix 0 | 7 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API03-001 - Integrator developer asks only whether a real person is in front of the camera

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-001-01 (AC-API-03-15) | Given a valid key and burst, single-photo or infrared input, when the caller posts to /v1/faces/liveness, then only the live-person check runs and the reply is HTTP 200 with the verdict. | TC-API03-001-J01 (unit), TC-API03-001-P01 (API) | Proposed |
| AC-US-API03-001-02 (AC-API-03-16) | Given a standalone check, when the reply is read, then it holds is_live, the tier, the score, the reason code and the signals, and it carries no employee ID, no similarity and no candidate; no face is searched, matched or stored, and the person need not be enrolled. | TC-API03-001-J02 (unit), TC-API03-001-P02 (API) | Proposed |
| AC-US-API03-001-03 (AC-API-03-17) | Given a single photo on the reference CPU server, when the standalone check is timed, then it takes about 32 ms (measured in the POC; target, to be validated on ABC's site). | TC-API03-001-J03 (unit), TC-API03-001-P03 (API) | Proposed |
| AC-US-API03-001-04 (AC-API-03-18) | Given the standalone check is switched off for a tenant, when /v1/faces/liveness is called, then it is refused with FORBIDDEN and nothing is run; the tenant switch is set in EPIC-PLT-02. | TC-API03-001-J04 (unit), TC-API03-001-P04 (API) | Proposed |
| AC-US-API03-001-05 (AC-SEC-API-03-16) | Given the standalone call, when anyone uses it to probe the system, then the reply cannot be used to find out who is enrolled: it holds no employee ID, similarity or candidate, and a call for an unknown person and for an enrolled person look the same. | TC-API03-001-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-001-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API03-001-V01 | frames: 2 to 5 base64 images -> 400 naming frames | Proposed |
| TC-API03-001-V02 | image: base64 image; JPEG, PNG or WebP; 12 MB -> 400, INVALID_IMAGE or 413 | Proposed |
| TC-API03-001-V03 | ir_image: base64 image -> 400 naming ir_image | Proposed |
| TC-API03-001-V04 | challenge_id: text -> 400 naming challenge_id | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-001-P05 | alternative flow | API | The person need not be enrolled. |
| TC-API03-001-P06 | alternative flow | API | The standalone check is switched off for the tenant: refused with FORBIDDEN and nothing is run (set in EPIC-PLT-02). |
| TC-API03-001-P07 | alternative flow | API | A single photo takes about 32 ms on the reference CPU server (POC figure, to be validated on ABC's site). |
| TC-API03-001-P08 | alternative flow | API | A call for an unknown person and for an enrolled person look the same. |
| TC-API03-001-P09 | alternative flow | API | Whether the presence gate applies to the standalone call is an open decision (Appendix B item 5). |
| TC-API03-001-P10 | named error | API | ForbiddenException: The standalone check is off for the tenant or the scope is wrong -> 403 FORBIDDEN, nothing run |
| TC-API03-001-P11 | named error | API | SpoofRejectedException: The decision rules refuse -> The code with message and hint (US-API03-003) |

## US-API03-002 - Integrator developer sends a burst of photos and gets the burst check by default

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-002-01 (AC-API-03-01) | Given a request with 2 to 5 photos taken about 300 ms apart, when it reaches a live-person check (verify, identify, enrol or liveness), then the burst check (Tier 2) runs: two live-person models score each photo, and the photos are checked for identical frames, small movement and screen glare or moire; a frames list of fewer than 2 or more than 5 is refused with 400. | TC-API03-002-J01 (unit), TC-API03-002-P01 (API) | Proposed |
| AC-US-API03-002-02 (AC-API-03-03) | Given a verify or identify request that carries frames, when it is processed, then the burst check runs by default without any extra setting. | TC-API03-002-J02 (unit), TC-API03-002-P02 (API) | Proposed |
| AC-US-API03-002-03 (AC-API-03-04) | Given ABC's terminal sends 3 photos per check (assumed), when a check is made, then it is processed within the speed targets of EPIC-API-02; the number of photos per check stays open until Q-001 and Q-002 are answered. | TC-API03-002-J03 (unit), TC-API03-002-P03 (API) | Proposed |
| AC-US-API03-002-04 (AC-API-03-07) | Given a burst that passes, when the reply is made, then it states the tier (burst), the score and the reason LIVE_MULTI_FRAME_VERIFIED, or LIVE_CHALLENGE_FLOW_VERIFIED when a valid challenge was used. | TC-API03-002-J04 (unit), TC-API03-002-P04 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-002-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API03-002-V01 | frames: 2 to 5 photos about 300 ms apart -> 400 naming frames when fewer than 2 or more than 5 | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-002-P05 | alternative flow | API | A verify or identify request with frames runs the burst check without any extra setting. |
| TC-API03-002-P06 | alternative flow | API | ABC's terminal is planned to send 3 photos per check (assumed); the speed targets are those of EPIC-API-02 and the number stays open until Q-001 and Q-002 are answered. |
| TC-API03-002-P07 | alternative flow | API | The server cannot check the 300 ms spacing because Annex D has no capture time per frame; it checks frame count and frame difference only (Appendix B item 9). |
| TC-API03-002-P08 | alternative flow | API | The screen-colour flash is measured and returned but is not yet part of the pass or fail decision (HLD 12.2). |
| TC-API03-002-P09 | named error | API | BadRequest: Frames outside 2 to 5 -> 400 naming frames |

## US-API03-003 - Integrator developer gets one clear reason code for every spoof

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-003-01 (AC-API-03-02) | Given a burst, when the decision is made, then the rules of HLD 12.2 are applied in order and the first rule that fires decides: frozen frames, then appearance, then flat rigid motion, then borderline score with little movement, then screen glare; otherwise the burst is live. Each outcome has one reason code. | TC-API03-003-J01 (unit), TC-API03-003-P01 (API) | Proposed |
| AC-US-API03-003-02 (AC-API-03-05) | Given a burst that is a spoof, when it is refused, then the reply is HTTP 422 rejected with SPOOF_DETECTED_MULTI_FRAME_PAD (appearance), STATIC_REPLAY_DETECTED (frozen or duplicated frames) or SCREEN_GLARE_SPOOF_SUSPECTED (glare), a message and a hint; no template is computed and the attempt is logged. | TC-API03-003-J02 (unit), TC-API03-003-P02 (API) | Proposed |
| AC-US-API03-003-03 (AC-API-03-06) | Given a burst of a flat object moved by hand, or a borderline burst with almost no movement, when it is refused, then the code is PLANAR_MOTION_SPOOF_DETECTED or BORDERLINE_LOW_MOTION_SPOOF (HLD 12.2 rules 3 and 4; not named in FR-017.4, see Appendix B). | TC-API03-003-J03 (unit), TC-API03-003-P03 (API) | Proposed |
| AC-US-API03-003-04 (AC-SEC-API-03-17) | Given a spoof is refused, when the reply and the message to the person are read, then they carry the reason code, a short message and a hint, and no threshold value, model name or internal score limit; the detailed signals go to the log and, as the design decides, to administrator-scope keys (Appendix B). | TC-API03-003-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-003-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-003-P04 | alternative flow | API | The first rule that fires decides. |
| TC-API03-003-P05 | alternative flow | API | The reply of a refused call is HTTP 422 rejected with the code, a message and a hint; no template is computed and the attempt is logged. |
| TC-API03-003-P06 | alternative flow | API | BORDERLINE_LOW_MOTION_SPOOF asks for a retry, not a block. |
| TC-API03-003-P07 | alternative flow | API | PLANAR_MOTION_SPOOF_DETECTED and BORDERLINE_LOW_MOTION_SPOOF are in the HLD and Annex D but not named in FR-017.4 (Appendix B item 1). |
| TC-API03-003-P08 | alternative flow | API | A 3D mask is in scope only if ABC asks (Q-SEC-01). |
| TC-API03-003-P09 | named error | API | SpoofRejectedException: A rule fires -> 422 rejected with the code, message and hint |

## US-API03-004 - Integrator developer can still use a single photo when the terminal cannot send a burst

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-004-01 (AC-API-03-09) | Given a request that carries a single image and no frames, when it is processed, then the single-image passive live-person check (Tier 1) runs. | TC-API03-004-J01 (unit), TC-API03-004-P01 (API) | Proposed |
| AC-US-API03-004-02 (AC-API-03-10) | Given any live-person result, when the reply is read, then it states which check was used (single photo or burst, with the tier); a single-photo result is marked as the weaker tier. | TC-API03-004-J02 (unit), TC-API03-004-P02 (API) | Proposed |
| AC-US-API03-004-03 (AC-API-03-11) | Given a single photo that is a print or screen, when it is refused, then the code is SPOOF_DETECTED_PASSIVE_PAD (real score below 0.58); a live photo returns LIVE_PASSIVE_VERIFIED. | TC-API03-004-J03 (unit), TC-API03-004-P03 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-004-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-004-P04 | alternative flow | API | A digital HR photo submitted at enrolment may be judged a print or screen (EPIC-API-01, Appendix B item 12). |
| TC-API03-004-P05 | alternative flow | API | Redis down: only the single-photo tier is possible, and only where the tenant policy allows (US-API03-007). |

## US-API03-005 - Integrator developer can add an infrared image where the device has one

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-005-01 (AC-API-03-12) | Given a request with an ir_image together with the normal photo(s), when it is sent to the same call, then it is accepted and the infrared tier (Tier 3) is added to the check. | TC-API03-005-J01 (unit), TC-API03-005-P01 (API) | Proposed |
| AC-US-API03-005-02 (AC-API-03-13) | Given an infrared image that shows no live face, or a flat surface (contrast below 14, or brightness outside 20 to 245), when the check runs, then the capture is refused with IR_NO_LIVE_FACE or IR_FLAT_SURFACE_SPOOF, and a failed infrared check overrides a pass of the other checks. | TC-API03-005-J02 (unit), TC-API03-005-P02 (API) | Proposed |
| AC-US-API03-005-03 (AC-API-03-14) | Given a tenant that has not switched the infrared feature on, when a request carries an ir_image, then the image is not used and the reply says so (the alternative of refusing the call is an open point). | TC-API03-005-J03 (unit), TC-API03-005-P03 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-005-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-005-P04 | alternative flow | API | The tenant has not switched the infrared feature on: the image is not used and the reply says so; refusing the call instead is an open point (Appendix B item 7). |
| TC-API03-005-P05 | alternative flow | API | ABC is assumed to have no infrared device (Q-002): the tier is tested with sample infrared data. |
| TC-API03-005-P06 | alternative flow | API | The use depends on ABC's device. |

## US-API03-006 - Integrator developer asks for a single-use challenge before a capture

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-006-01 (AC-API-03-08) | Given a terminal that has asked for a challenge with POST /v1/sessions/challenge, when the reply is read, then it holds challenge_id and expires_at (45 seconds) and optionally a flash_sequence; the challenge works once, and a second use or a use after 45 seconds is refused with INVALID_OR_REPLAYED_CHALLENGE. | TC-API03-006-J01 (unit), TC-API03-006-P01 (API) | Proposed |
| AC-US-API03-006-02 (AC-SEC-API-03-14) | Given a recorded burst is sent again, or two calls use the same challenge at the same moment, when they are processed, then exactly one call can use the challenge; the other is refused with INVALID_OR_REPLAYED_CHALLENGE; a challenge older than 45 seconds is refused; it cannot be used by a key of another tenant. | TC-API03-006-S01 (security) | Proposed |
| AC-US-API03-006-03 (AC-SEC-API-03-19) | Given challenge requests are sent in a flood, when they exceed the key's per-minute limit, then they count against the same limit and are refused with 429; the stored challenges are removed after 45 seconds so the store does not grow without limit. | TC-API03-006-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-006-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-006-P02 | alternative flow | API | Two calls with the same challenge at the same moment: exactly one can use it. |
| TC-API03-006-P03 | alternative flow | API | A flood of challenge requests counts against the key's per-minute limit and is refused with 429; stored challenges are removed after 45 seconds so the store does not grow without limit. |
| TC-API03-006-P04 | alternative flow | API | The cache is down: no challenge is issued (US-API03-007). |
| TC-API03-006-P05 | alternative flow | API | The path is in Annex D but not in FR-031.1; a requirement is to be added (Appendix B item 2). |
| TC-API03-006-P06 | named error | API | InvalidChallengeException: Challenge unknown, expired, used or of another tenant -> INVALID_OR_REPLAYED_CHALLENGE (refused call) |
| TC-API03-006-P07 | named error | API | RateLimitedException: Flood of challenge requests -> 429 with Retry-After |

## US-API03-007 - Integrator developer is never let through when the cache is down

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-007-01 (AC-API-03-20) | Given the cache (Redis) is unavailable, when a burst with a challenge is sent, then it fails closed (refused with SERVICE_UNAVAILABLE), and the single-photo tier can still be used; the call is never allowed without the challenge check. | TC-API03-007-J01 (unit), TC-API03-007-P01 (API) | Proposed |
| AC-US-API03-007-02 (AC-SEC-API-03-15) | Given a cache failure, when the burst tier cannot check the challenge, then the burst call is refused and never allowed through; when Redis is down the rate limit falls back to the in-process counter (DR-15) and the burst is limited, not refused by that alone; the single-photo tier is offered only if the tenant policy allows the weaker tier (downgrade is not chosen by the caller). | TC-API03-007-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-007-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-007-P02 | alternative flow | API | An attacker may try to force the downgrade by breaking the cache: the policy decides, not the caller (Appendix B item 10). |
| TC-API03-007-P03 | alternative flow | API | Key lookups go to the database when the cache is down. |
| TC-API03-007-P04 | named error | API | ServiceUnavailableException: Cache down for the burst tier -> 503 SERVICE_UNAVAILABLE, never allowed |

## US-API03-008 - Tenant Admin sees every live-person call and repeated spoof attempts in the log

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-008-01 (AC-API-03-19) | Given every live-person call, when it ends, then one log row with outcome, tier, score and reason code is written without images; whether a standalone call counts against the monthly allowance is an open point (Q-014). | TC-API03-008-J01 (unit), TC-API03-008-P01 (API) | Proposed |
| AC-US-API03-008-02 (AC-SEC-API-03-10) | Given each live-person or challenge call is made, when it ends (accepted, refused or failed), then one log entry with time, tenant, key prefix, group, outcome, reason code, request ID and stage timings is written, without any image or template, and it cannot be changed afterwards; a refusal is logged as well as a success. | TC-API03-008-S01 (security) | Proposed |
| AC-US-API03-008-03 (AC-SEC-API-03-18) | Given one key causes repeated spoof refusals (for example 5 in a minute), when the stated threshold is passed, then an alert goes to the named owner and the repeated failures are visible in the log of the tenant; the key is not blocked by this alone. | TC-API03-008-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-008-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-008-P02 | alternative flow | API | Whether a standalone call counts against the monthly allowance is open (Q-014). |
| TC-API03-008-P03 | alternative flow | API | The audit log screen (EPIC-TEN-07) shows these rows. |

## US-API03-009 - Integrator developer is refused unless the key, scope and tenant are right

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-009-01 (AC-SEC-API-03-01) | Given a call to POST /v1/faces/liveness or /v1/sessions/challenge with no key, an unknown key, a revoked key or only a console session cookie, when it is sent, then the server answers 401 UNAUTHORIZED with the standard failure body, no image is processed, and writes a security-log entry; a key that is revoked is refused within 60 seconds and at once when the revoke call returns. | TC-API03-009-S01 (security) | Proposed |
| AC-US-API03-009-02 (AC-SEC-API-03-02) | Given a key whose scope does not allow this call (for example a key of another scope), when the call is made, then the server answers 403 FORBIDDEN, no image is processed and the refusal is logged; the check is done on the route itself, not only by the caller's software. | TC-API03-009-S02 (security) | Proposed |
| AC-US-API03-009-03 (AC-SEC-API-03-03) | Given two tenants, when a key of tenant A sends POST /v1/faces/liveness or /v1/sessions/challenge (including a tenant name, a group of tenant B or an ID that exists only in tenant B in the body), then the tenant is taken from the key only, the challenge and the result belong to that tenant's key only, and nothing of tenant B is read, changed or described in the reply. | TC-API03-009-S03 (security) | Proposed |
| AC-US-API03-009-04 (AC-SEC-API-03-12) | Given repeated calls with wrong keys or a sudden jump in refusals from one key, when the stated threshold is passed, then the calls are limited, the reply does not say whether the key ID exists, and an alert goes to the operations list. | TC-API03-009-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-009-C01 | contract | Proposed |
| TC-API03-009-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-009-P01 | alternative flow | API | A key revoked just now is refused within 60 seconds and at once when the revoke call returns. |
| TC-API03-009-P02 | alternative flow | API | The reply never says whether a key ID exists. |

## US-API03-010 - Integrator developer gets clean validation of every field and image

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-010-01 (AC-SEC-API-03-04) | Given a request with a field of the wrong type, length, format or range (frames (2 to 5), image, ir_image, challenge_id), when it is sent, then the server answers 400 naming the field and no image is processed; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | TC-API03-010-S01 (security) | Proposed |
| AC-US-API03-010-02 (AC-SEC-API-03-05) | Given an image that is not JPEG, PNG or WebP by its content, is damaged, is larger than 12 MB, or a request larger than 50 MB compressed, when it is sent, then damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | TC-API03-010-S02 (security) | Proposed |
| AC-US-API03-010-03 (AC-SEC-API-03-06) | Given a request that carries a web address where an image is expected, when it is sent, then it is refused with INVALID_IMAGE and the server makes no outside call to that address. | TC-API03-010-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-010-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-010-P01 | alternative flow | API | Hostile text in a text field is kept as plain text and changes no query and no log line. |
| TC-API03-010-P02 | alternative flow | API | A single frame alone is refused (Appendix B item 4). |

## US-API03-011 - Integrator developer is limited by a per-minute rate and a monthly allowance

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-011-01 (AC-SEC-API-03-07) | Given a key that has used its requests per minute (default 600), when another call arrives in the same minute, then the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | TC-API03-011-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-011-C01 | contract | Proposed |
| TC-API03-011-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-011-P01 | alternative flow | API | Challenge requests count against the same limit. |

## US-API03-012 - Integrator developer gets safe replies, secure transport and failures that never allow a check

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-012-01 (AC-SEC-API-03-08) | Given any reply, error body, log line or trace of POST /v1/faces/liveness or /v1/sessions/challenge, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API03-012-S01 (security) | Proposed |
| AC-US-API03-012-02 (AC-SEC-API-03-09) | Given a request made over plain HTTP, when it reaches the entry point, then it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | TC-API03-012-S02 (security) | Proposed |
| AC-US-API03-012-03 (AC-SEC-API-03-11) | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API03-012-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-012-C01 | contract | Proposed |
| TC-API03-012-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-012-P01 | alternative flow | API | The minimum TLS version is open: FR-044.2 says TLS 1.3, HLD 11 says TLS 1.2 or higher; 1.2 or higher is built (see the TLS point in Appendix B of EPIC-API-01 and the baseline). |

## US-API03-013 - Security reviewer sees the service refuse to start with a tampered model or a risky dependency

Type BE | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-013-01 (AC-SEC-API-03-13) | Given the service starts or a build is made, when a model file differs from its recorded checksum, or a dependency has a known critical or high finding with a fix, then the service does not become ready, or the build stops. | TC-API03-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-013-P01 | alternative flow | API | A missing model file keeps the service not ready. |
| TC-API03-013-P02 | alternative flow | API | Model licences may limit commercial or on-premise use (HLD risk 2); the legal review is open. |

## US-API03-014 - Integrator developer sees the live-person check run inside verify, identify and enrol

Type INT | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-014-01 (AC-API-03-01) | Given a request with 2 to 5 photos about 300 ms apart, when it reaches verify, identify or enrol, then the burst check runs and a spoof ends the call with its reason code. | TC-API03-014-E01 (end-to-end), TC-API03-014-P01 (API) | Proposed |
| AC-US-API03-014-02 (AC-API-03-03) | Given a verify or identify request that carries frames, when it is processed, then the burst check runs by default without any extra setting. | TC-API03-014-E02 (end-to-end), TC-API03-014-P02 (API) | Proposed |
| AC-US-API03-014-03 (AC-API-03-04) | Given ABC's terminal sends 3 photos per check (assumed), when a check is made, then it is processed within the speed targets of EPIC-API-02; the number of photos stays open until Q-001 and Q-002 are answered. | TC-API03-014-E03 (end-to-end), TC-API03-014-P03 (API) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-014-C01 | contract | Proposed |
| TC-API03-014-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-014-P04 | alternative flow | API | The terminal make and the photos per check are open (OI-002, Q-001, Q-002, Q-008); the check runs with a test client. |
| TC-API03-014-P05 | alternative flow | API | Infrared is tested with sample data (Q-002). |

## US-API03-015 - Test engineer measures spoof acceptance, wrong refusals and single-photo time

Type INT | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-015-01 (AC-API-03-05) | Given spoof bursts of a print, a phone screen and frozen frames, when each is sent, then the reply is HTTP 422 rejected with SPOOF_DETECTED_MULTI_FRAME_PAD, STATIC_REPLAY_DETECTED or SCREEN_GLARE_SPOOF_SUSPECTED, no template is computed and the attempt is logged. | TC-API03-015-E01 (end-to-end), TC-API03-015-P01 (API) | Proposed |
| AC-US-API03-015-02 (AC-API-03-06) | Given a flat object moved by hand and a borderline burst with almost no movement, when each is sent, then PLANAR_MOTION_SPOOF_DETECTED or BORDERLINE_LOW_MOTION_SPOOF is returned. | TC-API03-015-E02 (end-to-end), TC-API03-015-P02 (API) | Proposed |
| AC-US-API03-015-03 (AC-API-03-17) | Given a single photo on the reference CPU server, when the standalone check is timed, then it takes about 32 ms (POC figure, to be validated). | TC-API03-015-E03 (end-to-end), TC-API03-015-P03 (API) | Proposed |
| AC-US-API03-015-04 (AC-SEC-API-03-14) | Given a recorded burst sent again, or two calls with the same challenge at the same moment, when they are processed, then exactly one call can use the challenge and the other is refused with INVALID_OR_REPLAYED_CHALLENGE. | TC-API03-015-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-015-C01 | contract | Proposed |
| TC-API03-015-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-015-P04 | alternative flow | API | The figures are POC defaults until calibrated on ABC's pictures (OI-005; Annex E E.5). |

## US-API03-016 - Security reviewer runs the key, tenant and probing tests on the live-person routes

Type INT | workflow W6, W7, W8 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-016-01 (AC-SEC-API-03-01) | Given no key, an unknown key, a revoked key or only a console cookie, when liveness or challenge is called, then 401 is returned, no image is processed and a security-log entry is written. | TC-API03-016-S01 (security) | Proposed |
| AC-US-API03-016-02 (AC-SEC-API-03-02) | Given a key of another scope, when either route is called, then 403 is returned and no image is processed. | TC-API03-016-S02 (security) | Proposed |
| AC-US-API03-016-03 (AC-SEC-API-03-03) | Given two tenants, when tenant A sends a challenge or a result request naming tenant B, then the tenant is taken from the key only and nothing of tenant B is described. | TC-API03-016-S03 (security) | Proposed |
| AC-US-API03-016-04 (AC-SEC-API-03-12) | Given repeated calls with wrong keys, when the threshold is passed, then the calls are limited, the reply does not say whether the key ID exists and an alert goes to the operations list. | TC-API03-016-S04 (security) | Proposed |
| AC-US-API03-016-05 (AC-SEC-API-03-16) | Given the standalone call used to probe the system, when a call for an unknown person and one for an enrolled person are compared, then the replies look the same and hold no employee ID, similarity or candidate. | TC-API03-016-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-API03-016-C01 | contract | Proposed |
| TC-API03-016-C02 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API03-016-P01 | alternative flow | API | A failing test blocks the release. |

### Security cases added by S23 (letter S, with the @owasp tag)

#### Abuse cases for the routes of this epic

Routes: C-API03-01 POST /v1/faces/liveness; C-API03-02 POST /v1/sessions/challenge

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-API03-016-S06 | No credential | no key, an unknown key, a revoked key, or only a console cookie -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-API03-016-S07 | Wrong role or scope | a key without the scope of the route (the scope list of the route decides) -> 403 and nothing is changed (A01). |
| TC-API03-016-S08 | Wrong company | a key of tenant DMO02 calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-API03-016-S09 | Forged id in the path | These routes carry no id in the path; the case then checks the ids and filters in the query and the body the same way (A01). |
| TC-API03-016-S10 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-API03-016-S11 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-API03-016-S12 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | No key, unknown key, revoked key or a console cookie is refused 401 with the same body | AC-SEC-API-03-01 | TC-API03-009-S01, TC-API03-016-S01 | `@owasp A01 AC-SEC-API-03-01  (No key, unknown key, revoked key or a console cook)` |
| A01 | A key whose scope does not allow the route is refused 403 on the route itself | AC-SEC-API-03-02 | TC-API03-009-S02, TC-API03-016-S02 | `@owasp A01 AC-SEC-API-03-02  (A key whose scope does not allow the route is refu)` |
| A01 | The tenant comes from the key only | AC-SEC-API-03-03 | TC-API03-009-S03, TC-API03-016-S03 | `@owasp A01 AC-SEC-API-03-03  (The tenant comes from the key only)` |
| A01 | The standalone call never reads or compares any employee: its pipeline has no path to the recognition or employee libraries, so it cannot be used to probe who is enrolled | AC-SEC-API-03-16 | TC-API03-001-S01, TC-API03-016-S05 | `@owasp A01 AC-SEC-API-03-16  (The standalone call never reads or compares any em)` |
| A01 | A challenge works only for the tenant that asked for it | AC-SEC-API-03-14 | TC-API03-006-S01, TC-API03-015-S01 | `@owasp A01 AC-SEC-API-03-14  (A challenge works only for the tenant that asked f)` |
| A02 | The reply holds no employee ID, similarity or candidate; device keys get verdict, tier, score band and reason only | AC-SEC-API-03-16 | TC-API03-001-S01, TC-API03-016-S05 | `@owasp A02 AC-SEC-API-03-16  (The reply holds no employee ID, similarity or cand)` |
| A02 | The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys | AC-SEC-API-03-17 | TC-API03-003-S01 | `@owasp A02 AC-SEC-API-03-17  (The refusal message and hint carry no threshold, m)` |
| A02 | Plain HTTP is refused or redirected before any image is read; the cache and database links use secure transport | AC-SEC-API-03-09 | TC-API03-012-S02 | `@owasp A02 AC-SEC-API-03-09  (Plain HTTP is refused or redirected before any ima)` |
| A02 | No photo, key secret or token in a reply, error or log line | AC-SEC-API-03-08 | TC-API03-012-S01 | `@owasp A02 AC-SEC-API-03-08  (No photo, key secret or token in a reply, error or)` |
| A03 | Every field has type, length, format and range; frames 2 to 5; hostile text stays plain text; unknown fields are refused | AC-SEC-API-03-04 | TC-API03-010-S01 | `@owasp A03 AC-SEC-API-03-04  (Every field has type, length, format and range; fr)` |
| A03 | An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise | AC-SEC-API-03-05 | TC-API03-010-S02 | `@owasp A03 AC-SEC-API-03-05  (An image is accepted only by content (JPEG, PNG, W)` |
| A04 | A request over 50 MB compressed is refused 413 before the body is read | AC-SEC-API-03-05 | TC-API03-010-S02 | `@owasp A04 AC-SEC-API-03-05  (A request over 50 MB compressed is refused 413 bef)` |
| A04 | 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED | AC-SEC-API-03-07 | TC-API03-011-S01 | `@owasp A04 AC-SEC-API-03-07  (600 requests a minute per key by default (429 with)` |
| A04 | A recorded burst replayed, or two calls using one challenge at once, gives one winner; the challenge is read and deleted in one atomic step and expires after 45 seconds | AC-SEC-API-03-14 | TC-API03-006-S01, TC-API03-015-S01 | `@owasp A04 AC-SEC-API-03-14  (A recorded burst replayed, or two calls using one )` |
| A04 | Challenge requests count against the same per-minute limit; a flood is refused 429 and stored challenges expire | AC-SEC-API-03-19 | TC-API03-006-S02 | `@owasp A04 AC-SEC-API-03-19  (Challenge requests count against the same per-minu)` |
| A04 | When the cache is down a burst whose challenge cannot be checked is refused and never allowed (the rate limit falls back to the in-process counter, DR-15); the single-photo tier is offered only if the tenant policy allows it | AC-SEC-API-03-15 | TC-API03-007-S01 | `@owasp A04 AC-SEC-API-03-15  (When the cache is down a burst whose challenge can)` |
| A04 | The log row is the only write; a failed write is undone completely | AC-SEC-API-03-11 | TC-API03-012-S03 | `@owasp A04 AC-SEC-API-03-11  (The log row is the only write; a failed write is u)` |
| A05 | One standard failure body; no stack, query, path or library name | AC-SEC-API-03-08 | TC-API03-012-S01 | `@owasp A05 AC-SEC-API-03-08  (One standard failure body; no stack, query, path o)` |
| A05 | An error inside the key, scope or cache check refuses or answers 503; it never allows the call | AC-SEC-API-03-11 | TC-API03-012-S03 | `@owasp A05 AC-SEC-API-03-11  (An error inside the key, scope or cache check refu)` |
| A05 | The spoof reply is built from the code, a short message and a hint only, through the one reply policy | AC-SEC-API-03-17 | TC-API03-003-S01 | `@owasp A05 AC-SEC-API-03-17  (The spoof reply is built from the code, a short me)` |
| A06 | The build stops on a critical or high dependency finding that has a fix | AC-SEC-API-03-13 | TC-API03-013-S01 | `@owasp A06 AC-SEC-API-03-13  (The build stops on a critical or high dependency f)` |
| A07 | Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds | AC-SEC-API-03-12 | TC-API03-009-S04, TC-API03-016-S04 | `@owasp A07 AC-SEC-API-03-12  (Repeated wrong keys are limited and alerted; the r)` |
| A07 | Key lookup compares a hash in constant time; unknown, revoked and malformed keys get one identical reply | AC-SEC-API-03-01 | TC-API03-009-S01, TC-API03-016-S01 | `@owasp A07 AC-SEC-API-03-01  (Key lookup compares a hash in constant time; unkno)` |
| A08 | The two live-person model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready | AC-SEC-API-03-13 | TC-API03-013-S01 | `@owasp A08 AC-SEC-API-03-13  (The two live-person model files are checked agains)` |
| A09 | One unchangeable log row per live-person or challenge call with outcome, tier, score band and reason code; no image | AC-SEC-API-03-10 | TC-API03-008-S01 | `@owasp A09 AC-SEC-API-03-10  (One unchangeable log row per live-person or challe)` |
| A09 | Repeated spoof refusals from one key (5 in a minute) raise an alert to the owner and show in the tenant log; the key is not blocked by this alone | AC-SEC-API-03-18 | TC-API03-008-S02 | `@owasp A09 AC-SEC-API-03-18  (Repeated spoof refusals from one key (5 in a minut)` |
| A09 | Refused keys and scopes go to the security log and to the alert counter | AC-SEC-API-03-12 | TC-API03-009-S04, TC-API03-016-S04 | `@owasp A09 AC-SEC-API-03-12  (Refused keys and scopes go to the security log and)` |
| A10 | A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address | AC-SEC-API-03-06 | TC-API03-010-S03 | `@owasp A10 AC-SEC-API-03-06  (A web address where an image is expected is refuse)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

