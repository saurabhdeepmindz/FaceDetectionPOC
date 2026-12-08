# Tasks R17 / S33 - EPIC-API: API03-001, API03-002, API03-003

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S32 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline 1917 passed / 4 xfailed equals S32 closing.

- [x] Task 2: Wire the standalone switch (PolicyReaderPort) (P0)  [ST-API03-001-BE-11]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-J04`, `TC-API03-001-P04` (AC-US-API03-001-04). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2)
  - Files: No new file (reuse). Built by: backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; PolicyService by EPIC-TEN-06; switch from EPIC-PLT-02). Wired in: LivenessOnlyPipelineService.run (standalone switch). Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the cases TC-API03-001-J04, TC-API03-001-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - Standalone switch wired: LivenessOnlyPipelineService reads standalone_liveness_on from the policy reader first; off = FORBIDDEN and nothing runs (no reader installed = on, the LLD stand-in).

- [x] Task 3: Burst signals port (P0)  [ST-API03-002-BE-02]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: `TC-API03-002-J01`, `TC-API03-002-P01` (AC-US-API03-002-01). A shape test with `FakeBurstSignals`. Supporting test, no own case id.
  - Files: `backend/libs/ml_runtime/ports/burst_signals_port.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/ports/burst_signals_port.py`
  - Depends on: none
  - Acceptance: the cases TC-API03-002-J01, TC-API03-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - BurstSignalsPort + BurstSignals built (ml_runtime door).

- [x] Task 4: Pass codes enum (P0)  [ST-API03-003-BE-01]
  - Story: US-API03-003 Integrator developer gets one clear reason code for every spoof
  - Tests first: `TC-API03-003-J01`, `TC-API03-003-P01` (AC-US-API03-003-01). An enum test: three members with these names. Supporting test.
  - Files: `backend/libs/liveness/enums/live_pass_code_enum.py` (New)
  - Pseudo-code: `backend/libs/liveness/enums/live_pass_code_enum.py`
  - Depends on: none
  - Acceptance: the cases TC-API03-003-J01, TC-API03-003-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivePassCode built (3 codes).

- [x] Task 5: Live-person check port and value classes (P0)  [ST-API03-001-BE-02]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-J01`, `TC-API03-001-P01` (AC-US-API03-001-01). A shape test: `LivenessVerdict` has is_live, tier, score, reason, signals; a fake satisfies the port. Supporting test, no own case id.
  - Files: `backend/libs/liveness/ports/live_person_check_port.py` (New)
  - Pseudo-code: `backend/libs/liveness/ports/live_person_check_port.py`
  - Depends on: ST-API03-003-BE-01
  - Acceptance: the cases TC-API03-001-J01, TC-API03-001-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivePersonCheckPort, LivenessInput, LivenessVerdict built; libs.liveness door.

- [x] Task 6: Liveness reply schema (P0)  [ST-API03-001-BE-04]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-J02`, `TC-API03-001-P02` (AC-US-API03-001-02). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2)
  - Files: `backend/apps/recognition_api/schemas/liveness/liveness_response_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/liveness/liveness_response_schema.py`
  - Depends on: ST-API03-001-BE-02
  - Acceptance: the cases TC-API03-001-J02, TC-API03-001-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessResponse + LivenessData built (outcome live / not_live; score band, no number).

- [x] Task 7: Liveness reply presenter (P0)  [ST-API03-001-BE-05]
  - Story: US-API03-001 Integrator developer asks only whether a real person is in front of the camera
  - Tests first: `TC-API03-001-J02`, `TC-API03-001-P02`, `TC-API03-001-S01` (AC-US-API03-001-02, AC-US-API03-001-05). Written in the files named by the test-pack card `ST-API03-001-BE-08` (see section 2)
  - Files: `backend/apps/recognition_api/presenters/liveness_response_presenter.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/presenters/liveness_response_presenter.py`
  - Security: A02 · AC-SEC-API-03-16 · The reply holds no employee ID, similarity or candidate; device keys get verdict, tier, score band and reason only; A02 · AC-SEC-API-03-08 · No photo, key secret or token in a reply, error or log line
  - Depends on: ST-API03-001-BE-04; ST-API03-001-BE-02
  - Acceptance: the cases TC-API03-001-J02, TC-API03-001-P02, TC-API03-001-S01 pass; the security test S01 of AC-SEC-API-03-16 passes, and `@owasp A02 AC-SEC-API-03-16`; `@owasp A02 AC-SEC-API-03-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated - Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessResponsePresenter built; TC-API03-001-S01 / S02 pass (signals only for the administrator scope; no employee field exists).

- [x] Task 8: Live-person model port (P0)  [ST-API03-002-BE-01]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: `TC-API03-002-J01`, `TC-API03-002-P01` (AC-US-API03-002-01). A shape test with `FakeLivePersonModel`. Supporting test, no own case id.
  - Files: `backend/libs/ml_runtime/ports/live_person_model_port.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/ports/live_person_model_port.py`
  - Depends on: ST-API03-003-BE-01
  - Acceptance: the cases TC-API03-002-J01, TC-API03-002-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivePersonModelPort + ModelScore built.

- [x] Task 9: LivenessSettings (P0)  [ST-API03-003-BE-03]
  - Story: US-API03-003 Integrator developer gets one clear reason code for every spoof
  - Tests first: `TC-API03-003-J01`, `TC-API03-003-P01` (AC-US-API03-003-01). A settings test: each value has its default and is read from configuration; nothing reads a request. Supporting test.
  - Files: `backend/config/liveness.py` (New)
  - Pseudo-code: `backend/config/liveness.py`
  - Depends on: none
  - Acceptance: the cases TC-API03-003-J01, TC-API03-003-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessSettings built (all rule thresholds from the LLD, env prefix FDAPI_LIVENESS_, ranges checked, frozen).

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S33, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing regression 1930 passed, 4 xfailed, 0 failed.
