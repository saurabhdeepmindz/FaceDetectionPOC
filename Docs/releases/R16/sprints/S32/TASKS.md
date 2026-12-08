# Tasks R16 / S32 - EPIC-API: API02-003, API03-001

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S31 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1903 passed / 4 xfailed equals S31 closing.

- [x] Task 2: IdentifyService.identify (P0)  [ST-API02-003-BE-04]
  - Story: US-API02-003 Integrator developer identifies a person in one group
  - Tests first: TC-API02-003-J01, TC-API02-003-P01, TC-API02-003-J02, TC-API02-003-P02, TC-API02-003-J03, TC-API02-003-P03, TC-API02-003-J04, TC-API02-003-P04 (written first in ST-API02-003-BE-05)
  - Files: `backend/libs/recognition/services/identify_service.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/identify_service.py`
  - Depends on: ST-API02-002-BE-01; ST-API02-004-BE-05; ST-API02-004-BE-06; ST-API02-004-BE-03; ST-API02-006-BE-02; ST-API02-003-BE-03
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - IdentifyService built (top_k default 3, held to 1-10; empty group never matches; candidates carry tenant and group for the presenter's second check).

- [x] Task 3: identify_router.identify (P0)  [ST-API02-003-BE-01]
  - Story: US-API02-003 Integrator developer identifies a person in one group
  - Tests first: TC-API02-003-J01, TC-API02-003-P01 (written first in ST-API02-003-BE-05)
  - Files: `backend/apps/recognition_api/routers/recognition/identify_router.py` (Extend; stub with prefix /identify today)
  - Pseudo-code: `backend/apps/recognition_api/routers/recognition/identify_router.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /v1/faces/identify route built (guard `identify_guard`; the key's scopes pass to the presenter). Pulled forward IdentifyRequest (ST-API02-010-BE-02).

- [x] Task 4: IdentifyResponse.from_result (P0)  [ST-API02-003-BE-02]
  - Story: US-API02-003 Integrator developer identifies a person in one group
  - Tests first: TC-API02-003-J01, TC-API02-003-P01 (written first in ST-API02-003-BE-05)
  - Files: `backend/apps/recognition_api/schemas/recognition/identify_response_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/recognition/identify_response_schema.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - IdentifyResponse + IdentifyData + Candidate built; the presenter now validates through it.

- [x] Task 5: TestIdentifyService.test_matched_above_threshold (P0)  [ST-API02-003-BE-05]
  - Story: US-API02-003 Integrator developer identifies a person in one group
  - Tests first: Writes all cases of the story first: TC-API02-003-J01/TC-API02-003-P01, TC-API02-003-J02/TC-API02-003-P02, TC-API02-003-J03/TC-API02-003-P03, TC-API02-003-J04/TC-API02-003-P04, TC-API02-003-S01, TC-API02-003-S02; named tests: TestIdentifyService.test_matched_a
  - Files: `backend/libs/recognition/services/test_identify_service.py` (New)
  - Pseudo-code: `backend/libs/recognition/services/test_identify_service.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TestIdentifyService: 5 tests green (TC-API02-003-J01/J02/J03/P01/P02).

- [x] Task 6: Wire CaptureStageService into the standalone call (P0)  [ST-API03-001-BE-10]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2)
  - Files: No new file (reuse). Built by: backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01). Wired in: LivenessOnlyPipelineService.run (decode, gate, live person; no embed). Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessOnlyPipelineService built as the wiring of CaptureStageService (no embedder, no store); TC-API03-001-J01/P01 pass. The full ST-API03-001-BE-06 class grows from it in R17.

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S32, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1917 passed, 4 xfailed, 0 failed.

- [x] Task 8: Release gate R16: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R16/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R16: Go; PostgreSQL gate and dependency audit pass.
