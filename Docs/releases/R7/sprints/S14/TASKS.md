# Tasks R7 / S14 - EPIC-SEC-01 security baseline: stories 001, 004, 018, 026

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S13 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: AccessGuardService (P0)  [ST-SEC01-001-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / AC-SEC01-001-01, AC-SEC01-001-02
  - Tests first: TC-SEC01-001-S01, TC-SEC01-001-S02; Unit test beside the class: `backend/libs/access/services/test_access_guard_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).; `TC-SEC01-001-S01` (AC-SEC-PLT-01) in `backend/tests/security/test_route_inve
  - Files: `backend/libs/access/services/access_guard_service.py` - New; `backend/libs/access/services/test_access_guard_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/access_guard_service.py`; `backend/libs/access/services/test_access_guard_service.py`
  - Security: A01 AC-SEC-PLT-01; A04 AC-SEC-PLT-23
  - Depends on: ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003; ST-SEC01-018-BE-03 (AuditService) - story 018; ST-SEC01-019-BE-01 (MetricsService) - story 019; ST-SEC01-019-BE-02 (SecurityLogService) - story 019; ST-SEC01-026-BE-02 (ServiceUnavailableException) - story 026
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-23` passes, and `@owasp A04 AC-SEC-PLT-23` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: UserService (P0)  [ST-SEC01-004-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-004 / AC-SEC01-004-01
  - Tests first: TC-SEC01-004-S01; Unit test beside the class: `backend/libs/accounts/services/test_user_service.py` (supporting, no TC id; carries US-SEC01-004 and the criterion).; `TC-SEC01-004-S01` (AC-SEC-PLT-04) in `backend/tests/security/test_role_change.py` 
  - Files: `backend/libs/accounts/services/user_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_user_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/test_user_service.py`; `backend/libs/accounts/services/user_service.py`
  - Security: A01 AC-SEC-PLT-04
  - Depends on: ST-SEC01-003-BE-01 (RoleCode) - story 003; ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003; ST-SEC01-010-BE-03 (UnitOfWorkService) - story 010; ST-SEC01-014-BE-02 (UserRepository) - story 014; ST-SEC01-018-BE-03 (AuditService) - story 018
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-04` passes, and `@owasp A01 AC-SEC-PLT-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: (doors) (P0)  [ST-SEC01-018-BE-08]
  - Result (6 Dec 2026): library doors filled for all libraries; replaced the skeleton doors as decided.
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/libs/audit/__init__.py` - Extend (exists in skeleton); `backend/libs/observability/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-018-BE-01 (AuditAction); ST-SEC01-018-BE-02 (AuditLogModel); ST-SEC01-018-BE-03 (AuditService); ST-SEC01-018-BE-04 (AuditChainService); ST-SEC01-018-BE-05 (AuditVerifyService); ST-SEC01-018-BE-06 (AuditRetentionService)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: ErrorPresenter (P0)  [ST-SEC01-026-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/presenters/test_error_presenter.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).
  - Files: `backend/apps/recognition_api/presenters/error_presenter.py` - New; `backend/apps/admin_api/presenters/error_presenter.py` - New; `backend/apps/recognition_api/presenters/test_error_presenter.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/presenters/error_presenter.py`; `backend/apps/recognition_api/presenters/test_error_presenter.py`
  - Depends on: ST-SEC01-026-BE-02 (BaseApiException); ST-SEC01-026-BE-03 (ErrorBodyService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: (door) (P0)  [ST-SEC01-001-BE-07]
  - Result (6 Dec 2026): library door of libs/access (and the others) filled by the lead.
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-001; the story's cases are closed in ST-SEC01-001-BE-10.
  - Files: `backend/libs/access/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003; ST-SEC01-001-BE-02 (PublicRoutePolicy); ST-SEC01-001-BE-03 (ApiKeyAuthenticationService); ST-SEC01-001-BE-04 (SessionAuthenticationService); ST-SEC01-002-BE-02 (TenantScopeService) - story 002; ST-SEC01-001-BE-05 (AccessGuardService); ST-SEC01-001-BE-06 (UnauthorizedException)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: ApiKeyDependency (P0)  [ST-SEC01-001-BE-08]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_api_key_dependency.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/api_key_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_api_key_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/api_key_dependency.py`; `backend/apps/recognition_api/dependencies/test_api_key_dependency.py`
  - Depends on: ST-SEC01-001-BE-05 (AccessGuardService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: SessionDependency (P0)  [ST-SEC01-001-BE-09]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_session_dependency.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/session_dependency.py` - New; `backend/apps/admin_api/dependencies/test_session_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/session_dependency.py`; `backend/apps/admin_api/dependencies/test_session_dependency.py`
  - Depends on: ST-SEC01-001-BE-05 (AccessGuardService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 10: Release gate R7: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
