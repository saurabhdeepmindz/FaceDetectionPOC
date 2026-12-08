# Tasks R5 / S09 - EPIC-SEC-01 security baseline: stories 013, 015, 017, 018

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S08 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: KeyVerificationService (P0)  [ST-SEC01-013-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/api_keys/services/test_key_verification_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).
  - Files: `backend/libs/api_keys/services/key_verification_service.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/services/test_key_verification_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/api_keys/services/key_verification_service.py`; `backend/libs/api_keys/services/test_key_verification_service.py`
  - Depends on: ST-SEC01-001-BE-01 (Principal) - story 001
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: SessionService (P0)  [ST-SEC01-015-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-015 / AC-SEC01-015-01
  - Tests first: TC-SEC01-015-S01; Unit test beside the class: `backend/libs/accounts/services/test_session_service.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).; `TC-SEC01-015-S01` (AC-SEC-PLT-38) in `backend/tests/security/test_sessions.py`,
  - Files: `backend/libs/accounts/services/session_service.py` - New; `backend/libs/accounts/services/test_session_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/session_service.py`; `backend/libs/accounts/services/test_session_service.py`
  - Security: A07 AC-SEC-PLT-38
  - Depends on: ST-SEC01-013-BE-01 (SecureTokenService) - story 013; ST-SEC01-015-BE-01 (SessionTimePolicy); ST-SEC01-015-BE-02 (SessionRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-38` passes, and `@owasp A07 AC-SEC-PLT-38` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: LogMaskingService (P0)  [ST-SEC01-017-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-02
  - Tests first: TC-SEC01-017-S02; Unit test beside the class: `backend/libs/observability/services/test_log_masking_service.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).; `TC-SEC01-017-S02` (AC-SEC-PLT-48) in `backend/scripts/test_gate_log_sc
  - Files: `backend/libs/observability/services/log_masking_service.py` - New; `backend/libs/observability/services/test_log_masking_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/observability/services/log_masking_service.py`; `backend/libs/observability/services/test_log_masking_service.py`
  - Security: A02 AC-SEC-PLT-48
  - Depends on: ST-SEC01-006-BE-02 (LineBreakSanitizerService) - story 006; ST-SEC01-017-BE-01 (SensitiveFieldPolicy)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-48` passes, and `@owasp A02 AC-SEC-PLT-48` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: BasePresenter (P0)  [ST-SEC01-017-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/presenters/test_base_presenter.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).
  - Files: `backend/apps/recognition_api/presenters/base_presenter.py` - New; `backend/apps/admin_api/presenters/base_presenter.py` - New; `backend/apps/recognition_api/presenters/test_base_presenter.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/presenters/base_presenter.py`; `backend/apps/recognition_api/presenters/test_base_presenter.py`
  - Depends on: ST-SEC01-017-BE-01 (SensitiveFieldPolicy)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: LogScanGate (P0)  [ST-SEC01-017-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-02
  - Tests first: TC-SEC01-017-S02; Unit test beside the class: `backend/scripts/test_gate_log_scan.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).; `TC-SEC01-017-S02` (AC-SEC-PLT-48) in `backend/scripts/test_gate_log_scan.py` (card ST-SEC01-017-
  - Files: `backend/scripts/gate_log_scan.py` - New; `backend/scripts/test_gate_log_scan.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_log_scan.py`; `backend/scripts/test_gate_log_scan.py`
  - Security: A09 AC-SEC-PLT-48
  - Depends on: ST-SEC01-023-BE-01 (GateResult) - story 023
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-48` passes, and `@owasp A09 AC-SEC-PLT-48` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: TestMasking (P0)  [ST-SEC01-017-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-01
  - Tests first: TC-SEC01-017-S01; This card holds the tests; write them first.; `TC-SEC01-017-S01` (AC-SEC-PLT-09): `test_response_leaves_out_field`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is start
  - Files: `backend/tests/security/test_masking.py` - New
  - Pseudo-code: `backend/tests/security/test_masking.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-017-S01, TC-SEC01-017-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: AuditChainService (P0)  [ST-SEC01-018-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/audit/services/test_audit_chain_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).
  - Files: `backend/libs/audit/services/audit_chain_service.py` - New; `backend/libs/audit/services/test_audit_chain_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_chain_service.py`; `backend/libs/audit/services/test_audit_chain_service.py`
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: AuditVerifyService (P0)  [ST-SEC01-018-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / AC-SEC01-018-01
  - Tests first: TC-SEC01-018-S01; Unit test beside the class: `backend/libs/audit/services/test_audit_verify_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).; `TC-SEC01-018-S01` (AC-SEC-PLT-45) in `backend/tests/security/test_audit_event
  - Files: `backend/libs/audit/services/audit_verify_service.py` - New; `backend/libs/audit/services/test_audit_verify_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_verify_service.py`; `backend/libs/audit/services/test_audit_verify_service.py`
  - Security: A08 AC-SEC-PLT-45
  - Depends on: ST-SEC01-018-BE-02 (AuditLogRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-45` passes, and `@owasp A08 AC-SEC-PLT-45` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 10: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
