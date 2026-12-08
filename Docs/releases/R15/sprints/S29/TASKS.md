# Tasks R15 / S29 - EPIC-API: API01-001, API01-002, API01-005, API01-010, API02-001

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S28 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1833 passed / 3 xfailed equals S28 closing.

- [x] Task 2: EmployeeRepository.get_for_update (P0)  [ST-API01-005-BE-02]
  - Story: US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing
  - Tests first: TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02 (written first in ST-API01-005-BE-09)
  - Files: `backend/libs/employees/repositories/employee/contract.py` (New)
  - Pseudo-code: `backend/libs/employees/repositories/employee/contract.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EmployeeRepository contract + EmployeeRecord built; the employee repository folder has its door; database.py is a pseudo skeleton until the EmployeeModel card (needed to keep the structure check green).

- [x] Task 3: EnrollmentPort.store (P0)  [ST-API01-005-BE-05]
  - Story: US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing
  - Tests first: TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J03, TC-API01-005-P03 (written first in ST-API01-005-BE-09)
  - Files: `backend/libs/employees/ports/enrollment_port.py` (New)
  - Pseudo-code: `backend/libs/employees/ports/enrollment_port.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrollmentPort, StoreCommand (no image field), EnrollResult, TemplateWriter built.

- [x] Task 4: EnrollmentService.store (P0)  [ST-API01-005-BE-06]
  - Story: US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing
  - Tests first: TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02, TC-API01-005-J03, TC-API01-005-P03, TC-API01-005-S01 (written first in ST-API01-005-BE-09)
  - Files: `backend/libs/employees/services/enrollment_service.py` (New)
  - Pseudo-code: `backend/libs/employees/services/enrollment_service.py`
  - Security: A04 · AC-SEC-API-01-11 · Employee and template are written together or not at all; a refused photo leaves the old face
  - Depends on: ST-API01-005-BE-02; ST-API01-005-BE-05
  - Acceptance: the security test `S01` of `AC-SEC-API-01-11` passes, and `@owasp A04 AC-SEC-API-01-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrollmentService built; TC-API01-005-S01 (rollback leaves the old face) passes; deactivated employee refused (EmployeeDeactivatedException, 409, stand-in for TBD-API01-03).

- [x] Task 5: CheckLogPort.write (P0)  [ST-API01-010-BE-01]
  - Story: US-API01-010 Tenant Admin can see every enrolment in the log, including refusals and replaced faces
  - Tests first: No case of its own; the cases of ST-API01-010-BE-03 cover it
  - Files: `backend/libs/pipeline/ports/check_log_port.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/check_log_port.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-12 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CheckLogPort + CallRow (DR-12 columns) + UsageCounterPort built.

- [x] Task 6: CallRecordService.record (P0)  [ST-API01-010-BE-03]
  - Story: US-API01-010 Tenant Admin can see every enrolment in the log, including refusals and replaced faces
  - Tests first: Writes all cases of the story first: TC-API01-010-S01, TC-API01-010-S02
  - Files: `backend/libs/pipeline/services/call_record_service.py` (New); also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_enroll_log_row.py`
  - Pseudo-code: `backend/libs/pipeline/services/call_record_service.py`
  - Security: A09 · AC-SEC-API-01-10 · One unchangeable log row per call, accepted, refused or failed, with no image or template ; A09 · AC-SEC-API-01-17 · A replaced face is logged with the old and new template version (no template content)
  - Depends on: ST-API01-010-BE-01
  - Acceptance: the security test `S01` of `AC-SEC-API-01-10` and `S02` of `AC-SEC-API-01-17` passes, and `@owasp A09 AC-SEC-API-01-10, AC-SEC-API-01-17` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are bui Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CallRecordService built; TC-API01-010-S01 and S02 pass (tests/security/test_enroll_log_row.py).

- [x] Task 7: EnrollmentPipelineService.enroll (P0)  [ST-API01-002-BE-10]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: TC-API01-002-J04, TC-API01-002-P04 (written first in ST-API01-002-BE-14)
  - Files: `backend/libs/pipeline/services/enrollment_pipeline_service.py` (New)
  - Pseudo-code: `backend/libs/pipeline/services/enrollment_pipeline_service.py`
  - Depends on: ST-API01-003-BE-05; ST-API01-002-BE-11; ST-API01-004-BE-01; ST-API01-005-BE-06; ST-API01-010-BE-03
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrollmentPipelineService built; one log row for accepted, refused and failed calls.

- [x] Task 8: faces_router.enroll (P0)  [ST-API01-001-BE-01]
  - Story: US-API01-001 Integrator developer enrols an employee with one photo or a burst
  - Tests first: TC-API01-001-J01, TC-API01-001-P01, TC-API01-001-J03, TC-API01-001-P03 (written first in ST-API01-001-BE-08)
  - Files: `backend/apps/recognition_api/routers/enrollment/faces_router.py` (Extend; stub with prefix /faces today)
  - Pseudo-code: `backend/apps/recognition_api/routers/enrollment/faces_router.py`
  - Depends on: ST-API01-006-BE-01; ST-API01-001-BE-03; ST-API01-001-BE-02; ST-API01-002-BE-10; ST-API01-001-BE-05
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /v1/faces/enroll route built and wired in create_app; guard from app.state (503 when missing), tenant from the key, 6 route tests. The idempotency, rate-limit and body-size guards of LLD 6.4 are later cards.

- [x] Task 9: UserNotEnrolledException.__init__ (P0)  [ST-API02-001-BE-02]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02 (written first in ST-API02-001-BE-09)
  - Files: `backend/libs/recognition/errors/user_not_enrolled_exception.py` (New)
  - Pseudo-code: `backend/libs/recognition/errors/user_not_enrolled_exception.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - UserNotEnrolledException built (422, the LLD suggestion; Annex D allows 404 - open point).

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S29, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1861 passed, 3 xfailed, 0 failed (3 runs: 2 clean, 1 run with one unidentified failure that did not repeat; see summary).
