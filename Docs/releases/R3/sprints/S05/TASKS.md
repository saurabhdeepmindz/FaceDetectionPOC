# Tasks R3 / S05 - EPIC-SEC-01 security baseline: stories 019, 020, 021, 022, 023

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S04 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: IncidentPlanDocument (P0)  [ST-SEC01-019-BE-06]
  - Result (6 Dec 2026): plan built and tested; the dated walk-through row is an OWNER ACTION (test is xfail until recorded); packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / AC-SEC01-019-03
  - Tests first: TC-SEC01-019-S03; `TC-SEC01-019-S03` (AC-SEC-PLT-51) in `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` (card ST-SEC01-019-BE-06)
  - Files: `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` - New; `docs/modules/SEC/incident-walkthrough-record.md` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the security test `S03` of `AC-SEC-PLT-51` passes, and `@owasp A09 AC-SEC-PLT-51` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: SecuritySettings (P0)  [ST-SEC01-020-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-020 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/config/test_security_settings.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).; `TC-SEC01-022-S02` (AC-SEC-PLT-29, story of the criterion owner) runs in the security suite
  - Files: `backend/config/security_settings.py` - New; `backend/config/__init__.py` - New; `backend/config/test_security_settings.py` - New (unit test beside the class)
  - Pseudo-code: `backend/config/security_settings.py`; `backend/config/test_security_settings.py`
  - Security: A05 AC-SEC-PLT-29
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-29` passes, and `@owasp A05 AC-SEC-PLT-29` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: TransportGuardMiddleware (P0)  [ST-SEC01-020-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-020 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/transport_guard_middleware.py` - New; `backend/apps/admin_api/middleware/transport_guard_middleware.py` - New; `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py`; `backend/apps/recognition_api/middleware/transport_guard_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: SecurityHeaderService, NoStorePolicy (P0)  [ST-SEC01-021-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-021 / AC-SEC01-021-01, AC-SEC01-021-02
  - Tests first: TC-SEC01-021-S01, TC-SEC01-021-S02; Unit test beside the class: `backend/libs/common/services/test_security_header_service.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).; `TC-SEC01-021-S01` (AC-SEC-PLT-10) in `backend/tests/security/test_headers
  - Files: `backend/libs/common/services/security_header_service.py` - New; `backend/libs/common/policies/no_store_policy.py` - New; `backend/libs/common/services/test_security_header_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/no_store_policy.py`; `backend/libs/common/services/security_header_service.py`; `backend/libs/common/services/test_security_header_service.py`
  - Security: A02 AC-SEC-PLT-10; A05 AC-SEC-PLT-25
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-10` passes, and `@owasp A02 AC-SEC-PLT-10` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-25` passes, and `@owasp A05 AC-SEC-PLT-25` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: SecurityHeadersMiddleware (P0)  [ST-SEC01-021-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-021 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_security_headers_middleware.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/security_headers_middleware.py` - New; `backend/apps/admin_api/middleware/security_headers_middleware.py` - New; `backend/apps/recognition_api/middleware/test_security_headers_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/security_headers_middleware.py`; `backend/apps/recognition_api/middleware/test_security_headers_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: (settings files) (P0)  [ST-SEC01-022-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-022 / AC-SEC01-022-02
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-022; the story's cases are closed in ST-SEC01-022-BE-03.
  - Files: `backend/Dockerfile` - Extend (exists in skeleton); `.dockerignore` - Extend (exists in skeleton); `.env.example` - Extend (exists in skeleton); `docker-compose.yml` - Extend (exists in skeleton); `scripts/db/init_roles.sql` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the security test `S02` of `AC-SEC-PLT-29` passes, and `@owasp A05 AC-SEC-PLT-29` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: GateResult, SecretsScanGate (P0)  [ST-SEC01-023-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-01
  - Tests first: TC-SEC01-023-S01; Unit test beside the class: `backend/scripts/test_gate_common.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S01` (AC-SEC-PLT-08) in `backend/scripts/test_gate_common.py` (card ST-SEC01-023-BE-0
  - Files: `backend/scripts/gate_common.py` - New; `backend/scripts/gate_secrets_scan.py` - New; `.gitleaks.toml` - New; `backend/scripts/test_gate_common.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_common.py`; `backend/scripts/test_gate_common.py`
  - Security: A02 AC-SEC-PLT-08
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-08` passes, and `@owasp A02 AC-SEC-PLT-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
