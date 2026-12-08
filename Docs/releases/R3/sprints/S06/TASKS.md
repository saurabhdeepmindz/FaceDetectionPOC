# Tasks R3 / S06 - EPIC-SEC-01 security baseline: stories 023, 024, 026

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S05 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: LockFileGate (P0)  [ST-SEC01-023-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-03
  - Tests first: TC-SEC01-023-S03; Unit test beside the class: `backend/scripts/test_gate_lock_files.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S03` (AC-SEC-PLT-32) in `backend/scripts/test_gate_lock_files.py` (card ST-SEC01-
  - Files: `backend/scripts/gate_lock_files.py` - New; `renovate.json` - New; `backend/scripts/test_gate_lock_files.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_lock_files.py`; `backend/scripts/test_gate_lock_files.py`
  - Security: A06 AC-SEC-PLT-32
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-32` passes, and `@owasp A06 AC-SEC-PLT-32` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: SbomGate (P0)  [ST-SEC01-023-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-04
  - Tests first: TC-SEC01-023-S04; Unit test beside the class: `backend/scripts/test_gate_sbom.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S04` (AC-SEC-PLT-33) in `backend/scripts/test_gate_sbom.py` (card ST-SEC01-023-BE-04)
  - Files: `backend/scripts/gate_sbom.py` - New; `backend/scripts/test_gate_sbom.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_sbom.py`; `backend/scripts/test_gate_sbom.py`
  - Security: A06 AC-SEC-PLT-33
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S04` of `AC-SEC-PLT-33` passes, and `@owasp A06 AC-SEC-PLT-33` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: LockedInstallGate (P0)  [ST-SEC01-024-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-01
  - Tests first: TC-SEC01-024-S01; Unit test beside the class: `backend/scripts/test_gate_locked_install.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S01` (AC-SEC-PLT-34) in `backend/scripts/test_gate_locked_install.py` (card S
  - Files: `backend/scripts/gate_locked_install.py` - New; `backend/scripts/test_gate_locked_install.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_locked_install.py`; `backend/scripts/test_gate_locked_install.py`
  - Security: A06 AC-SEC-PLT-34
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-34` passes, and `@owasp A06 AC-SEC-PLT-34` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: PipelineSettingsGate (P0)  [ST-SEC01-024-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-02
  - Tests first: TC-SEC01-024-S02; Unit test beside the class: `backend/scripts/test_gate_pipeline_settings.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S02` (AC-SEC-PLT-35) in `backend/scripts/test_gate_pipeline_settings.py` (
  - Files: `backend/scripts/gate_pipeline_settings.py` - New; `docs/modules/SEC/evidence/pipeline-settings.json` - New; `backend/scripts/test_gate_pipeline_settings.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_pipeline_settings.py`; `backend/scripts/test_gate_pipeline_settings.py`
  - Security: A06 AC-SEC-PLT-35; A08 AC-SEC-PLT-35
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-35` passes, and `@owasp A06 AC-SEC-PLT-35` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-35` passes, and `@owasp A08 AC-SEC-PLT-35` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: ImageProvenanceGate (P0)  [ST-SEC01-024-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-03
  - Tests first: TC-SEC01-024-S03; Unit test beside the class: `backend/scripts/test_gate_image_provenance.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S03` (AC-SEC-PLT-43) in `backend/scripts/test_gate_image_provenance.py` (ca
  - Files: `backend/scripts/gate_image_provenance.py` - New; `backend/scripts/test_gate_image_provenance.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_image_provenance.py`; `backend/scripts/test_gate_image_provenance.py`
  - Security: A08 AC-SEC-PLT-43
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-43` passes, and `@owasp A08 AC-SEC-PLT-43` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: ModelIntegrityService (P0)  [ST-SEC01-024-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-04
  - Tests first: TC-SEC01-024-S04; Unit test beside the class: `backend/libs/ml_runtime/services/test_model_integrity_service.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S04` (AC-SEC-PLT-44) in `backend/tests/security/test_mod
  - Files: `backend/libs/ml_runtime/services/model_integrity_service.py` - New; `backend/models/models.manifest.json` - New; `backend/libs/ml_runtime/services/test_model_integrity_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/ml_runtime/services/model_integrity_service.py`; `backend/libs/ml_runtime/services/test_model_integrity_service.py`
  - Security: A08 AC-SEC-PLT-44
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S04` of `AC-SEC-PLT-44` passes, and `@owasp A08 AC-SEC-PLT-44` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: RequestIdMiddleware (P0)  [ST-SEC01-026-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_request_id_middleware.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/request_id_middleware.py` - New; `backend/apps/admin_api/middleware/request_id_middleware.py` - New; `backend/apps/recognition_api/middleware/test_request_id_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/request_id_middleware.py`; `backend/apps/recognition_api/middleware/test_request_id_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 10: Release gate R3: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
