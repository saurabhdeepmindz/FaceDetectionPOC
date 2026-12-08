# Tasks R4 / S08 - EPIC-SEC-01 security baseline: stories 002, 003, 004, 010

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S07 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: TenantScopedQueryService (P0)  [ST-SEC01-002-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / AC-SEC01-002-01
  - Tests first: TC-SEC01-002-S01; Unit test beside the class: `backend/libs/database/services/test_tenant_scoped_query_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).; `TC-SEC01-002-S01` (AC-SEC-PLT-02) in `backend/tests/security/test_t
  - Files: `backend/libs/database/services/tenant_scoped_query_service.py` - New; `backend/libs/database/services/test_tenant_scoped_query_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/tenant_scoped_query_service.py`; `backend/libs/database/services/test_tenant_scoped_query_service.py`
  - Security: A01 AC-SEC-PLT-02
  - Depends on: ST-SEC01-002-BE-01 (TenantScope); ST-SEC01-002-BE-06 (TenantContextService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-02` passes, and `@owasp A01 AC-SEC-PLT-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: RlsHelper (P0)  [ST-SEC01-002-BE-07]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / AC-SEC01-002-01
  - Tests first: TC-SEC01-002-S01; `TC-SEC01-002-S01` (AC-SEC-PLT-02) in `backend/tests/security/test_tenant_boundary.py` (card ST-SEC01-002-BE-08)
  - Files: `backend/migrations/rls_helper.py` - New
  - Pseudo-code: `backend/migrations/rls_helper.py`
  - Security: A01 AC-SEC-PLT-02
  - Depends on: ST-SEC01-002-BE-09 (Alembic set-up)
  - Acceptance: the security test `S01` of `AC-SEC-PLT-02` passes, and `@owasp A01 AC-SEC-PLT-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: TestTenantBoundary (P0)  [ST-SEC01-002-BE-08]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / AC-SEC01-002-01
  - Tests first: TC-SEC01-002-S01; This card holds the tests; write them first.; `TC-SEC01-002-S01` (AC-SEC-PLT-02): `test_changed_id_returns_nothing`, `test_rls_second_lock`; This is the test-pack card of the story: it closes the story's tests and lists every case
  - Files: `backend/tests/security/test_tenant_boundary.py` - New
  - Pseudo-code: `backend/tests/security/test_tenant_boundary.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-002-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: RolePermissionPolicy (P0)  [ST-SEC01-003-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-003 / AC-SEC01-003-01
  - Tests first: TC-SEC01-003-S01; Unit test beside the class: `backend/libs/access/policies/test_role_permission_policy.py` (supporting, no TC id; carries US-SEC01-003 and the criterion).; `TC-SEC01-003-S01` (AC-SEC-PLT-03) in `backend/tests/security/test_role_dir
  - Files: `backend/libs/access/policies/role_permission_policy.py` - New; `backend/libs/access/policies/test_role_permission_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/policies/role_permission_policy.py`; `backend/libs/access/policies/test_role_permission_policy.py`
  - Security: A01 AC-SEC-PLT-03
  - Depends on: ST-SEC01-001-BE-06 (ForbiddenException) - story 001; ST-SEC01-003-BE-01 (RoleCode)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-03` passes, and `@owasp A01 AC-SEC-PLT-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: RestrictedActionRegister, TestRoleDirectCalls (P0)  [ST-SEC01-003-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-003 / AC-SEC01-003-01
  - Tests first: TC-SEC01-003-S01; This card holds the tests; write them first.; `TC-SEC01-003-S01` (AC-SEC-PLT-03): `test_direct_call_refused`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started fir
  - Files: `backend/tests/security/restricted_actions_register.py` - New; `backend/tests/security/test_role_direct_calls.py` - New
  - Pseudo-code: `backend/tests/security/restricted_actions_register.py`; `backend/tests/security/test_role_direct_calls.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-003-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: TestRoleChange (P0)  [ST-SEC01-004-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-004 / AC-SEC01-004-01
  - Tests first: TC-SEC01-004-S01; This card holds the tests; write them first.; `TC-SEC01-004-S01` (AC-SEC-PLT-04): `test_new_rights_apply_on_next_request`, `test_role_change_is_in_audit_log`; This is the test-pack card of the story: it closes the story's tests an
  - Files: `backend/tests/security/test_role_change.py` - New
  - Pseudo-code: `backend/tests/security/test_role_change.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-004-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: UnitOfWorkService, FailAtStepFake (P0)  [ST-SEC01-010-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-010 / AC-SEC01-010-02
  - Tests first: TC-SEC01-010-S02; Unit test beside the class: `backend/libs/database/services/test_unit_of_work_service.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).; `TC-SEC01-010-S02` (AC-SEC-PLT-24) in `backend/tests/security/test_idempote
  - Files: `backend/libs/database/services/unit_of_work_service.py` - New; `backend/libs/database/services/unit_of_work_fakes.py` - New; `backend/libs/database/services/test_unit_of_work_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/test_unit_of_work_service.py`; `backend/libs/database/services/unit_of_work_service.py`
  - Security: A04 AC-SEC-PLT-24
  - Depends on: ST-SEC01-002-BE-06 (TenantContextService) - story 002
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-24` passes, and `@owasp A04 AC-SEC-PLT-24` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 10: Release gate R4: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
