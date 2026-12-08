# Tasks R22 / S44 - EPIC-API: API01-004, API01-005

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S43 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 2135 passed, 3 xfailed = closing of S43 (copied unchanged).
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: TestFaceTemplateRepository.test_one_current_per_employee (P0)  [ST-API01-004-BE-12]
  - Result (7 Dec 2026): built in S43 with the repository: one-current partial unique index, version per person, no photo column, tenant from the employee row, wrong vector size refused (8 tests).
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: Writes all cases of the story first: TC-API01-004-J01/TC-API01-004-P01, TC-API01-004-J02/TC-API01-004-P02, TC-API01-004-S01, TC-API01-004-S02; named tests: TestFaceTemplateRepository.test_one_current_per_employee; TestFaceTemplateRepository.test_no_photo_colum
  - Files: `backend/libs/employees/repositories/face_template/test_face_template_repository.py` (New)
  - Pseudo-code: `backend/libs/employees/repositories/face_template/test_face_template_repository.py`
  - Security: A02, A05 · AC-SEC-API-01-08 · Proved by security test TC-API01-004-S01: given any reply, error body, log line or trace of POST /v1/faces/enroll, when it is read, then it holds no photo, no face template, no key secret, no token and no stack
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-01-08` is real, runs in the security suite and passes; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from t Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: EmployeeModel (P0)  [ST-API01-005-BE-01]
  - Result (7 Dec 2026): built in S43 with the migration (`EmployeeModel`: unique tenant + group + outside id; `metadata` column, `attributes` attribute).
  - Story: US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing
  - Tests first: No case of its own; the cases of ST-API01-005-BE-09 cover it
  - Files: `backend/libs/employees/models/employee_model.py` (New)
  - Pseudo-code: `backend/libs/employees/models/employee_model.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: DatabaseEmployeeRepository.get_for_update (P0)  [ST-API01-005-BE-03]
  - Result (7 Dec 2026): `DatabaseEmployeeRepository`: `get_for_update` (FOR UPDATE, tenant + group + outside id), `create` (flush, duplicate -> conflict), `update_details` (locked, same tenant only); platform scope refused. 9 tests; door exports it.
  - Story: US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing
  - Tests first: TC-API01-005-J03, TC-API01-005-P03 (written first in ST-API01-005-BE-09)
  - Files: `backend/libs/employees/repositories/employee/database.py` (New)
  - Pseudo-code: `backend/libs/employees/repositories/employee/database.py`
  - Depends on: ST-API01-005-BE-02
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: DuplicateEmployeeException.__init__ (P0)  [ST-API01-005-BE-07]
  - Result (7 Dec 2026): `DuplicateEmployeeException` (DUPLICATE_EMPLOYEE, 409): two requests creating the same id at once; the loser is rolled back whole and may retry.
  - Story: US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing
  - Tests first: No case of its own; the cases of ST-API01-005-BE-09 cover it
  - Files: `backend/libs/employees/errors/duplicate_employee_exception.py` (New)
  - Pseudo-code: `backend/libs/employees/errors/duplicate_employee_exception.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S44, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 2144 passed, 3 expected xfail, 0 failed; gates pass; `test-results/regression/2026-12-07_closing/`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 7: Release gate R22: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R22/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (7 Dec 2026): release gate: see `R22/RELEASE.md`; PostgreSQL 16 up/down/up and 14 tests pass; dependency audit pass.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
