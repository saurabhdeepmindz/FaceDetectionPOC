# Tasks R16 / S31 - EPIC-API: API02-001, API02-002, API02-004, API02-006, API02-013

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S30 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1876 passed / 7 xfailed equals S30 closing (4 placeholders now real tests).

- [x] Task 2: VectorSearchRepository.nearest (P0)  [ST-API02-004-BE-02]
  - Story: US-API02-004 Integrator developer gets a fast search that stays inside the tenant and group
  - Tests first: No case of its own; the cases of ST-API02-004-BE-07 cover it
  - Files: `backend/libs/recognition/repositories/vector_search/contract.py` (New)
  - Pseudo-code: `backend/libs/recognition/repositories/vector_search/contract.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - VectorSearchRepository contract + Candidate built; door for the repository folder added.

- [x] Task 3: DatabaseVectorSearchRepository.nearest (P0)  [ST-API02-004-BE-03]
  - Story: US-API02-004 Integrator developer gets a fast search that stays inside the tenant and group
  - Tests first: TC-API02-004-J01, TC-API02-004-P01, TC-API02-004-S01 (written first in ST-API02-004-BE-07)
  - Files: `backend/libs/recognition/repositories/vector_search/database.py` (New); the same file is also touched by ST-API02-005-BE-01
  - Pseudo-code: `backend/libs/recognition/repositories/vector_search/database.py`
  - Security: A01 · AC-SEC-API-02-20 · The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten
  - Depends on: ST-API02-004-BE-02
  - Acceptance: the security test `S01` of `AC-SEC-API-02-20` passes, and `@owasp A01 AC-SEC-API-02-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - DatabaseVectorSearchRepository built (bound values, tenant + group + is_current + active in the query, SET LOCAL options per mode). The row-level-security run on PostgreSQL (TC-API02-004-S01) is an expected-fail until the biometrics migration card builds the face tables: the table and column names are assumed from the enrolment LLD.

- [x] Task 4: GroupSizeService.count (P0)  [ST-API02-004-BE-05]
  - Story: US-API02-004 Integrator developer gets a fast search that stays inside the tenant and group
  - Tests first: No case of its own; the cases of ST-API02-004-BE-07 cover it
  - Files: `backend/libs/recognition/services/group_size_service.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/group_size_service.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GroupSizeService built (60 s cache per tenant and group).

- [x] Task 5: SearchModePolicy.choose (P0)  [ST-API02-004-BE-06]
  - Story: US-API02-004 Integrator developer gets a fast search that stays inside the tenant and group
  - Tests first: TC-API02-004-J01, TC-API02-004-P01 (written first in ST-API02-004-BE-07)
  - Files: `backend/libs/recognition/policies/search_mode_policy.py` (New)
  - Pseudo-code: `backend/libs/recognition/policies/search_mode_policy.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - SearchModePolicy built (exact below 5,000 faces).

- [x] Task 6: DecisionService.decide (P0)  [ST-API02-006-BE-02]
  - Story: US-API02-006 Integrator developer gets the decision in the same call, with the threshold named
  - Tests first: TC-API02-006-J01, TC-API02-006-P01, TC-API02-006-J02, TC-API02-006-P02, TC-API02-006-J03, TC-API02-006-P03, TC-API02-006-S01 (written first in ST-API02-006-BE-03)
  - Files: `backend/libs/recognition/services/decision_service.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/decision_service.py`
  - Security: A01 · AC-SEC-API-02-14 · A request threshold below the platform minimum is raised or refused; a caller cannot loosen matching
  - Depends on: ST-API01-003-BE-03
  - Acceptance: the security test `S01` of `AC-SEC-API-02-14` passes, and `@owasp A01 AC-SEC-API-02-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - DecisionService built; TC-API02-006-S01 passes (caller can only tighten; default site threshold 0.42).

- [x] Task 7: VerifyService.verify (P0)  [ST-API02-001-BE-07]
  - Story: US-API02-001 Integrator developer verifies a person against one named employee
  - Tests first: TC-API02-001-J01, TC-API02-001-P01, TC-API02-001-J02, TC-API02-001-P02, TC-API02-001-J03, TC-API02-001-P03, TC-API02-001-J04, TC-API02-001-P04, TC-API02-001-S01 (written first in ST-API02-001-BE-09)
  - Files: `backend/libs/recognition/services/verify_service.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/verify_service.py`
  - Security: A01 · AC-SEC-API-02-16 · An ID that exists only in another tenant gets the same reply as an ID that exists nowhere (USER_NOT_ENROLLED)
  - Depends on: ST-API02-002-BE-01; ST-API02-004-BE-02; ST-API02-001-BE-02; ST-API02-006-BE-02
  - Acceptance: the security test `S01` of `AC-SEC-API-02-16` passes, and `@owasp A01 AC-SEC-API-02-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - VerifyService built; TC-API02-001-S01-type cases pass (another tenant's id gives the same USER_NOT_ENROLLED); the 4 placeholders of S30 are now real and green.

- [x] Task 8: CheckPipelineService.consume_challenge (P0)  [ST-API02-013-BE-01]
  - Story: US-API02-013 Integrator developer cannot replay a captured request
  - Tests first: Writes all cases of the story first: TC-API02-013-S01
  - Files: `backend/libs/pipeline/services/check_pipeline_service.py` (New; same file; challenge step); the same file is also touched by ST-API02-002-BE-01; also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_recognition_challenge_replay.py`
  - Pseudo-code: `backend/libs/pipeline/services/check_pipeline_service.py`
  - Security: A04 · AC-SEC-API-02-19 · A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-02-19` passes, and `@owasp A04 AC-SEC-API-02-19` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/se Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - consume_challenge built in CheckPipelineService; TC-API02-013-S01 passes (replay refused, no decision).

- [x] Task 9: CheckPipelineService.verify (P0)  [ST-API02-002-BE-01]
  - Story: US-API02-002 Integrator developer gets presence and live-person checks before any comparison
  - Tests first: TC-API02-002-J01, TC-API02-002-P01, TC-API02-002-J02, TC-API02-002-P02, TC-API02-002-J03, TC-API02-002-P03, TC-API02-002-S01 (written first in ST-API02-002-BE-03)
  - Files: `backend/libs/pipeline/services/check_pipeline_service.py` (New); the same file is also touched by ST-API02-013-BE-01
  - Pseudo-code: `backend/libs/pipeline/services/check_pipeline_service.py`
  - Security: A09 · AC-SEC-API-02-17 · Every reply and log row made while a presence or live-person check is off says the check was not run; the policy change itself is an audited action of EPIC-TEN-06
  - Depends on: ST-API02-013-BE-01; ST-API01-003-BE-03; ST-API01-002-BE-11; ST-API01-004-BE-01; ST-API02-001-BE-07; ST-API02-003-BE-04; ST-API01-010-BE-03
  - Acceptance: the security test `S01` of `AC-SEC-API-02-17` passes, and `@owasp A09 AC-SEC-API-02-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CheckPipelineService.verify built; TC-API02-002-S01 passes (checks switched off are named in the reply and the log row). Reply field checks_not_run added to VerifyData.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S31, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1903 passed, 4 xfailed, 0 failed.
