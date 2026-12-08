# Tasks R2 / S04 - EPIC-SEC-01 security baseline: stories 017, 018, 019

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S03 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: SensitiveFieldPolicy (P0)  [ST-SEC01-017-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-01
  - Tests first: TC-SEC01-017-S01; Unit test beside the class: `backend/libs/common/policies/test_sensitive_field_policy.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).; `TC-SEC01-017-S01` (AC-SEC-PLT-09) in `backend/tests/security/test_masking.
  - Files: `backend/libs/common/policies/sensitive_field_policy.py` - New; `backend/libs/common/policies/test_sensitive_field_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/sensitive_field_policy.py`; `backend/libs/common/policies/test_sensitive_field_policy.py`
  - Security: A02 AC-SEC-PLT-09
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-09` passes, and `@owasp A02 AC-SEC-PLT-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: AuditAction, AuditWriterPort (P0)  [ST-SEC01-018-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/libs/audit/enums/audit_action_enum.py` - New; `backend/libs/audit/ports/audit_writer_port.py` - New
  - Pseudo-code: `backend/libs/audit/enums/audit_action_enum.py`; `backend/libs/audit/ports/audit_writer_port.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: AuditLogModel, AuditLogRepository (P0)  [ST-SEC01-018-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/libs/audit/models/audit_log_model.py` - New; `backend/libs/audit/repositories/audit_log/contract.py` - New; `backend/libs/audit/repositories/audit_log/database.py` - New; `backend/libs/audit/repositories/audit_log/__init__.py` - New
  - Pseudo-code: `backend/libs/audit/models/audit_log_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: MetricsService, TracingService (P0)  [ST-SEC01-019-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / AC-SEC01-019-01
  - Tests first: TC-SEC01-019-S01; Unit test beside the class: `backend/libs/observability/services/test_metrics_service.py` (supporting, no TC id; carries US-SEC01-019 and the criterion).; `TC-SEC01-019-S01` (AC-SEC-PLT-49) in `backend/tests/security/test_alert_ru
  - Files: `backend/libs/observability/services/metrics_service.py` - New; `backend/libs/observability/services/tracing_service.py` - New; `backend/libs/observability/services/test_metrics_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/observability/services/metrics_service.py`; `backend/libs/observability/services/test_metrics_service.py`; `backend/libs/observability/services/tracing_service.py`
  - Security: A09 AC-SEC-PLT-49
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-49` passes, and `@owasp A09 AC-SEC-PLT-49` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: SecurityLogService, LogSinkPort (P0)  [ST-SEC01-019-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/observability/services/test_security_log_service.py` (supporting, no TC id; carries US-SEC01-019 and the criterion).
  - Files: `backend/libs/observability/services/security_log_service.py` - New; `backend/libs/observability/ports/log_sink_port.py` - New; `backend/libs/observability/services/test_security_log_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/observability/ports/log_sink_port.py`; `backend/libs/observability/services/security_log_service.py`; `backend/libs/observability/services/test_security_log_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: (alert rules) (P0)  [ST-SEC01-019-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-019; the story's cases are closed in ST-SEC01-019-BE-05.
  - Files: `deploy/monitoring/security_alerts.rules.yml` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 9: Release gate R2: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
