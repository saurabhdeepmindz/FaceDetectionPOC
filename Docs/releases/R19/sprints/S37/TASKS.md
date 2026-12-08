# Tasks R19 / S37 - EPIC-API: API03-001, API03-006, API03-008, API03-010, API04-001

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S36 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: SpoofAttemptService (P0)  [ST-API03-008-BE-01]
  - Story: US-API03-008 Tenant Admin sees every live-person call and repeated spoof attempts in the log
  - Tests first: `TC-API03-008-S02` (AC-US-API03-008-03). Written in the files named by the test-pack card `ST-API03-008-BE-02` (see section 2)
  - Files: `backend/libs/liveness/services/spoof_attempt_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/spoof_attempt_service.py`
  - Security: A09 · AC-SEC-API-03-18 · Repeated spoof refusals from one key (5 in a minute) raise an alert to the owner and show in the tenant log; the key is not blocked by this alone
  - Depends on: ST-API03-001-BE-06
  - Acceptance: the cases TC-API03-008-S02 pass; the security test S02 of AC-SEC-API-03-18 passes, and `@owasp A09 AC-SEC-API-03-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD d Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - SpoofAttemptService: 5 in a minute (settings) raise one alert; a failing counter or alert never changes the refusal; wired in run_recorded

- [x] Task 3: Wire PhotoInput and refuse web addresses (P0)  [ST-API03-010-BE-04]
  - Story: US-API03-010 Integrator developer gets clean validation of every field and image
  - Tests first: `TC-API03-010-S01`, `TC-API03-010-S03` (AC-US-API03-010-01, AC-US-API03-010-03). Written in the files named by the test-pack card `ST-API03-010-BE-02` (see section 2)
  - Files: No new file (reuse). Built by: backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01). Wired in: LivenessRequest extends PhotoInput. Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A10 · AC-SEC-API-03-06 · A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address
  - Depends on: none
  - Acceptance: the cases TC-API03-010-S01, TC-API03-010-S03 pass; the security test S03 of AC-SEC-API-03-06 passes, and `@owasp A10 AC-SEC-API-03-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method und Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessRequest extends PhotoInput: a web address is INVALID_IMAGE and never fetched

- [x] Task 4: Liveness request schema (P0)  [ST-API03-010-BE-01]
  - Story: US-API03-010 Integrator developer gets clean validation of every field and image
  - Tests first: `TC-API03-010-S01`, `TC-API03-010-S02` (AC-US-API03-010-01, AC-US-API03-010-02). Written in the files named by the test-pack card `ST-API03-010-BE-02` (see section 2)
  - Files: `backend/apps/recognition_api/schemas/liveness/liveness_request_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/liveness/liveness_request_schema.py`
  - Security: A03 · AC-SEC-API-03-04 · Every field has type, length, format and range; frames 2 to 5; hostile text stays plain text; unknown fields are refused
  - Depends on: ST-API03-010-BE-04
  - Acceptance: the cases TC-API03-010-S01, TC-API03-010-S02 pass; the security test S01 of AC-SEC-API-03-04 passes, and `@owasp A03 AC-SEC-API-03-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method und Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessRequest and LivenessCommand; unknown fields and a tenant in the body refused

- [x] Task 5: Standalone route POST /v1/faces/liveness (P0)  [ST-API03-001-BE-03]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2)
  - Files: `backend/apps/recognition_api/routers/liveness/liveness_router.py` (Extend - stub with prefix /liveness today)
  - Pseudo-code: `backend/apps/recognition_api/routers/liveness/liveness_router.py`
  - Depends on: ST-API03-001-BE-04; ST-API03-001-BE-05; ST-API03-001-BE-06; ST-API03-001-BE-07; ST-API03-010-BE-01
  - Acceptance: the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /v1/faces/liveness (guard liveness_guard, limiter, pipeline.run_recorded); reply by key scope; LiveVerdict now carries pass code, weaker mark and signals

- [x] Task 6: Contract test of both routes (P0)  [ST-API03-001-BE-09]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-C01` (contract of the story). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API03-001-BE-08`.
  - Files: `backend/tests/api/test_liveness_contract.py` (New)
  - Pseudo-code: `backend/tests/api/test_liveness_contract.py`
  - Depends on: ST-API03-001-BE-03; ST-API03-006-BE-02
  - Acceptance: the cases TC-API03-001-C01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - contract test of both routes: OpenAPI paths and reply schemas

- [x] Task 7: Redis challenge store (P0)  [ST-API03-006-BE-06]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: `TC-API03-006-J01`, `TC-API03-006-P01`, `TC-API03-006-S01`, `TC-API03-006-S02` (AC-US-API03-006-01, AC-US-API03-006-02, AC-US-API03-006-03). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2)
  - Files: `backend/libs/cache/services/redis_challenge_store_service.py` (New - libs/cache holds only its door today)
  - Pseudo-code: `backend/libs/cache/services/redis_challenge_store_service.py`
  - Security: A04 · AC-SEC-API-03-14 · A recorded burst replayed, or two calls using one challenge at once, gives one winner; the challenge is read and deleted in one atomic step and expires after 45 seconds
  - Depends on: ST-API03-006-BE-05
  - Acceptance: the cases TC-API03-006-J01, TC-API03-006-P01, TC-API03-006-S01, TC-API03-006-S02 pass; the security test S01 of AC-SEC-API-03-14 passes, and `@owasp A04 AC-SEC-API-03-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - RedisChallengeStoreService over CacheStorePort: atomic take, 45 s life capped at 300, bad ids not found

- [x] Task 8: GateLimits value class (P0)  [ST-API04-001-BE-01]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). A shape test: fields and `as_figures`. Supporting test.
  - Files: `backend/libs/presence_gate/models/gate_limits_model.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/models/gate_limits_model.py`
  - Depends on: none
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateLimits (EPIC-API-04): standard values, as_figures

- [x] Task 9: FrameFaces value class (P0)  [ST-API04-001-BE-02]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). A shape test: `largest` returns the face of the biggest area, `count` the number of faces. Supporting test.
  - Files: `backend/libs/presence_gate/models/frame_faces_model.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/models/frame_faces_model.py`
  - Depends on: none
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FrameFaces and FaceBox: largest, count

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S37, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 2019 passed, 4 xfailed, 0 failed; gates pass
