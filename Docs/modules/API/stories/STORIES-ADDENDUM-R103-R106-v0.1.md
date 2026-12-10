# Stories addendum R103 to R106 (v0.1, 10 December 2026)

Four stories added by CR-FDAPI-0001. They follow the format of the epic story files; the epic `stories.json` files and their HTML pages were not regenerated (see the change request). Test case IDs are the tags in the test files.

## US-API04-008 - Head angles by a 3D fit (EPIC-API-04, R103)
As the gate I want the head angles measured as a 3D pose, so that a turned or tilted head is judged on all three angles. FRD: FR-021.6. Contract: C-API04-01 (the gate reply is unchanged). Sub-tasks: ST-API04-008-BE-01 (service), -BE-02 (setting and wiring).
- AC-API04-008-01: Given a face at a known yaw, pitch and roll, when the service estimates, then each value is within 5 degrees (synthetic faces).
- AC-API04-008-02: Given a failed fit or fewer than five landmarks, when the service estimates, then the landmark estimate is returned and no error leaves.
- AC-SEC-API04-008-01: No input is trusted; the output is always finite and within 90 degrees.
Tests: TC-API04-008-P01 to P08, S01, S02.

## US-API03-017 - Low-light relief (EPIC-API-03, R104)
As a person in a dim room I want the check not to fail only because the picture is dark. FRD: FR-017.7. Sub-tasks: ST-API03-017-BE-01 to BE-03.
- AC-API03-017-01: Given a face whose mean grey level is under 78, when the live-person model reads it, then the crop is brightened first.
- AC-API03-017-02: Given a dim face, when the burst is decided, then the pass mark falls by at most 0.07 and never below 0.45 (single photo: 0.06 and 0.30).
- AC-SEC-API03-017-01: A dark picture never raises a score or turns a refusal into a pass by itself.
Tests: TC-API03-017-P01 to P14, S04 to S09.

## US-API01-016 - Duplicate-face guard (EPIC-API-01, R105)
As the owner I want one person not to be enrolled twice under two IDs. FRD: FR-011.5. Sub-tasks: ST-API01-016-BE-01 to BE-03.
- AC-API01-016-01: Given a face whose nearest other active employee of the tenant scores at or above 0.52, when enrolment runs, then it is refused with `DUPLICATE_FACE_DETECTED`.
- AC-API01-016-02: Given a new photo of the same employee, then it is not a duplicate.
- AC-SEC-API01-016-01: The reply and the audit row never name the other employee; another tenant's faces are never read.
Tests: TC-API01-016-P01 to P09, S01 to S07 (P08, P09, S06, S07 on real PostgreSQL).

## US-API03-018 - Head-turn challenge (EPIC-API-03, R106)
As a real person whose first burst was borderline I want one chance to turn my head instead of a flat refusal. FRD: FR-017.8. Contract: new `POST /v1/faces/challenge-complete`; new reply code `HEAD_TURN_CHALLENGE_REQUIRED`. Sub-tasks: ST-API03-018-BE-01 to BE-08.
- AC-API03-018-01: Given a burst that is plainly a face but not clear, when it is decided, then the reply is `HEAD_TURN_CHALLENGE_REQUIRED` with a token, a direction and a time limit.
- AC-API03-018-02: Given a good completion burst turned the asked way, when sent with the token, then the check runs again on those photos and the pass code is `LIVE_3D_HEAD_TURN_VERIFIED` on success.
- AC-SEC-API03-018-01: The token works once, only for its tenant and only before it expires; the stored record holds no photo or face record; another person in the new burst is refused.
Tests: TC-API03-018-P01 to P26, S01 to S28.

## US-API03-019 - The capture agent follows the head turn (EPIC-API-03, R107, added later)
As a person at the gate whose first burst was borderline I want the gate PC to tell me which way to turn and finish the check. FRD: FR-017.8. Contract: C-API03-03 (client side). Sub-tasks: ST-API03-019-BE-01 (client), -BE-02 (contract tests).
- AC-API03-019-01: Given a reply `HEAD_TURN_CHALLENGE_REQUIRED` with a well-formed token and direction, when the agent reads it, then it tells the person the side, takes 5 photos while the head turns, and sends them once to `challenge-complete`.
- AC-API03-019-02: Given a token or direction in an unexpected form, then nothing is sent and the check ends with an error.
- AC-SEC-API03-019-01: A failed turn is not retried; a second challenge is not followed; the device key is only in the header.
Tests: TC-API03-019-P01, P02 (`tests/api/test_capture_agent_contract.py`) and the `TestHeadTurn` tests of `capture-agent/tests/test_agent.py`.
