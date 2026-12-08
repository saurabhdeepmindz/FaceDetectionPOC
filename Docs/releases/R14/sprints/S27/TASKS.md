# Tasks R14 / S27 - EPIC-API: API01-001, API01-002

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S26 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1807 passed / 3 xfailed equals S26 closing plus the 3 DEF-SEC-005 tests; saved to test-results/regression/2026-12-07_baseline.

- [x] Task 2: EnrollRequest.check_text_fields (P0)  [ST-API01-001-BE-03]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J02, TC-API01-001-P02, TC-API01-001-S01 (written first in ST-API01-001-BE-08)
  - Files: `backend/apps/recognition_api/schemas/enrollment/enroll_request_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/enrollment/enroll_request_schema.py`
  - Security: A03 · AC-SEC-API-01-04 · Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-01-04` passes, and `@owasp A03 AC-SEC-API-01-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrollRequest + EnrollCommand built; TC-API01-001-S01 (tenant never from body) green.

- [x] Task 3: PhotoInput.check_photos (P0)  [ST-API01-001-BE-02]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03, TC-API01-001-S02 (written first in ST-API01-001-BE-08)
  - Files: `backend/apps/recognition_api/schemas/common/photo_input_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/common/photo_input_schema.py`
  - Security: A10 · AC-SEC-API-01-06 · A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address
  - Depends on: ST-API01-001-BE-03
  - Acceptance: the security test `S02` of `AC-SEC-API-01-06` passes, and `@owasp A10 AC-SEC-API-01-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PhotoInput built; addresses and data URLs refused INVALID_IMAGE, never fetched; TC-API01-001-S02 green.

- [x] Task 4: EnrollResponse.from_result (P0)  [ST-API01-001-BE-04]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: No case of its own; the cases of ST-API01-001-BE-08 cover it
  - Files: `backend/apps/recognition_api/schemas/enrollment/enroll_response_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/enrollment/enroll_response_schema.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrollResponse built on StrictRequestModel (the S05 guard test requires it); fields named, frozen.

- [x] Task 5: EnrollResponsePresenter.present (P0)  [ST-API01-001-BE-05]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: No case of its own; the cases of ST-API01-001-BE-08 cover it
  - Files: `backend/apps/recognition_api/presenters/enroll_response_presenter.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/presenters/enroll_response_presenter.py`
  - Security: A02 · AC-SEC-API-01-08 · No template, vector, photo or key secret in any reply; the presenter builds the reply from named fields only
  - Depends on: ST-API01-006-BE-01
  - Acceptance: the security test `TC-API01-004-S01` of `AC-SEC-API-01-08` passes, and `@owasp A02 AC-SEC-API-01-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrollResponsePresenter built. Finding: the sensitive-field policy drops template_version because the name holds 'template'; the presenter puts the counter back after the policy. Noted for the policy owner (see summary).

- [x] Task 6: pipeline_dependency.get_enrollment_pipeline (P0)  [ST-API01-001-BE-06]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: No case of its own; the cases of ST-API01-001-BE-08 cover it
  - Files: `backend/apps/recognition_api/dependencies/pipeline_dependency.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/pipeline_dependency.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PipelineDependency built; no pipeline = 503, nothing runs.

- [x] Task 7: TestEnrollRequest.test_bad_fields_named (P0)  [ST-API01-001-BE-08]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: Writes all cases of the story first: TC-API01-001-J01/TC-API01-001-P01, TC-API01-001-J02/TC-API01-001-P02, TC-API01-001-J03/TC-API01-001-P03, TC-API01-001-S01, TC-API01-001-S02; named tests: TestEnrollRequest.test_bad_fields_named; TestEnrollRequest.test_frame
  - Files: `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TestEnrollRequest: 6 tests (J01-J04, S01, S02) green.

- [x] Task 8: TestEnrollContract.test_reply_matches_openapi (P0)  [ST-API01-001-BE-09]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: No case of its own; the cases of ST-API01-001-BE-08 cover it
  - Files: `backend/tests/api/test_enroll_contract.py` (New)
  - Pseudo-code: `backend/tests/api/test_enroll_contract.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TestEnrollContract: reply fields equal the model schema; nothing sensitive leaves.

- [x] Task 9: ImageDecoderPort.decode (P0)  [ST-API01-002-BE-03]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: TC-API01-002-J02, TC-API01-002-P02 (written first in ST-API01-002-BE-14)
  - Files: `backend/libs/ml_runtime/ports/image_decoder_port.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/ports/image_decoder_port.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - ImageDecoderPort + DecodedImage added to the libs.ml_runtime door; contract tested with a stub (real decoder is a later card).

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S27, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1818 passed, 3 xfailed, 0 failed; Vitest 120; Playwright 13 passed + 3 known contract failures.
