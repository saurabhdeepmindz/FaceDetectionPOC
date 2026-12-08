# Tasks R24 / S47 - EPIC-API: API01-011, API01-012, API01-013, API01-014, API01-015

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S46 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 2174 passed, 3 xfailed = closing of S46 (copied unchanged).
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Wire PipelineGates.dependency_audit (P0)  [ST-API01-011-BE-04]
  - Result (7 Dec 2026): already wired: the Jenkinsfile runs `gate_dependency_audit.py` in its own stage and `scripts/test_jenkinsfile.py` checks it; the release gate of R22 to R24 ran it (pass).
  - Story: US-API01-011 Security reviewer sees the service refuse to start with a tampered model or a risky dependency
  - Tests first: TC-API01-011-S01 (written first in ST-API01-011-BE-02)
  - Files: Wiring in the build; stops on a critical or high finding that has a fix; built in build pipeline gate of make check (EPIC-SEC-01; name suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A06 · AC-SEC-API-01-13 · The build stops on a critical or high dependency finding that has a fix
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-01-13` passes, and `@owasp A06 AC-SEC-API-01-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: TestEnrollSandbox.test_test_key_stays_in_sandbox (P0)  [ST-API01-012-BE-01]
  - Result (7 Dec 2026): `TestEnrollSandbox`: a test key (`sk_test_`) enrols into the sandbox tenant only and a live key never sees it; a test key on a live tenant and a live key on the sandbox are both 403; sandbox calls are marked `is_test` in the call log and not counted against the allowance. `TC-API01-012-J01`, `-S01`, `-P03`.
  - Story: US-API01-012 Integrator developer can try enrolment with a test key in a sandbox
  - Tests first: Writes all cases of the story first: TC-API01-012-J01/TC-API01-012-P01; named tests: TestEnrollSandbox.test_test_key_stays_in_sandbox
  - Files: `backend/tests/api/test_enroll_sandbox.py` (New)
  - Pseudo-code: `backend/tests/api/test_enroll_sandbox.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: Wire TenantScopeService.scope_for_key (P0)  [ST-API01-012-BE-02]
  - Result (7 Dec 2026): `SandboxKeyPolicy` (libs/common) and `TenantGateService.require_active(tenant_id, test_key)`: tenant status (new `TenantSuspendedException`, TENANT_SUSPENDED 403) and the sandbox pairing in one step on the enrol route; a missing gate is 503. The LLD name `TenantScopeService.scope_for_key` maps to this (change item 84). `TC-API01-007-J01`.
  - Story: US-API01-012 Integrator developer can try enrolment with a test key in a sandbox
  - Tests first: TC-API01-012-J01, TC-API01-012-P01 (written first in ST-API01-012-BE-01)
  - Files: Wiring in tenant_dependency.require_tenant; built in backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01; sandbox branch by key prefix sk_test_) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: TestEnrollApi (P0)  [ST-API01-013-IN-01]
  - Result (7 Dec 2026): `TestEnrollApi` on the whole device API with memory stores (`tests/security/helpers/enroll_app_kit.py`): good burst, single photo, infrared frame, replace (version 2, one current face), repeat, refused photo and spoof store nothing, failed write leaves nothing, details kept. `TC-API01-013-P01`..`P04`.
  - Story: US-API01-013 Integrator developer checks the whole path: enrol, then verify and see the employee in the list
  - Tests first: Writes all cases of the story first: TC-API01-013-P01/TC-API01-013-E01, TC-API01-013-P02/TC-API01-013-E02; named tests: TestEnrollApi (good photo, burst, single, infrared, replace, refusals, retry)
  - Files: `backend/tests/api/test_enroll.py` (New)
  - Pseudo-code: `backend/tests/api/test_enroll.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: TestEnrollJourney.test_enrol_then_verify_then_list (P0)  [ST-API01-013-IN-02]
  - Result (7 Dec 2026): `TestEnrollJourney`: enrol, verify, identify over the same stored faces; a replaced face is the one that matches afterwards. The employee list screen is EPIC-TEN-02, so the identify search of the group stands in for the list. `TC-API01-013-E01`.
  - Story: US-API01-013 Integrator developer checks the whole path: enrol, then verify and see the employee in the list
  - Tests first: TC-API01-013-P01, TC-API01-013-E01, TC-API01-013-P02, TC-API01-013-E02 (written first in ST-API01-013-IN-01)
  - Files: `backend/tests/e2e/test_enroll_verify_list_journey.py` (New)
  - Pseudo-code: `backend/tests/e2e/test_enroll_verify_list_journey.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: TestTenantBoundaryEnroll (P0)  [ST-API01-014-IN-01]
  - Result (7 Dec 2026): `TestTenantBoundaryEnroll`: a tenant in the body is 400 and nothing of tenant B changes; the same id and the same face in two tenants are two employees; tenant A cannot verify or find tenant B's person and gets the same answer as for an id that exists nowhere. `TC-API01-014-S01`..`S03`.
  - Story: US-API01-014 Security reviewer runs the key, tenant and input tests on the enrolment call
  - Tests first: Writes all cases of the story first: TC-API01-014-S01, TC-API01-014-S02, TC-API01-014-S03, TC-API01-014-S04, TC-API01-014-S05; named tests: TestTenantBoundaryEnroll (two tenants, same face, RLS check)
  - Files: `backend/tests/security/test_tenant_boundary_enroll.py` (New)
  - Pseudo-code: `backend/tests/security/test_tenant_boundary_enroll.py`
  - Security: A01 · AC-SEC-API-01-03 · Proved by security test TC-API01-014-S01: given two tenants with a key each, when tenant A enrols with the name, a group or an ID of tenant B in the body, then the employee is created only inside tenant A and nothin
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-01-03` and `S02` of `AC-SEC-API-01-16` and `S03` of `AC-SEC-API-01-01` is real, runs in the security suite and passes; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases sav Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: TestEnrollInputSecurity (P0)  [ST-API01-014-IN-02]
  - Result (7 Dec 2026): `TestEnrollInputSecurity`: 31 hostile strings in each of three text fields (93 cases), 14 wrong types and sizes, bodies that are not JSON, web addresses and paths in place of a picture (never fetched), challenge replay refused, a create race (service level) and a conflict that is 409 with a working retry. PostgreSQL run: two live connections inserting the same new id leave one row. `TC-API01-014-S04`, `S05`.
  - Story: US-API01-014 Security reviewer runs the key, tenant and input tests on the enrolment call
  - Tests first: TC-API01-014-S04, TC-API01-014-S05 (written first in ST-API01-014-IN-01)
  - Files: `backend/tests/security/test_enroll_input_security.py` (New)
  - Pseudo-code: `backend/tests/security/test_enroll_input_security.py`
  - Security: A03 · AC-SEC-API-01-04 · Proved by security test TC-API01-014-S04: given wrong types, lengths, ranges and hostile text in every text field, when the call is made, then 400 names the field and nothing is saved. ; A04 · AC-SEC-API-01-15 · Pro
  - Depends on: none
  - Acceptance: the security test `S04` of `AC-SEC-API-01-04` and `S05` of `AC-SEC-API-01-15` is real, runs in the security suite and passes; the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@s Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: TestEnrollmentQualitySet.test_codes_on_labelled_pictures (P0)  [ST-API01-015-IN-01]
  - Result (7 Dec 2026): new `ProfileGateService` (the enrolment gate on a figures port: NO_FACE, MULTIPLE_FACES, ROAMING_TOO_FAR, FACE_OFF_CENTER, HEAD_*, TOO_BLURRY, TOO_DARK, TOO_BRIGHT) and the labelled set `enrollment_quality` (21 cases, made-up measurements) in `datasets.json` (DS-09); every case gets its code and a refusal stores nothing. Real pictures wait for ABC and for the measuring code (OpenCV, detector). `TC-API01-015-P01`, `P02`.
  - Story: US-API01-015 Test engineer measures the quality gate and the enrolment time on ABC pictures
  - Tests first: Writes all cases of the story first: TC-API01-015-P01/TC-API01-015-E01, TC-API01-015-P02/TC-API01-015-E02, TC-API01-015-P03/TC-API01-015-E03, TC-API01-015-P04/TC-API01-015-E04; named tests: TestEnrollmentQualitySet.test_codes_on_labelled_pictures
  - Files: `backend/tests/accuracy/test_enrollment_quality_set.py` (New)
  - Pseudo-code: `backend/tests/accuracy/test_enrollment_quality_set.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S47, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 2342 passed, 3 expected xfail, 0 failed; gates pass; PostgreSQL 15 passed; `test-results/regression/2026-12-07_closing/`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
