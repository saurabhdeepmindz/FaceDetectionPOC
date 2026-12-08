# Tasks R14 / S28 - EPIC-API: API01-002, API01-003, API01-004

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S27 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1818 passed / 3 xfailed equals S27 closing.

- [x] Task 2: PresenceGatePort.assess (P0)  [ST-API01-002-BE-06]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 (written first in ST-API01-002-BE-14)
  - Files: `backend/libs/pipeline/ports/presence_gate_port.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/presence_gate_port.py`
  - Depends on: ST-API01-002-BE-12
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PresenceGatePort, GateProfile, GateVerdict built.

- [x] Task 3: GateProfilePolicy.enrol_profile (P0)  [ST-API01-002-BE-12]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J03, TC-API01-002-P03 (written first in ST-API01-002-BE-14)
  - Files: `backend/libs/pipeline/policies/gate_profile_policy.py` (New)
  - Pseudo-code: `backend/libs/pipeline/policies/gate_profile_policy.py`
  - Depends on: ST-API01-002-BE-06
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateProfilePolicy.enrol_profile built (20 % / 80 px / sharpness 45 / brightness 38-225 / second face 20 %; centre and head limits are working values).

- [x] Task 4: LivePersonPort.consume_challenge (P0)  [ST-API01-003-BE-01]
  - Story: US-API01-003 Integrator developer is stopped from enrolling a photo of a photo or a phone screen
  - Tests first: TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02 (written first in ST-API01-003-BE-06)
  - Files: `backend/libs/pipeline/ports/live_person_port.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/live_person_port.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivePersonPort + LiveVerdict built.

- [x] Task 5: CaptureStageService.run (P0)  [ST-API01-002-BE-11]
  - Story: US-API01-002 Integrator developer gets a clear reason when a photo is not good enough
  - Tests first: TC-API01-002-J01, TC-API01-002-P01, TC-API01-002-J02, TC-API01-002-P02, TC-API01-002-J03, TC-API01-002-P03, TC-API01-002-J04, TC-API01-002-P04 (written first in ST-API01-002-BE-14)
  - Files: `backend/libs/pipeline/services/capture_stage_service.py` (New)
  - Pseudo-code: `backend/libs/pipeline/services/capture_stage_service.py`
  - Depends on: ST-API01-003-BE-01; ST-API01-002-BE-03; ST-API01-002-BE-12; ST-API01-002-BE-06
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-17 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CaptureStageService built; a gate naming a missing photo is refused; 9 tests (TC-API01-002 J01-J04, P01-P04).

- [x] Task 6: PolicyReaderPort.read (P0)  [ST-API01-003-BE-03]
  - Story: US-API01-003 Integrator developer is stopped from enrolling a photo of a photo or a phone screen
  - Tests first: TC-API01-003-J02, TC-API01-003-P02 (written first in ST-API01-003-BE-06)
  - Files: `backend/libs/pipeline/ports/policy_reader_port.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/policy_reader_port.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PolicyReaderPort + TenantCheckPolicy built.

- [x] Task 7: EnrolRequirementPolicy.effective (P0)  [ST-API01-003-BE-05]
  - Story: US-API01-003 Integrator developer is stopped from enrolling a photo of a photo or a phone screen
  - Tests first: TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02, TC-API01-003-S01 (written first in ST-API01-003-BE-06)
  - Files: `backend/libs/pipeline/policies/enrol_requirement_policy.py` (New)
  - Pseudo-code: `backend/libs/pipeline/policies/enrol_requirement_policy.py`
  - Security: A01, A04 · AC-SEC-API-01-14 · The server decides the liveness requirement; the caller's flag can only make checks stricter / A caller cannot switch a check off or send fewer photos than the tenant policy needs
  - Depends on: ST-API01-003-BE-03
  - Acceptance: the security test `S01` of `AC-SEC-API-01-14` passes, and `@owasp A01, A04 AC-SEC-API-01-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - EnrolRequirementPolicy built; TC-API01-003-S01 passes.

- [x] Task 8: FaceEmbedderPort.embed (P0)  [ST-API01-004-BE-01]
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02 (written first in ST-API01-004-BE-12)
  - Files: `backend/libs/ml_runtime/ports/face_embedder_port.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/ports/face_embedder_port.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FaceEmbedderPort + FaceEmbedding built and added to the libs.ml_runtime door.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S28, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1833 passed, 3 xfailed, 0 failed.

- [x] Task 10: Release gate R14: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R14/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R14: Go; PostgreSQL gate and dependency audit pass.
