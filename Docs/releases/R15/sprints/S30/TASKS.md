# Tasks R15 / S30 - EPIC-API: API02-001, API02-003

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S29 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1861 passed / 3 xfailed equals S29 closing.

- [x] Task 2: verify_router.verify (P0)  [ST-API02-001-BE-04]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: TC-API02-001-J01, TC-API02-001-P01 (written first in ST-API02-001-BE-09)
  - Files: `backend/apps/recognition_api/routers/recognition/verify_router.py` (Extend; stub with prefix /verify today)
  - Pseudo-code: `backend/apps/recognition_api/routers/recognition/verify_router.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /v1/faces/verify route built (guard `verify_guard`, tenant from the key, non-match is HTTP 200). Pulled forward VerifyRequest (ST-API02-010-BE-01) and AppGuard so the route could be built.

- [x] Task 3: VerifyResponse.from_result (P0)  [ST-API02-001-BE-05]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: No case of its own; the cases of ST-API02-001-BE-09 cover it
  - Files: `backend/apps/recognition_api/schemas/recognition/verify_response_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/recognition/verify_response_schema.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - VerifyResponse + VerifyData built (outcome matched / not_matched).

- [x] Task 4: VerifyResponsePresenter.present (P0)  [ST-API02-001-BE-06]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J04, TC-API02-001-P04 (written first in ST-API02-001-BE-09)
  - Files: `backend/apps/recognition_api/presenters/verify_response_presenter.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/presenters/verify_response_presenter.py`
  - Security: A02 · AC-SEC-API-02-08 · No template, vector, photo, key secret or token in a reply, error or log line; the presenter builds the reply from named fields only
  - Depends on: none
  - Acceptance: the security test `TC-API02-012-S01` of `AC-SEC-API-02-08` passes, and `@owasp A02 AC-SEC-API-02-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - VerifyResponsePresenter built with _clamp; TC-API02-001-J04 / P04 pass.

- [x] Task 5: TestVerifyService.test_only_named_employee_compared (P0)  [ST-API02-001-BE-09]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: Writes all cases of the story first: TC-API02-001-J01/TC-API02-001-P01, TC-API02-001-J02/TC-API02-001-P02, TC-API02-001-J03/TC-API02-001-P03, TC-API02-001-J04/TC-API02-001-P04, TC-API02-001-S01; named tests: TestVerifyService.test_only_named_employee_compared;
  - Files: `backend/libs/recognition/services/test_verify_service.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/test_verify_service.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TestVerifyService written as 4 expected-fail placeholders; VerifyService is a later card (R16). Not green yet by design.

- [x] Task 6: TestRecognitionContract.test_reply_matches_openapi (P0)  [ST-API02-001-BE-10]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: No case of its own; the cases of ST-API02-001-BE-09 cover it
  - Files: `backend/tests/api/test_verify_identify_contract.py` (New)
  - Pseudo-code: `backend/tests/api/test_verify_identify_contract.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - Contract test for verify and identify replies: 8 tests pass.

- [x] Task 7: IdentifyResponsePresenter.present (P0)  [ST-API02-003-BE-03]
  - Story: US-API02-003 Integrator developer identifies a person in one group
  - Tests first: TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02 (written first in ST-API02-003-BE-05)
  - Files: `backend/apps/recognition_api/presenters/identify_response_presenter.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/presenters/identify_response_presenter.py`
  - Security: A01, A02 · AC-SEC-API-02-15 · The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0 / Similarity is clamped and no vector leaves the database or the server ; A01, A02 · AC-SEC-
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-02-15` and `S02` of `AC-SEC-API-02-18` passes, and `@owasp A01, A02 AC-SEC-API-02-15, AC-SEC-API-02-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - IdentifyResponsePresenter built; TC-API02-003-S01 / S02 pass (device key sees decision and match only; admin scope sees ranked candidates of its own tenant and group).

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S30, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1876 passed, 7 xfailed, 0 failed. The one unexplained failure seen in S29 was found: a random timing digit matched '0.5' in a leak check of test_enroll_log_row.py; fixed.

- [x] Task 9: Release gate R15: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R15/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R15: Go; PostgreSQL gate and dependency audit pass.
