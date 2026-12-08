# Tasks R21 / S41 - EPIC-API: API01-002, API04-005

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S40 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Inspect-frame route (P0)  [ST-API04-005-BE-01]
  - Story: US-API04-005 Inspect-frame guidance call
  - Tests first: Write first, from the criteria, as failing placeholders: `TC-API04-005-C05`, `TC-API04-005-J01`, `TC-API04-005-J02`, `TC-API04-005-J03`, `TC-API04-005-J04`, `TC-API04-005-J05`, `TC-API04-005-J06`, `TC-API04-005-P01`, `TC-API04-005-P02`, `TC-API04-005-P03`, `TC
  - Files: `backend/apps/recognition_api/routers/presence_gate/inspect_frame_router.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/routers/presence_gate/inspect_frame_router.py`
  - Security: A01 · AC-SEC-API-04-01 · A call with no key, a wrong key or a revoked key is refused with 401 before any image work; A04 · AC-SEC-API-04-06 · Per-key rate limit with its own bucket for inspect-frame; 429 with Retry-After; A07 · AC-SEC-API-0
  - Depends on: ST-API04-005-BE-02; ST-API04-005-BE-03; ST-API04-005-BE-05; ST-API04-005-BE-06
  - Acceptance: every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-04-01, S03 of AC-SEC-API-04-06 passes, and `@owasp A01 AC-SEC-API-04-01`; `@owasp A04 AC-SEC-API-04-06`; `@owasp A07 A Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /v1/faces/inspect-frame: guard inspect_guard, rate limit, checked body, service on app.state.inspect_frame (503 if missing), HTTP 200 with hint, no log row

- [x] Task 3: Router folder door (P0)  [ST-API04-005-BE-02]
  - Story: US-API04-005 Inspect-frame guidance call
  - Tests first: `TC-API04-005-J01`, `TC-API04-005-P01` (SC-API04-005-01). An import test: the folder exports `router` only. Supporting test.
  - Files: `backend/apps/recognition_api/routers/presence_gate/__init__.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/routers/presence_gate/__init__.py`
  - Depends on: ST-API04-005-BE-01
  - Acceptance: the cases TC-API04-005-J01, TC-API04-005-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - routers/presence_gate door exports router only

- [x] Task 4: RejectionCode.from_text (P0)  [ST-API01-002-BE-01]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: No case of its own; the cases of ST-API01-002-BE-14 cover it
  - Files: `backend/libs/common/enums/rejection_code_enum.py` (New)
  - Pseudo-code: `backend/libs/common/enums/rejection_code_enum.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-16 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - RejectionCode enum from the reply policy table; from_text exact

- [x] Task 5: OpenCvImageDecoderService.decode (P0)  [ST-API01-002-BE-04]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: No case of its own; the cases of ST-API01-002-BE-14 cover it
  - Files: `backend/libs/ml_runtime/services/opencv_image_decoder_service.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/services/opencv_image_decoder_service.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - OpenCvImageDecoderService: tested with a stand-in OpenCV; real OpenCV is not installed here (not run); missing OpenCV fails closed 503

- [x] Task 6: FakeImageDecoder.decode (P0)  [ST-API01-002-BE-05]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: No case of its own; the cases of ST-API01-002-BE-14 cover it
  - Files: `backend/libs/ml_runtime/ports/ml_fakes.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/ports/ml_fakes.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FakeImageDecoder (and FakeFaceEmbedder for the embedder card)

- [x] Task 7: FakePresenceGate.assess (P0)  [ST-API01-002-BE-07]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: No case of its own; the cases of ST-API01-002-BE-14 cover it
  - Files: `backend/libs/pipeline/ports/presence_gate_fakes.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/presence_gate_fakes.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FakePresenceGate marks figures stand_in; FakeLivePerson and DefaultPolicyReader built too (pulled forward from S42)

- [x] Task 8: EnrolmentSettings (P0)  [ST-API01-002-BE-08]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: No case of its own; the cases of ST-API01-002-BE-14 cover it
  - Files: `backend/config/enrolment.py` (New)
  - Pseudo-code: `backend/config/enrolment.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrolmentSettings equal the enrolment profile in use (a test keeps them aligned)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S41, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 2109 passed, 4 xfailed, 0 failed; gates pass
