# Tasks R1 / S01 - EPIC-SEC-01 security baseline: stories 001, 002

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: no earlier sprints. Record the tool versions (pytest, ruff, mypy, bandit, semgrep, secret scan) and an empty baseline in `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: tools run and report their versions; a missing tool is reported, not skipped.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: Principal (P0)  [ST-SEC01-001-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/models/test_principal_model.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/libs/common/models/principal_model.py` - New; `backend/libs/common/models/test_principal_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/principal_model.py`; `backend/libs/common/models/test_principal_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: PublicRoutePolicy (P0)  [ST-SEC01-001-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/access/policies/test_public_route_policy.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/libs/access/policies/public_route_policy.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/access/policies/test_public_route_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/policies/public_route_policy.py`; `backend/libs/access/policies/test_public_route_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: UnauthorizedException, ForbiddenException (P0)  [ST-SEC01-001-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-001; the story's cases are closed in ST-SEC01-001-BE-10.
  - Files: `backend/libs/common/errors/unauthorized_exception.py` - New; `backend/libs/common/errors/forbidden_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/forbidden_exception.py`; `backend/libs/common/errors/unauthorized_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: TenantScope (P0)  [ST-SEC01-002-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/models/test_tenant_scope_model.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/libs/common/models/tenant_scope_model.py` - New; `backend/libs/common/models/test_tenant_scope_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/tenant_scope_model.py`; `backend/libs/common/models/test_tenant_scope_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: AdminTenantDependency (P0)  [ST-SEC01-002-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/admin_tenant_dependency.py` - New; `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/admin_tenant_dependency.py`; `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: TenantContextService (P0)  [ST-SEC01-002-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/database/services/test_tenant_context_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/libs/database/services/tenant_context_service.py` - New; `backend/libs/database/services/test_tenant_context_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/tenant_context_service.py`; `backend/libs/database/services/test_tenant_context_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: (Alembic set-up) (P0)  [ST-SEC01-002-BE-09]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-002; the story's cases are closed in ST-SEC01-002-BE-08.
  - Files: `backend/migrations/env.py` - New; `backend/alembic.ini` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
