# Tasks R7 / S13 - EPIC-SEC-01 security baseline: stories 001, 002, 018, 019, 026, 028

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S12 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: SessionAuthenticationService (P0)  [ST-SEC01-001-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / AC-SEC01-001-02
  - Tests first: TC-SEC01-001-S02; Unit test beside the class: `backend/libs/access/services/test_session_authentication_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).; `TC-SEC01-001-S02` (AC-SEC-PLT-23) in `backend/tests/security/test_
  - Files: `backend/libs/access/services/session_authentication_service.py` - New; `backend/libs/access/services/test_session_authentication_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/session_authentication_service.py`; `backend/libs/access/services/test_session_authentication_service.py`
  - Security: A01 AC-SEC-PLT-23
  - Depends on: ST-SEC01-001-BE-01 (Principal); ST-SEC01-014-BE-02 (UserRepository) - story 014; ST-SEC01-015-BE-01 (SessionTimePolicy) - story 015; ST-SEC01-015-BE-03 (SessionService) - story 015
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-23` passes, and `@owasp A01 AC-SEC-PLT-23` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: (migration) (P0)  [ST-SEC01-002-BE-10]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-002; the story's cases are closed in ST-SEC01-002-BE-08.
  - Files: `backend/migrations/versions/0004_row_level_security.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-07 (RlsHelper); ST-SEC01-002-BE-09 (Alembic set-up)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: AuditService (P0)  [ST-SEC01-018-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-018 / AC-SEC01-018-02
  - Tests first: TC-SEC01-018-S02; Unit test beside the class: `backend/libs/audit/services/test_audit_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).; `TC-SEC01-018-S02` (AC-SEC-PLT-47) in `backend/tests/security/test_audit_events.py`, 
  - Files: `backend/libs/audit/services/audit_service.py` - New; `backend/libs/audit/services/test_audit_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_service.py`; `backend/libs/audit/services/test_audit_service.py`
  - Security: A09 AC-SEC-PLT-04; A09 AC-SEC-PLT-47
  - Depends on: ST-SEC01-010-BE-03 (UnitOfWorkService) - story 010; ST-SEC01-014-BE-01 (ClockService) - story 014; ST-SEC01-017-BE-01 (SensitiveFieldPolicy) - story 017; ST-SEC01-018-BE-02 (AuditLogRepository); ST-SEC01-018-BE-04 (AuditChainService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-04` passes, and `@owasp A09 AC-SEC-PLT-04` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-47` passes, and `@owasp A09 AC-SEC-PLT-47` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: AuditRetentionTask, AuditIntegrityTask, VerifyAuditChainCommand (P0)  [ST-SEC01-018-BE-07]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/scheduler/tasks/test_audit_retention_task.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).
  - Files: `backend/apps/scheduler/tasks/audit_retention_task.py` - New; `backend/apps/scheduler/tasks/audit_integrity_task.py` - New; `backend/apps/control_panel/commands/verify_audit_chain_command.py` - New; `backend/apps/scheduler/tasks/test_audit_retention_task.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/control_panel/commands/verify_audit_chain_command.py`; `backend/apps/scheduler/tasks/audit_integrity_task.py`; `backend/apps/scheduler/tasks/audit_retention_task.py`; `backend/apps/scheduler/tasks/test_audit_retention_task.py`
  - Depends on: ST-SEC01-018-BE-05 (AuditVerifyService); ST-SEC01-019-BE-01 (MetricsService) - story 019
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: LogSettings (P0)  [ST-SEC01-019-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-019 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-019; the story's cases are closed in ST-SEC01-019-BE-05.
  - Files: `backend/config/log_settings.py` - New
  - Pseudo-code: `backend/config/log_settings.py`
  - Depends on: ST-SEC01-019-BE-05 (LogStoreSettingsCheck)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: ErrorBodyModel, ErrorBodyService (P0)  [ST-SEC01-026-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-026 / AC-SEC01-026-01
  - Tests first: TC-SEC01-026-S01; Unit test beside the class: `backend/libs/common/models/test_error_body_model.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).; `TC-SEC01-026-S01` (AC-SEC-PLT-28) in `backend/tests/security/test_forced_errors.py
  - Files: `backend/libs/common/models/error_body_model.py` - New; `backend/libs/common/services/error_body_service.py` - New; `backend/libs/common/models/test_error_body_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/error_body_model.py`; `backend/libs/common/models/test_error_body_model.py`; `backend/libs/common/services/error_body_service.py`
  - Security: A05 AC-SEC-PLT-28
  - Depends on: ST-SEC01-017-BE-02 (LogMaskingService) - story 017; ST-SEC01-019-BE-02 (SecurityLogService) - story 019; ST-SEC01-026-BE-02 (BaseApiException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-28` passes, and `@owasp A05 AC-SEC-PLT-28` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: create_app (P0)  [ST-SEC01-026-BE-05]
  - Result (6 Dec 2026): create_app built in both apps (error handlers, request id, headers, transport guard, origin list); replaced the skeleton files as decided.
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-026; the story's cases are closed in ST-SEC01-026-BE-06.
  - Files: `backend/apps/recognition_api/main.py` - Extend (exists in skeleton); `backend/apps/admin_api/main.py` - Extend (exists in skeleton)
  - Pseudo-code: `backend/apps/recognition_api/main.py`
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020; ST-SEC01-022-BE-01 (ProductionProfileValidator) - story 022; ST-SEC01-026-BE-02 (BaseApiException)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: SecuritySuiteRunner (P0)  [ST-SEC01-028-IN-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-028 / AC-SEC01-028-01, AC-SEC01-028-02
  - Tests first: This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-028-S01, TC-SEC01-028-S02. They run through the suite this card builds; it is started first and closed when all of them pass.
  - Files: `backend/scripts/run_security_suite.py` - New; `scripts/check.sh` - Extend (exists in skeleton); `Makefile` - Extend (exists in skeleton)
  - Pseudo-code: `backend/scripts/run_security_suite.py`
  - Depends on: ST-SEC01-001-BE-10 (RouteInventoryHelper) - story 001; ST-SEC01-006-BE-05 (StaticRulesGate) - story 006; ST-SEC01-017-BE-04 (LogScanGate) - story 017; ST-SEC01-023-BE-01 (SecretsScanGate) - story 023; ST-SEC01-028-IN-01 (SecurityTestKit); ST-SEC01-028-IN-02 (TestStandardErrorBody); ST-SEC01-028-IN-04 (SecurityReportBuilder)
  - Acceptance: the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-03` passes, and `@owasp A01 AC-SEC-PLT-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 10: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
