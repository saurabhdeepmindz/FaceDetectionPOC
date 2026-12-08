# Tasks R20 / S39 - EPIC-API: API04-001, API04-002, API04-003

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S38 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: FaceFiguresService (P0)  [ST-API04-001-BE-11]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-01, SC-API04-001-02, SC-API04-001-04, SC-API04-001-05). Written in the files named by t
  - Files: `backend/libs/presence_gate/services/face_figures_service.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/services/face_figures_service.py`
  - Depends on: ST-API04-001-BE-02; ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD d Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FaceFiguresService: height and centre offset in percent of the frame, area

- [x] Task 3: GateRulesPolicy: one method per rule (P0)  [ST-API04-001-BE-12]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01`, `TC-API04-001-J02`, `TC-API04-001-P02`, `TC-API04-001-J03`, `TC-API04-001-P03`, `TC-API04-001-J04`, `TC-API04-001-P04`, `TC-API04-001-J05`, `TC-API04-001-P05` (SC-API04-001-01, SC-API04-001-02, SC-API04-001-03, SC-API04-
  - Files: `backend/libs/presence_gate/policies/gate_rules_policy.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/policies/gate_rules_policy.py`
  - Depends on: ST-API04-001-BE-01; ST-API04-001-BE-03; ST-API04-001-BE-04; ST-API04-001-BE-11
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01, TC-API04-001-J02, TC-API04-001-P02, TC-API04-001-J03, TC-API04-001-P03, TC-API04-001-J04, TC-API04-001-P04, TC-API04-001-J05, TC-API04-001-P05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines a Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateRulesPolicy: four rules, each returns a code; the limit itself passes

- [x] Task 4: PresenceGateService: assess and evaluate (P0)  [ST-API04-001-BE-13]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: Write first, from the criteria, as failing placeholders: `TC-API04-001-C01`, `TC-API04-001-J01`, `TC-API04-001-J02`, `TC-API04-001-J03`, `TC-API04-001-J04`, `TC-API04-001-J05`, `TC-API04-001-P01`, `TC-API04-001-P02`, `TC-API04-001-P03`, `TC-API04-001-P04`, `TC
  - Files: `backend/libs/presence_gate/services/presence_gate_service.py` (New - POC logic to be moved in)
  - Pseudo-code: `backend/libs/presence_gate/services/presence_gate_service.py`
  - Depends on: ST-API04-001-BE-01; ST-API04-001-BE-02; ST-API04-001-BE-03; ST-API04-001-BE-04; ST-API04-001-BE-05; ST-API04-001-BE-06; ST-API04-001-BE-07; ST-API04-001-BE-08; ST-API04-001-BE-09; ST-API04-001-BE-10; ST-API04-001-BE-11; ST-API04-001-BE-12
  - Acceptance: every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PresenceGateService: assess (never raises) and evaluate (raises the code's exception); the largest face decides; low-confidence faces are not faces

- [x] Task 5: GateModelUnavailableException (P0)  [ST-API04-002-BE-01]
  - Story: US-API04-002 Gate refusal reply, hand-on to the live-person step, fail closed and audit row
  - Tests first: `TC-API04-002-J01`, `TC-API04-002-P01`, `TC-API04-002-S01` (SC-API04-002-01, SC-API04-002-03). Written in the files named by the test-pack card `ST-API04-002-BE-05` (see section 2)
  - Files: `backend/libs/presence_gate/errors/gate_model_unavailable_exception.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/errors/gate_model_unavailable_exception.py`
  - Depends on: none
  - Acceptance: the cases TC-API04-002-J01, TC-API04-002-P01, TC-API04-002-S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateModelUnavailableException (standard 503)

- [x] Task 6: FrameAnalysisService: decode, detect, pose (P0)  [ST-API04-001-BE-14]
  - Story: US-API04-001 Gate rules: face size, one foreground face, centre zone and head angles
  - Tests first: `TC-API04-001-J01`, `TC-API04-001-P01` (SC-API04-001-01). Written in the files named by the test-pack card `ST-API04-001-BE-13` (see section 2)
  - Files: `backend/libs/presence_gate/services/frame_analysis_service.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/services/frame_analysis_service.py`
  - Depends on: ST-API04-001-BE-02; ST-API04-002-BE-01
  - Acceptance: the cases TC-API04-001-J01, TC-API04-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FrameAnalysisService + FaceDetectorPort/HeadPosePort in ml_runtime; model failure or checksum mismatch = 503

- [x] Task 7: GateHintPolicy (P0)  [ST-API04-002-BE-02]
  - Story: US-API04-002 Gate refusal reply, hand-on to the live-person step, fail closed and audit row
  - Tests first: `TC-API04-002-J01`, `TC-API04-002-P01` (SC-API04-002-01). Written in the files named by the test-pack card `ST-API04-002-BE-05` (see section 2)
  - Files: `backend/libs/presence_gate/policies/gate_hint_policy.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/policies/gate_hint_policy.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-002-J01, TC-API04-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateHintPolicy: hints from the shared reply policy, none with a number

- [x] Task 8: GateLimitsPort (P0)  [ST-API04-003-BE-01]
  - Story: US-API04-003 Gate limits per group, with standard values when none are set
  - Tests first: `TC-API04-003-J01`, `TC-API04-003-P01` (SC-API04-003-01). A shape test with `StandardLimitsService`. Supporting test.
  - Files: `backend/libs/presence_gate/ports/gate_limits_port.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/ports/gate_limits_port.py`
  - Depends on: none
  - Acceptance: the cases TC-API04-003-J01, TC-API04-003-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateLimitsPort

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S39, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 2055 passed, 4 xfailed, 0 failed; gates pass
