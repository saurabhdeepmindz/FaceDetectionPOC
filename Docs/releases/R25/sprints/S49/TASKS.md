# Tasks R25 / S49 - EPIC-API: API02-005, API02-006, API02-007

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S48 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: TestActiveOnly.test_deactivated_never_recognised (P0)  [ST-API02-005-BE-02]
  - Story: US-API02-005 Integrator developer is sure a deactivated employee is never recognised
  - Tests first: Writes all cases of the story first: TC-API02-005-J01/TC-API02-005-P01; named tests: TestActiveOnly.test_deactivated_never_recognised
  - Files: `backend/libs/recognition/services/test_active_only.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/test_active_only.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: RecognitionSettings (P0)  [ST-API02-006-BE-01]
  - Story: US-API02-006 Integrator developer gets the decision in the same call, with the threshold named
  - Tests first: TC-API02-006-J03, TC-API02-006-P03 (written first in ST-API02-006-BE-03)
  - Files: `backend/config/recognition.py` (New)
  - Pseudo-code: `backend/config/recognition.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: ProcessingTimeMiddleware.dispatch (P0)  [ST-API02-007-BE-01]
  - Story: US-API02-007 Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal
  - Tests first: TC-API02-007-J01, TC-API02-007-P01 (written first in ST-API02-007-BE-02)
  - Files: `backend/apps/recognition_api/middleware/processing_time_middleware.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/middleware/processing_time_middleware.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Regression and close of the sprint: re-run every test of S01 to S49, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
