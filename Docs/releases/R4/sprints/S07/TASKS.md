# Tasks R4 / S07 - EPIC-SEC-01 security baseline: stories 001, 002, 026, 027, 028

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S06 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: BaseApiException, ServiceUnavailableException (P0)  [ST-SEC01-026-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/errors/test_base_exception.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).
  - Files: `backend/libs/common/errors/base_exception.py` - New; `backend/libs/common/errors/service_unavailable_exception.py` - New; `backend/libs/common/errors/test_base_exception.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/errors/base_exception.py`; `backend/libs/common/errors/service_unavailable_exception.py`; `backend/libs/common/errors/test_base_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: CircuitBreakerService, RetryPolicy (P0)  [ST-SEC01-027-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-027 / AC-SEC01-027-02
  - Tests first: TC-SEC01-027-S02; Unit test beside the class: `backend/libs/common/services/test_circuit_breaker_service.py` (supporting, no TC id; carries US-SEC01-027 and the criterion).; `TC-SEC01-027-S02` (AC-SEC-PLT-53) in `backend/tests/security/test_outside
  - Files: `backend/libs/common/services/circuit_breaker_service.py` - New; `backend/libs/common/policies/retry_policy.py` - New; `backend/libs/common/services/test_circuit_breaker_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/retry_policy.py`; `backend/libs/common/services/circuit_breaker_service.py`; `backend/libs/common/services/test_circuit_breaker_service.py`
  - Security: A10 AC-SEC-PLT-53
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-53` passes, and `@owasp A10 AC-SEC-PLT-53` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: OutsideSystemPort, OutsideSystemFake (P0)  [ST-SEC01-027-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-027 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-027; the story's cases are closed in ST-SEC01-027-BE-04.
  - Files: `backend/libs/common/ports/outside_system_port.py` - New; `backend/libs/common/services/outside_system_fakes.py` - New
  - Pseudo-code: `backend/libs/common/ports/outside_system_port.py`; `backend/libs/common/services/outside_system_fakes.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: SecurityTestKit (P0)  [ST-SEC01-028-IN-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-028; the story's cases are closed in ST-SEC01-028-IN-03.
  - Files: `backend/tests/security/conftest.py` - New; `backend/pyproject.toml` - Extend (exists in skeleton)
  - Pseudo-code: `backend/tests/security/conftest.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: SecurityReportBuilder (P0)  [ST-SEC01-028-IN-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/scripts/test_security_report.py` (supporting, no TC id; carries US-SEC01-028 and the criterion).
  - Files: `backend/scripts/security_report.py` - New; `backend/scripts/test_security_report.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/security_report.py`; `backend/scripts/test_security_report.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: RouteInventoryHelper, TestRouteInventory, TestFailClosed (P0)  [ST-SEC01-001-BE-10]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-001 / AC-SEC01-001-01, AC-SEC01-001-02
  - Tests first: TC-SEC01-001-S01, TC-SEC01-001-S02; This card holds the tests; write them first.; `TC-SEC01-001-S01` (AC-SEC-PLT-01): `test_every_route_has_guard_or_public_entry`; `TC-SEC01-001-S02` (AC-SEC-PLT-23): `test_each_check_failing_ends_in_refusal`; This is the test-pack c
  - Files: `backend/tests/security/helpers/route_inventory_helper.py` - New; `backend/tests/security/test_route_inventory.py` - New; `backend/tests/security/test_fail_closed.py` - New
  - Pseudo-code: `backend/tests/security/helpers/route_inventory_helper.py`; `backend/tests/security/test_fail_closed.py`; `backend/tests/security/test_route_inventory.py`
  - Security: A01 AC-SEC-PLT-01
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-001-S01, TC-SEC01-001-S02; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: TenantScopeService (P0)  [ST-SEC01-002-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/access/services/test_tenant_scope_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/libs/access/services/tenant_scope_service.py` - New; `backend/libs/access/services/test_tenant_scope_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/tenant_scope_service.py`; `backend/libs/access/services/test_tenant_scope_service.py`
  - Depends on: ST-SEC01-002-BE-01 (TenantScope); ST-SEC01-002-BE-06 (TenantContextService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: TenantDependency (P0)  [ST-SEC01-002-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_tenant_dependency.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/tenant_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_tenant_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/tenant_dependency.py`; `backend/apps/recognition_api/dependencies/test_tenant_dependency.py`
  - Depends on: ST-SEC01-002-BE-01 (TenantScope)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 10: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
