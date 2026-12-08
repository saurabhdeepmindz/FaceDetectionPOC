# Tasks R5 / S10 - EPIC-SEC-01 security baseline: stories 018, 019, 020, 021

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S09 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: AuditRetentionService, InMemoryAuditWriter (P0)  [ST-SEC01-018-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/audit/services/test_audit_retention_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).
  - Files: `backend/libs/audit/services/audit_retention_service.py` - New; `backend/libs/audit/services/audit_fakes.py` - New; `backend/libs/audit/services/test_audit_retention_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_retention_service.py`; `backend/libs/audit/services/test_audit_retention_service.py`
  - Depends on: ST-SEC01-018-BE-02 (AuditLogRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: TestAuditEvents, TestAuditChain (P0)  [ST-SEC01-018-BE-09]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / AC-SEC01-018-01, AC-SEC01-018-02
  - Tests first: TC-SEC01-018-S01, TC-SEC01-018-S02; This card holds the tests; write them first.; `TC-SEC01-018-S01` (AC-SEC-PLT-45): `test_changed_or_removed_entry_detected`; `TC-SEC01-018-S02` (AC-SEC-PLT-47): `test_changed_or_removed_entry_detected`; This is the test-pack card o
  - Files: `backend/tests/security/test_audit_events.py` - New; `backend/tests/security/test_audit_chain.py` - New
  - Pseudo-code: `backend/tests/security/test_audit_chain.py`; `backend/tests/security/test_audit_events.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-018-S01, TC-SEC01-018-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: (migration) (P0)  [ST-SEC01-018-BE-10]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/migrations/versions/0003_audit_log.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-018-BE-02 (AuditLogModel); ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: AlertRulesCheck, LogStoreSettingsCheck (P0)  [ST-SEC01-019-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-019 / AC-SEC01-019-01, AC-SEC01-019-02
  - Tests first: TC-SEC01-019-S01, TC-SEC01-019-S02; This card holds the tests; write them first.; `TC-SEC01-019-S01` (AC-SEC-PLT-49): see Classes and methods; `TC-SEC01-019-S02` (AC-SEC-PLT-50): see Classes and methods; This is the test-pack card of the story: it closes the story's
  - Files: `backend/tests/security/test_alert_rules.py` - New; `backend/tests/security/test_log_store_settings.py` - New
  - Pseudo-code: `backend/tests/security/test_alert_rules.py`; `backend/tests/security/test_log_store_settings.py`
  - Security: A09 AC-SEC-PLT-49; A09 AC-SEC-PLT-50
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-019-S01, TC-SEC01-019-S02, TC-SEC01-019-S03; the security test `S01` of `AC-SEC-PLT-49` passes, and `@owasp A09 AC-SEC-PLT-49` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-50` passes, and `@owasp A09 AC-SEC-PLT-50` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: TransportGuardService (P0)  [ST-SEC01-020-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-020 / AC-SEC01-020-01
  - Tests first: TC-SEC01-020-S01; Unit test beside the class: `backend/libs/common/services/test_transport_guard_service.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).; `TC-SEC01-020-S01` (AC-SEC-PLT-05) in `backend/tests/security/test_transpo
  - Files: `backend/libs/common/services/transport_guard_service.py` - New; `backend/libs/common/services/test_transport_guard_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/test_transport_guard_service.py`; `backend/libs/common/services/transport_guard_service.py`
  - Security: A02 AC-SEC-PLT-05
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-05` passes, and `@owasp A02 AC-SEC-PLT-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: TestTransport, InfrastructureEvidenceCheck (P0)  [ST-SEC01-020-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-020 / AC-SEC01-020-01, AC-SEC01-020-02
  - Tests first: TC-SEC01-020-S01, TC-SEC01-020-S02; This card holds the tests; write them first.; `TC-SEC01-020-S01` (AC-SEC-PLT-05): `test_plain_http_redirected_or_refused`; `TC-SEC01-020-S02` (AC-SEC-PLT-06): see Classes and methods; This is the test-pack card of the story: it cl
  - Files: `backend/tests/security/test_transport.py` - New; `backend/tests/security/test_infrastructure_evidence.py` - New; `docs/modules/SEC/evidence/infrastructure-evidence.json` - New
  - Pseudo-code: `backend/tests/security/test_infrastructure_evidence.py`; `backend/tests/security/test_transport.py`
  - Security: A02 AC-SEC-PLT-06
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-020-S01, TC-SEC01-020-S02; the security test `S02` of `AC-SEC-PLT-06` passes, and `@owasp A02 AC-SEC-PLT-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: OriginAllowListMiddleware (P0)  [ST-SEC01-021-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-021 / AC-SEC01-021-03
  - Tests first: TC-SEC01-021-S03; Unit test beside the class: `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).; `TC-SEC01-021-S03` (AC-SEC-PLT-26) in `backend/tests/security/te
  - Files: `backend/apps/admin_api/middleware/origin_allow_list_middleware.py` - New; `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/middleware/origin_allow_list_middleware.py`; `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py`
  - Security: A05 AC-SEC-PLT-26
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-26` passes, and `@owasp A05 AC-SEC-PLT-26` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 10: Release gate R5: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
