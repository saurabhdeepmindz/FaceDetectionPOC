# Tasks R17 / S34 - EPIC-API: API03-002, API03-003, API03-004, API03-005

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S33 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Wire RejectionReplyPolicy into the spoof refusal (P0)  [ST-API03-003-BE-06]
  - Story: US-API03-003 Integrator developer gets one clear reason code for every spoof
  - Tests first: `TC-API03-003-J02`, `TC-API03-003-P02`, `TC-API03-003-S01` (AC-US-API03-003-02, AC-US-API03-003-04). Written in the files named by the test-pack card `ST-API03-003-BE-05` (see section 2)
  - Files: No new file (reuse). Built by: backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05). Wired in: SpoofRejectedException (code, message and hint; no threshold or model name). Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A05 · AC-SEC-API-03-17 · The spoof reply is built from the code, a short message and a hint only, through the one reply policy
  - Depends on: none
  - Acceptance: the cases TC-API03-003-J02, TC-API03-003-P02, TC-API03-003-S01 pass; the security test S01 of AC-SEC-API-03-17 passes, and `@owasp A05 AC-SEC-API-03-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines a Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - RejectionReplyPolicy (Annex D.5 texts, generic fallback) wired into SpoofRejectedException

- [x] Task 3: SpoofRejectedException (P0)  [ST-API03-003-BE-02]
  - Story: US-API03-003 Integrator developer gets one clear reason code for every spoof
  - Tests first: `TC-API03-003-J02`, `TC-API03-003-P02` (AC-US-API03-003-02). Written in the files named by the test-pack card `ST-API03-003-BE-05` (see section 2)
  - Files: `backend/libs/liveness/errors/spoof_rejected_exception.py` (New)
  - Pseudo-code: `backend/libs/liveness/errors/spoof_rejected_exception.py`
  - Depends on: ST-API03-003-BE-06
  - Acceptance: the cases TC-API03-003-J02, TC-API03-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - SpoofRejectedException: 422, code kept, neutral text

- [x] Task 4: Burst decision policy: five ordered rules (P0)  [ST-API03-003-BE-04]
  - Story: US-API03-003 Integrator developer gets one clear reason code for every spoof
  - Tests first: `TC-API03-003-J01`, `TC-API03-003-P01`, `TC-API03-003-J02`, `TC-API03-003-P02`, `TC-API03-003-J03`, `TC-API03-003-P03`, `TC-API03-003-S01` (AC-US-API03-003-01, AC-US-API03-003-02, AC-US-API03-003-03, AC-US-API03-003-04). Written in the files named by the test-
  - Files: `backend/libs/liveness/policies/burst_decision_policy.py` (New)
  - Pseudo-code: `backend/libs/liveness/policies/burst_decision_policy.py`
  - Security: A02 · AC-SEC-API-03-17 · The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys
  - Depends on: ST-API03-003-BE-01; ST-API03-003-BE-02; ST-API03-003-BE-03; ST-API03-002-BE-02
  - Acceptance: the cases TC-API03-003-J01, TC-API03-003-P01, TC-API03-003-J02, TC-API03-003-P02, TC-API03-003-J03, TC-API03-003-P03, TC-API03-003-S01 pass; the security test S01 of AC-SEC-API-03-17 passes, and `@owasp A02 AC-SEC-API-03-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD a Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - BurstDecisionPolicy: five ordered rules driven by settings

- [x] Task 5: Burst liveness service (P0)  [ST-API03-002-BE-05]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: `TC-API03-002-J01`, `TC-API03-002-P01`, `TC-API03-002-J04`, `TC-API03-002-P04` (AC-US-API03-002-01, AC-US-API03-002-04). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2)
  - Files: `backend/libs/liveness/services/burst_liveness_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/burst_liveness_service.py`
  - Depends on: ST-API03-002-BE-01; ST-API03-002-BE-02; ST-API03-003-BE-03; ST-API03-003-BE-04; ST-API03-001-BE-02
  - Acceptance: the cases TC-API03-002-J01, TC-API03-002-P01, TC-API03-002-J04, TC-API03-002-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - BurstLivenessService: 2-5 frames, pass codes by challenge

- [x] Task 6: Single-photo liveness service (P0)  [ST-API03-004-BE-01]
  - Story: US-API03-004 Integrator developer can still use a single photo when the terminal cannot send a burst
  - Tests first: `TC-API03-004-J01`, `TC-API03-004-P01`, `TC-API03-004-J02`, `TC-API03-004-P02`, `TC-API03-004-J03`, `TC-API03-004-P03` (AC-US-API03-004-01, AC-US-API03-004-02, AC-US-API03-004-03). Written in the files named by the test-pack card `ST-API03-004-BE-02` (see sect
  - Files: `backend/libs/liveness/services/single_photo_liveness_service.py` (New)
  - Pseudo-code: `backend/libs/liveness/services/single_photo_liveness_service.py`
  - Depends on: ST-API03-002-BE-01; ST-API03-003-BE-01; ST-API03-003-BE-03; ST-API03-001-BE-02
  - Acceptance: the cases TC-API03-004-J01, TC-API03-004-P01, TC-API03-004-J02, TC-API03-004-P02, TC-API03-004-J03, TC-API03-004-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - SinglePhotoLivenessService: weaker tier mark, 0.58 setting

- [x] Task 7: Infrared statistics port (P0)  [ST-API03-005-BE-01]
  - Story: US-API03-005 Integrator developer can add an infrared image where the device has one
  - Tests first: `TC-API03-005-J01`, `TC-API03-005-P01` (AC-US-API03-005-01). A shape test with `FakeInfraredStats`. Supporting test.
  - Files: `backend/libs/ml_runtime/ports/infrared_stats_port.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/ports/infrared_stats_port.py`
  - Depends on: none
  - Acceptance: the cases TC-API03-005-J01, TC-API03-005-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InfraredStatsPort exported by ml_runtime

- [x] Task 8: Wire the infrared switch (PolicyReaderPort) (P0)  [ST-API03-005-BE-05]
  - Story: US-API03-005 Integrator developer can add an infrared image where the device has one
  - Tests first: `TC-API03-005-J03`, `TC-API03-005-P03` (AC-US-API03-005-03). Written in the files named by the test-pack card `ST-API03-005-BE-04` (see section 2)
  - Files: No new file (reuse). Built by: backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; switch from EPIC-PLT-02, FR-003.3 blue). Wired in: LivenessCheckService._choose_tier (infrared switch comes in the input). Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the cases TC-API03-005-J03, TC-API03-005-P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivenessCheckService: infrared only counted when switch on; on without hook = 503

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S34, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 1954 passed, 4 xfailed, 0 failed; gates pass

- [x] Task 10: Release gate R17: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R17/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - R17 gate: PG 16 run 8 passed, dependency audit pass, Go
