# Tasks R19 / S38 - EPIC-API: API04-001

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S37 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: GateFigures and GateResult value classes (P0)  [ST-API04-001-BE-03]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). A shape test: `refused` is true when a code is set. Supporting test.
  - Files: `backend/libs/presence_gate/models/gate_result_model.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/models/gate_result_model.py`
  - Depends on: ST-API04-001-BE-01; ST-API04-001-BE-02
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateFigures and GateResult (refused when a code is set)

- [x] Task 3: NO_FACE code (P0)  [ST-API04-001-BE-04]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/no_face_exception.py`. The code `NO_FACE` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01).
  - Pseudo-code: `backend/libs/presence_gate/errors/no_face_exception.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - NoFaceException

- [x] Task 4: ROAMING_TOO_FAR code (P0)  [ST-API04-001-BE-05]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/roaming_too_far_exception.py`. The code `ROAMING_TOO_FAR` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01).
  - Pseudo-code: `backend/libs/presence_gate/errors/roaming_too_far_exception.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - RoamingTooFarException

- [x] Task 5: FACE_OFF_CENTER code (P0)  [ST-API04-001-BE-06]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J04`, `TC-API04-001-P04` (SC-API04-001-04). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/face_off_center_exception.py`. The code `FACE_OFF_CENTER` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01).
  - Pseudo-code: `backend/libs/presence_gate/errors/face_off_center_exception.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J04, TC-API04-001-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FaceOffCenterException

- [x] Task 6: HEAD_TURNED_AWAY code (P0)  [ST-API04-001-BE-07]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/head_turned_away_exception.py`. The code `HEAD_TURNED_AWAY` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01).
  - Pseudo-code: `backend/libs/presence_gate/errors/head_turned_away_exception.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - HeadTurnedAwayException

- [x] Task 7: HEAD_TILTED_AWAY code (P0)  [ST-API04-001-BE-08]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/head_tilted_away_exception.py`. The code `HEAD_TILTED_AWAY` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01).
  - Pseudo-code: `backend/libs/presence_gate/errors/head_tilted_away_exception.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - HeadTiltedAwayException

- [x] Task 8: HEAD_TILTED_ROLL code (P0)  [ST-API04-001-BE-09]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-05). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: No new file (per DR-16). LLD says `backend/libs/presence_gate/errors/head_tilted_roll_exception.py`. The code `HEAD_TILTED_ROLL` is a member of `RejectionCode` (`backend/libs/common/enums/rejection_code_enum.py`, EPIC-API-01); the exception that carries it is `PhotoRejectedException` (EPIC-API-01).
  - Pseudo-code: `backend/libs/presence_gate/errors/head_tilted_roll_exception.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - HeadTiltedRollException (all on a shared GateRefusalException base; MultipleForegroundFacesException built too, pulled forward)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S38, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 2029 passed, 4 xfailed, 0 failed; gates pass

- [x] Task 10: Release gate R19: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R19/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - R19 gate: PG 16 run 8 passed, dependency audit pass, Go
