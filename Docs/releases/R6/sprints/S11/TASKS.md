# Tasks R6 / S11 - EPIC-SEC-01 security baseline: stories 021, 022, 023, 024

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S10 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: TestHeaders, TestCors (P0)  [ST-SEC01-021-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-021 / AC-SEC01-021-01, AC-SEC01-021-02, AC-SEC01-021-03
  - Tests first: TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03; This card holds the tests; write them first.; `TC-SEC01-021-S01` (AC-SEC-PLT-10): `test_no_store_on_sensitive_routes`; `TC-SEC01-021-S02` (AC-SEC-PLT-25): `test_header_set_on_sample_of_routes`; `TC-SEC01-021-S03` (AC-SEC-PLT-26): 
  - Files: `backend/tests/security/test_headers.py` - New; `backend/tests/security/test_cors.py` - New
  - Pseudo-code: `backend/tests/security/test_cors.py`; `backend/tests/security/test_headers.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: buildSecurityHeaders (P0)  [ST-SEC01-021-FE-01]
  - Result (6 Dec 2026): written; 14 cases checked with a node shim only: Vitest is not installed (no frontend package.json yet); packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-021 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-021; the story's cases are closed in ST-SEC01-021-BE-04.
  - Files: `frontend/next.config.ts` - New; `frontend/src/lib/security-headers.ts` - New
  - Pseudo-code: `frontend/next.config.ts`; `frontend/src/lib/security-headers.ts`
  - Depends on: ST-SEC01-021-BE-01 (SecurityHeaderService)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: ProductionProfileValidator (P0)  [ST-SEC01-022-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-022 / AC-SEC01-022-01
  - Tests first: TC-SEC01-022-S01; Unit test beside the class: `backend/config/test_production_profile.py` (supporting, no TC id; carries US-SEC01-022 and the criterion).; `TC-SEC01-022-S01` (AC-SEC-PLT-27) in `backend/tests/security/test_production_profile.py`, `b
  - Files: `backend/config/production_profile.py` - New; `backend/config/test_production_profile.py` - New (unit test beside the class)
  - Pseudo-code: `backend/config/production_profile.py`; `backend/config/test_production_profile.py`
  - Security: A05 AC-SEC-PLT-27
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-27` passes, and `@owasp A05 AC-SEC-PLT-27` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: TestProductionProfile, ContainerSettingsCheck (P0)  [ST-SEC01-022-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-022 / AC-SEC01-022-01, AC-SEC01-022-02, AC-SEC01-022-03
  - Tests first: TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03; This card holds the tests; write them first.; `TC-SEC01-022-S01` (AC-SEC-PLT-27): `test_production_profile_is_closed`; `TC-SEC01-022-S02` (AC-SEC-PLT-29): `test_production_profile_is_closed`; `TC-SEC01-022-S03` (AC-SEC-PLT-30): se
  - Files: `backend/tests/security/test_production_profile.py` - New; `backend/tests/security/test_container_settings.py` - New
  - Pseudo-code: `backend/tests/security/test_container_settings.py`; `backend/tests/security/test_production_profile.py`
  - Security: A05 AC-SEC-PLT-30
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03; the security test `S03` of `AC-SEC-PLT-30` passes, and `@owasp A05 AC-SEC-PLT-30` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: DependencyAuditGate (P0)  [ST-SEC01-023-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-02
  - Tests first: TC-SEC01-023-S02; Unit test beside the class: `backend/scripts/test_gate_dependency_audit.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S02` (AC-SEC-PLT-31) in `backend/scripts/test_gate_dependency_audit.py` (ca
  - Files: `backend/scripts/gate_dependency_audit.py` - New; `backend/scripts/test_gate_dependency_audit.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_dependency_audit.py`; `backend/scripts/test_gate_dependency_audit.py`
  - Security: A06 AC-SEC-PLT-31
  - Depends on: ST-SEC01-023-BE-01 (GateResult)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-31` passes, and `@owasp A06 AC-SEC-PLT-31` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: (pipeline file) (P0)  [ST-SEC01-023-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-023 / supporting card (no criterion of its own; serves the story)
  - Tests first: This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-023-S01, TC-SEC01-023-S02, TC-SEC01-023-S03, TC-SEC01-023-S04. They run through the suite this card builds; it is started first and closed when 
  - Files: `Jenkinsfile` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: ModelFetchScript (P0)  [ST-SEC01-024-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-01
  - Tests first: TC-SEC01-024-S01; Unit test beside the class: `backend/scripts/test_fetch_models.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S01` (AC-SEC-PLT-34) in `backend/scripts/test_gate_locked_install.py` (card ST-SEC01
  - Files: `backend/scripts/fetch_models.py` - New; `backend/scripts/test_fetch_models.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/fetch_models.py`; `backend/scripts/test_fetch_models.py`
  - Security: A08 AC-SEC-PLT-34
  - Depends on: ST-SEC01-024-BE-04 (ModelIntegrityService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-34` passes, and `@owasp A08 AC-SEC-PLT-34` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: TestModelTamper (P0)  [ST-SEC01-024-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-04
  - Tests first: TC-SEC01-024-S04; This card holds the tests; write them first.; `TC-SEC01-024-S04` (AC-SEC-PLT-44): `test_changed_model_refused_at_fetch_and_start`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 
  - Files: `backend/tests/security/test_model_tamper.py` - New
  - Pseudo-code: `backend/tests/security/test_model_tamper.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-024-S01, TC-SEC01-024-S02, TC-SEC01-024-S03, TC-SEC01-024-S04; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 10: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
