# Tasks R27 / S53 - EPIC-API: API02-015, API02-016, API02-017

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S52 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: FakeAttendanceSystem.record (P0)  [ST-API02-015-IN-02]
  - Story: US-API02-015 Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system
  - Tests first: TC-API02-015-P02, TC-API02-015-E02 (written first in ST-API02-015-IN-01)
  - Files: `backend/tests/api/attendance_fakes.py` (New)
  - Pseudo-code: `backend/tests/api/attendance_fakes.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: TestTerminalJourney.test_result_in_same_call_no_later_message (P0)  [ST-API02-015-IN-03]
  - Story: US-API02-015 Terminal operator gets the result at the gate and ABC's attendance stays in ABC's system
  - Tests first: TC-API02-015-P01, TC-API02-015-E01, TC-API02-015-P02, TC-API02-015-E02 (written first in ST-API02-015-IN-01)
  - Files: `backend/tests/e2e/test_terminal_result_journey.py` (New)
  - Pseudo-code: `backend/tests/e2e/test_terminal_result_journey.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: TestTenantBoundaryRecognition (P0)  [ST-API02-016-IN-01]
  - Story: US-API02-016 Security reviewer runs the key, tenant and search-boundary tests on verify and identify
  - Tests first: Writes all cases of the story first: TC-API02-016-S01, TC-API02-016-S02, TC-API02-016-S03, TC-API02-016-S04, TC-API02-016-S05, TC-API02-016-S06; named tests: TestTenantBoundaryRecognition (two tenants, identical embedding, RLS check, ID probing)
  - Files: `backend/tests/security/test_tenant_boundary_recognition.py` (New)
  - Pseudo-code: `backend/tests/security/test_tenant_boundary_recognition.py`
  - Security: A01, A07 · AC-SEC-API-02-01 · Proved by security test TC-API02-016-S01: given no key, an unknown key, a revoked key or only a console cookie, when verify or identify is called, then 401 is returned, no image is processed and no search is ma
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-02-01` and `S02` of `AC-SEC-API-02-02` and `S03` of `AC-SEC-API-02-03` and `S04` of `AC-SEC-API-02-15` and `S05` of `AC-SEC-API-02-16` and `S06` of `AC-SEC-API-02-20` is real, runs in the security suite and passes; every test case of this story is written, firs Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: TestFarFrrApcerBpcer.test_curves_on_labelled_set (P0)  [ST-API02-017-IN-01]
  - Story: US-API02-017 Test engineer measures speed, search time and accuracy of the two routes
  - Tests first: Writes all cases of the story first: TC-API02-017-P01/TC-API02-017-E01, TC-API02-017-P02/TC-API02-017-E02; named tests: TestFarFrrApcerBpcer.test_curves_on_labelled_set
  - Files: `backend/tests/accuracy/test_far_frr_apcer_bpcer.py` (New)
  - Pseudo-code: `backend/tests/accuracy/test_far_frr_apcer_bpcer.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: TestSearchRecall.test_recall_99_and_under_5ms_at_100k (P0)  [ST-API02-017-IN-02]
  - Story: US-API02-017 Test engineer measures speed, search time and accuracy of the two routes
  - Tests first: TC-API02-017-P01, TC-API02-017-E01, TC-API02-017-P02, TC-API02-017-E02 (written first in ST-API02-017-IN-01)
  - Files: `backend/tests/api/test_search_recall.py` (New)
  - Pseudo-code: `backend/tests/api/test_search_recall.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: VerifyIdentifyUser (P0)  [ST-API02-017-IN-03]
  - Story: US-API02-017 Test engineer measures speed, search time and accuracy of the two routes
  - Tests first: No case of its own; the cases of ST-API02-017-IN-01 cover it
  - Files: `backend/tests/load/locustfile.py` (New)
  - Pseudo-code: `backend/tests/load/locustfile.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: add (P0)  [ST-API02-017-IN-04]
  - Story: US-API02-017 Test engineer measures speed, search time and accuracy of the two routes
  - Tests first: No case of its own; the cases of ST-API02-017-IN-01 cover it
  - Files: `backend/tests/data/datasets.json` (Extend; exists; also extended by EPIC-API-01)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S53, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
