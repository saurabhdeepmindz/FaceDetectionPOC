# Tasks R27 / S54 - EPIC-API: API03-002, API03-004, API03-005

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S53 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: MiniFASNet live-person back-end (P0)  [ST-API03-002-BE-08]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J03`, `TC-API03-002-P03` (AC-US-API03-002-01, AC-US-API03-002-03). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2)
  - Files: `backend/libs/ml_runtime/services/minifasnet_live_person_service.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/services/minifasnet_live_person_service.py`
  - Depends on: ST-API03-002-BE-01
  - Acceptance: the cases TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J03, TC-API03-002-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: OpenCV burst signals back-end (P0)  [ST-API03-002-BE-09]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J03`, `TC-API03-002-P03` (AC-US-API03-002-01, AC-US-API03-002-03). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2)
  - Files: `backend/libs/ml_runtime/services/opencv_burst_signals_service.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/services/opencv_burst_signals_service.py`
  - Depends on: ST-API03-002-BE-02
  - Acceptance: the cases TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J03, TC-API03-002-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: Unit tests of the burst service (P0)  [ST-API03-002-BE-10]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: Write first, from the criteria, as failing placeholders: `TC-API03-002-C01`, `TC-API03-002-J01`, `TC-API03-002-J02`, `TC-API03-002-J03`, `TC-API03-002-J04`, `TC-API03-002-P01`, `TC-API03-002-P02`, `TC-API03-002-P03`, `TC-API03-002-P04`. Files: J cases in `back
  - Files: `backend/libs/liveness/services/test_burst_liveness_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/test_burst_liveness_service.py`
  - Depends on: ST-API03-002-BE-05; ST-API03-002-BE-04
  - Acceptance: every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Unit tests of the single-photo check (P0)  [ST-API03-004-BE-02]
  - Story: US-API03-004 Integrator developer can still use a single photo when the terminal cannot send a burst
  - Tests first: Write first, from the criteria, as failing placeholders: `TC-API03-004-C01`, `TC-API03-004-J01`, `TC-API03-004-J02`, `TC-API03-004-J03`, `TC-API03-004-P01`, `TC-API03-004-P02`, `TC-API03-004-P03`. Files: J cases in `backend/libs/liveness/services/test_single_p
  - Files: `backend/libs/liveness/services/test_single_photo_liveness_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/test_single_photo_liveness_service.py`
  - Depends on: ST-API03-004-BE-01; ST-API03-002-BE-04
  - Acceptance: every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: OpenCV infrared statistics back-end (P0)  [ST-API03-005-BE-03]
  - Story: US-API03-005 Integrator developer can add an infrared image where the device has one
  - Tests first: `TC-API03-005-J01`, `TC-API03-005-P01`, `TC-API03-005-J02`, `TC-API03-005-P02` (AC-US-API03-005-01, AC-US-API03-005-02). Written in the files named by the test-pack card `ST-API03-005-BE-04` (see section 2)
  - Files: `backend/libs/ml_runtime/services/opencv_infrared_stats_service.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/services/opencv_infrared_stats_service.py`
  - Depends on: ST-API03-005-BE-01
  - Acceptance: the cases TC-API03-005-J01, TC-API03-005-P01, TC-API03-005-J02, TC-API03-005-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S54, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 8: Release gate R27: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R27/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
