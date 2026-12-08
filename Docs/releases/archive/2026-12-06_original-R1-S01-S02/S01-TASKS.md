# Tasks R1 / S01 - Security foundation (EPIC-SEC-01, first bundle)

Draft v0.1 - written by `/prd` (S28), 6 December 2026. Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1. Status: nothing built; `/dev` takes the first open task.

Owner decision (6 December 2026): in tasks ST-SEC01-001-BE-07, 018-BE-08 and 026-BE-05 `/dev` replaces the existing skeleton files (`libs/access/__init__.py`, `libs/audit/__init__.py`, `libs/observability/__init__.py`, `apps/admin_api/main.py`, `apps/recognition_api/main.py`) with the pseudo-code from `docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/` before building.

Order: baseline, then the 99 cards by dependency layer (layer 0 first), then the closing regression. Cards in the same layer do not depend on each other. Every task is "tests first, see them fail, then build".

- [x] Task 0: Baseline. There are no earlier sprints, so record an empty baseline: run the tooling check (pytest, Vitest, Playwright, ruff, mypy, bandit, semgrep and secret scan start and report their versions) and save to `sprints/S01/test-results/regression/<date>_baseline/` (P0)  [none]
  - Result (6 Dec 2026): done; tool versions and empty baseline in `test-results/regression/2026-12-06_baseline/`. Vitest and Playwright are missing (no frontend project), reported.
  - Acceptance: tools run; baseline folder holds the tool versions and "0 earlier tests"; any missing tool is reported to the user, not skipped.

- [x] Task 1: Principal (P0)  [ST-SEC01-001-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/models/test_principal_model.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/libs/common/models/principal_model.py` - New; `backend/libs/common/models/test_principal_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/principal_model.py`; `backend/libs/common/models/test_principal_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 2: PublicRoutePolicy (P0)  [ST-SEC01-001-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/access/policies/test_public_route_policy.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/libs/access/policies/public_route_policy.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/access/policies/test_public_route_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/policies/public_route_policy.py`; `backend/libs/access/policies/test_public_route_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: UnauthorizedException, ForbiddenException (P0)  [ST-SEC01-001-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-001; the story's cases are closed in ST-SEC01-001-BE-10.
  - Files: `backend/libs/common/errors/unauthorized_exception.py` - New; `backend/libs/common/errors/forbidden_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/forbidden_exception.py`; `backend/libs/common/errors/unauthorized_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: TenantScope (P0)  [ST-SEC01-002-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/models/test_tenant_scope_model.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/libs/common/models/tenant_scope_model.py` - New; `backend/libs/common/models/test_tenant_scope_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/tenant_scope_model.py`; `backend/libs/common/models/test_tenant_scope_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: AdminTenantDependency (P0)  [ST-SEC01-002-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/admin_tenant_dependency.py` - New; `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/admin_tenant_dependency.py`; `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: TenantContextService (P0)  [ST-SEC01-002-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/database/services/test_tenant_context_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/libs/database/services/tenant_context_service.py` - New; `backend/libs/database/services/test_tenant_context_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/tenant_context_service.py`; `backend/libs/database/services/test_tenant_context_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: (Alembic set-up) (P0)  [ST-SEC01-002-BE-09]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-002; the story's cases are closed in ST-SEC01-002-BE-08.
  - Files: `backend/migrations/env.py` - New; `backend/alembic.ini` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: RoleCode, PermissionCode (P0)  [ST-SEC01-003-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-003 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-003; the story's cases are closed in ST-SEC01-003-BE-04.
  - Files: `backend/libs/common/enums/role_code_enum.py` - New; `backend/libs/common/enums/permission_code_enum.py` - New
  - Pseudo-code: `backend/libs/common/enums/permission_code_enum.py`; `backend/libs/common/enums/role_code_enum.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: RoleDependency (P0)  [ST-SEC01-003-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-003 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_role_dependency.py` (supporting, no TC id; carries US-SEC01-003 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/role_dependency.py` - New; `backend/apps/admin_api/dependencies/test_role_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/role_dependency.py`; `backend/apps/admin_api/dependencies/test_role_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: IdentifierPolicy (P0)  [ST-SEC01-005-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/policies/test_identifier_policy.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).
  - Files: `backend/libs/common/policies/identifier_policy.py` - New; `backend/libs/common/policies/test_identifier_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/identifier_policy.py`; `backend/libs/common/policies/test_identifier_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 11: LineBreakSanitizerService (P0)  [ST-SEC01-006-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `test-results/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-02
  - Tests first: TC-SEC01-006-S02; Unit test beside the class: `backend/libs/common/services/test_line_break_sanitizer_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).; `TC-SEC01-006-S02` (AC-SEC-PLT-17) in `backend/tests/security/test_in
  - Files: `backend/libs/common/services/line_break_sanitizer_service.py` - New; `backend/libs/common/services/test_line_break_sanitizer_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/line_break_sanitizer_service.py`; `backend/libs/common/services/test_line_break_sanitizer_service.py`
  - Security: A03 AC-SEC-PLT-17
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-17` passes, and `@owasp A03 AC-SEC-PLT-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 12: StaticRulesGate (P0)  [ST-SEC01-006-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-01, AC-SEC01-006-03
  - Tests first: TC-SEC01-006-S01, TC-SEC01-006-S03; Unit test beside the class: `backend/scripts/test_gate_static_rules.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).; `TC-SEC01-006-S03` (AC-SEC-PLT-18) in `backend/scripts/test_gate_static_rules.py` (card ST-SE
  - Files: `backend/scripts/gate_static_rules.py` - New; `backend/scripts/test_gate_static_rules.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_static_rules.py`; `backend/scripts/test_gate_static_rules.py`
  - Security: A03 AC-SEC-PLT-18
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-18` passes, and `@owasp A03 AC-SEC-PLT-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 13: KeyStatusPolicy (P0)  [ST-SEC01-009-BE-03]
  - Result (6 Dec 2026): ConflictException (card 009-BE-04) was added to this sprint by the lead: KeyStatusPolicy needs it; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/api_keys/policies/test_key_status_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).
  - Files: `backend/libs/api_keys/policies/key_status_policy.py` - New; `backend/libs/api_keys/policies/test_key_status_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/api_keys/policies/key_status_policy.py`; `backend/libs/api_keys/policies/test_key_status_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 14: KeyCacheService (P0)  [ST-SEC01-011-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/cache/services/test_key_cache_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/libs/cache/services/key_cache_service.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/cache/services/test_key_cache_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/cache/services/key_cache_service.py`; `backend/libs/cache/services/test_key_cache_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 15: SecureTokenService (P0)  [ST-SEC01-013-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-02
  - Tests first: TC-SEC01-013-S02; Unit test beside the class: `backend/libs/common/services/test_secure_token_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).; `TC-SEC01-013-S02` (AC-SEC-PLT-11) in `backend/tests/security/test_credential
  - Files: `backend/libs/common/services/secure_token_service.py` - New; `backend/libs/common/services/test_secure_token_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/secure_token_service.py`; `backend/libs/common/services/test_secure_token_service.py`
  - Security: A02 AC-SEC-PLT-11
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-11` passes, and `@owasp A02 AC-SEC-PLT-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 16: ClockService (P0)  [ST-SEC01-014-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_clock_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).
  - Files: `backend/libs/common/services/clock_service.py` - New; `backend/libs/common/services/test_clock_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/clock_service.py`; `backend/libs/common/services/test_clock_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 17: AdminUserModel, UserRepository (P0)  [ST-SEC01-014-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/libs/accounts/models/admin_user_model.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/user/contract.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/user/database.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/user/__init__.py` - New (class owned by EPIC-LGN-01, DR-05)
  - Pseudo-code: `backend/libs/accounts/models/admin_user_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 18: SessionTimePolicy (P0)  [ST-SEC01-015-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/accounts/policies/test_session_time_policy.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).
  - Files: `backend/libs/accounts/policies/session_time_policy.py` - New; `backend/libs/accounts/policies/test_session_time_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/session_time_policy.py`; `backend/libs/accounts/policies/test_session_time_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 19: AdminSessionModel, SessionRepository (P0)  [ST-SEC01-015-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-015; the story's cases are closed in ST-SEC01-015-BE-06.
  - Files: `backend/libs/accounts/models/admin_session_model.py` - New; `backend/libs/accounts/repositories/session/contract.py` - New; `backend/libs/accounts/repositories/session/database.py` - New; `backend/libs/accounts/repositories/session/__init__.py` - New
  - Pseudo-code: `backend/libs/accounts/models/admin_session_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 20: SensitiveFieldPolicy (P0)  [ST-SEC01-017-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-01
  - Tests first: TC-SEC01-017-S01; Unit test beside the class: `backend/libs/common/policies/test_sensitive_field_policy.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).; `TC-SEC01-017-S01` (AC-SEC-PLT-09) in `backend/tests/security/test_masking.
  - Files: `backend/libs/common/policies/sensitive_field_policy.py` - New; `backend/libs/common/policies/test_sensitive_field_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/sensitive_field_policy.py`; `backend/libs/common/policies/test_sensitive_field_policy.py`
  - Security: A02 AC-SEC-PLT-09
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-09` passes, and `@owasp A02 AC-SEC-PLT-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 21: AuditAction, AuditWriterPort (P0)  [ST-SEC01-018-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/libs/audit/enums/audit_action_enum.py` - New; `backend/libs/audit/ports/audit_writer_port.py` - New
  - Pseudo-code: `backend/libs/audit/enums/audit_action_enum.py`; `backend/libs/audit/ports/audit_writer_port.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 22: AuditLogModel, AuditLogRepository (P0)  [ST-SEC01-018-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `test-results/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/libs/audit/models/audit_log_model.py` - New; `backend/libs/audit/repositories/audit_log/contract.py` - New; `backend/libs/audit/repositories/audit_log/database.py` - New; `backend/libs/audit/repositories/audit_log/__init__.py` - New
  - Pseudo-code: `backend/libs/audit/models/audit_log_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 23: MetricsService, TracingService (P0)  [ST-SEC01-019-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / AC-SEC01-019-01
  - Tests first: TC-SEC01-019-S01; Unit test beside the class: `backend/libs/observability/services/test_metrics_service.py` (supporting, no TC id; carries US-SEC01-019 and the criterion).; `TC-SEC01-019-S01` (AC-SEC-PLT-49) in `backend/tests/security/test_alert_ru
  - Files: `backend/libs/observability/services/metrics_service.py` - New; `backend/libs/observability/services/tracing_service.py` - New; `backend/libs/observability/services/test_metrics_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/observability/services/metrics_service.py`; `backend/libs/observability/services/test_metrics_service.py`; `backend/libs/observability/services/tracing_service.py`
  - Security: A09 AC-SEC-PLT-49
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-49` passes, and `@owasp A09 AC-SEC-PLT-49` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 24: SecurityLogService, LogSinkPort (P0)  [ST-SEC01-019-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/observability/services/test_security_log_service.py` (supporting, no TC id; carries US-SEC01-019 and the criterion).
  - Files: `backend/libs/observability/services/security_log_service.py` - New; `backend/libs/observability/ports/log_sink_port.py` - New; `backend/libs/observability/services/test_security_log_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/observability/ports/log_sink_port.py`; `backend/libs/observability/services/security_log_service.py`; `backend/libs/observability/services/test_security_log_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 25: (alert rules) (P0)  [ST-SEC01-019-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-019; the story's cases are closed in ST-SEC01-019-BE-05.
  - Files: `deploy/monitoring/security_alerts.rules.yml` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 26: IncidentPlanDocument (P0)  [ST-SEC01-019-BE-06]
  - Result (6 Dec 2026): plan built and tested; the dated walk-through row is an OWNER ACTION (test is xfail until recorded); packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-019 / AC-SEC01-019-03
  - Tests first: TC-SEC01-019-S03; `TC-SEC01-019-S03` (AC-SEC-PLT-51) in `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` (card ST-SEC01-019-BE-06)
  - Files: `docs/modules/SEC/INCIDENT-PLAN-v0.1.md` - New; `docs/modules/SEC/incident-walkthrough-record.md` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the security test `S03` of `AC-SEC-PLT-51` passes, and `@owasp A09 AC-SEC-PLT-51` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 27: SecuritySettings (P0)  [ST-SEC01-020-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-020 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/config/test_security_settings.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).; `TC-SEC01-022-S02` (AC-SEC-PLT-29, story of the criterion owner) runs in the security suite
  - Files: `backend/config/security_settings.py` - New; `backend/config/__init__.py` - New; `backend/config/test_security_settings.py` - New (unit test beside the class)
  - Pseudo-code: `backend/config/security_settings.py`; `backend/config/test_security_settings.py`
  - Security: A05 AC-SEC-PLT-29
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-29` passes, and `@owasp A05 AC-SEC-PLT-29` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 28: TransportGuardMiddleware (P0)  [ST-SEC01-020-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-020 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/transport_guard_middleware.py` - New; `backend/apps/admin_api/middleware/transport_guard_middleware.py` - New; `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py`; `backend/apps/recognition_api/middleware/transport_guard_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 29: SecurityHeaderService, NoStorePolicy (P0)  [ST-SEC01-021-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-021 / AC-SEC01-021-01, AC-SEC01-021-02
  - Tests first: TC-SEC01-021-S01, TC-SEC01-021-S02; Unit test beside the class: `backend/libs/common/services/test_security_header_service.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).; `TC-SEC01-021-S01` (AC-SEC-PLT-10) in `backend/tests/security/test_headers
  - Files: `backend/libs/common/services/security_header_service.py` - New; `backend/libs/common/policies/no_store_policy.py` - New; `backend/libs/common/services/test_security_header_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/no_store_policy.py`; `backend/libs/common/services/security_header_service.py`; `backend/libs/common/services/test_security_header_service.py`
  - Security: A02 AC-SEC-PLT-10; A05 AC-SEC-PLT-25
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-10` passes, and `@owasp A02 AC-SEC-PLT-10` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-25` passes, and `@owasp A05 AC-SEC-PLT-25` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 30: SecurityHeadersMiddleware (P0)  [ST-SEC01-021-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-021 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_security_headers_middleware.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/security_headers_middleware.py` - New; `backend/apps/admin_api/middleware/security_headers_middleware.py` - New; `backend/apps/recognition_api/middleware/test_security_headers_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/security_headers_middleware.py`; `backend/apps/recognition_api/middleware/test_security_headers_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 31: (settings files) (P0)  [ST-SEC01-022-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-022 / AC-SEC01-022-02
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-022; the story's cases are closed in ST-SEC01-022-BE-03.
  - Files: `backend/Dockerfile` - Extend (exists in skeleton); `.dockerignore` - Extend (exists in skeleton); `.env.example` - Extend (exists in skeleton); `docker-compose.yml` - Extend (exists in skeleton); `scripts/db/init_roles.sql` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the security test `S02` of `AC-SEC-PLT-29` passes, and `@owasp A05 AC-SEC-PLT-29` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 32: GateResult, SecretsScanGate (P0)  [ST-SEC01-023-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-01
  - Tests first: TC-SEC01-023-S01; Unit test beside the class: `backend/scripts/test_gate_common.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S01` (AC-SEC-PLT-08) in `backend/scripts/test_gate_common.py` (card ST-SEC01-023-BE-0
  - Files: `backend/scripts/gate_common.py` - New; `backend/scripts/gate_secrets_scan.py` - New; `.gitleaks.toml` - New; `backend/scripts/test_gate_common.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_common.py`; `backend/scripts/test_gate_common.py`
  - Security: A02 AC-SEC-PLT-08
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-08` passes, and `@owasp A02 AC-SEC-PLT-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 33: LockFileGate (P0)  [ST-SEC01-023-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P3; results `test-results/pytest/2026-12-06_W1P3/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-03
  - Tests first: TC-SEC01-023-S03; Unit test beside the class: `backend/scripts/test_gate_lock_files.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S03` (AC-SEC-PLT-32) in `backend/scripts/test_gate_lock_files.py` (card ST-SEC01-
  - Files: `backend/scripts/gate_lock_files.py` - New; `renovate.json` - New; `backend/scripts/test_gate_lock_files.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_lock_files.py`; `backend/scripts/test_gate_lock_files.py`
  - Security: A06 AC-SEC-PLT-32
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-32` passes, and `@owasp A06 AC-SEC-PLT-32` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 34: SbomGate (P0)  [ST-SEC01-023-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-04
  - Tests first: TC-SEC01-023-S04; Unit test beside the class: `backend/scripts/test_gate_sbom.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S04` (AC-SEC-PLT-33) in `backend/scripts/test_gate_sbom.py` (card ST-SEC01-023-BE-04)
  - Files: `backend/scripts/gate_sbom.py` - New; `backend/scripts/test_gate_sbom.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_sbom.py`; `backend/scripts/test_gate_sbom.py`
  - Security: A06 AC-SEC-PLT-33
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S04` of `AC-SEC-PLT-33` passes, and `@owasp A06 AC-SEC-PLT-33` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 35: LockedInstallGate (P0)  [ST-SEC01-024-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-01
  - Tests first: TC-SEC01-024-S01; Unit test beside the class: `backend/scripts/test_gate_locked_install.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S01` (AC-SEC-PLT-34) in `backend/scripts/test_gate_locked_install.py` (card S
  - Files: `backend/scripts/gate_locked_install.py` - New; `backend/scripts/test_gate_locked_install.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_locked_install.py`; `backend/scripts/test_gate_locked_install.py`
  - Security: A06 AC-SEC-PLT-34
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-34` passes, and `@owasp A06 AC-SEC-PLT-34` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 36: PipelineSettingsGate (P0)  [ST-SEC01-024-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-02
  - Tests first: TC-SEC01-024-S02; Unit test beside the class: `backend/scripts/test_gate_pipeline_settings.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S02` (AC-SEC-PLT-35) in `backend/scripts/test_gate_pipeline_settings.py` (
  - Files: `backend/scripts/gate_pipeline_settings.py` - New; `docs/modules/SEC/evidence/pipeline-settings.json` - New; `backend/scripts/test_gate_pipeline_settings.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_pipeline_settings.py`; `backend/scripts/test_gate_pipeline_settings.py`
  - Security: A06 AC-SEC-PLT-35; A08 AC-SEC-PLT-35
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-35` passes, and `@owasp A06 AC-SEC-PLT-35` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-35` passes, and `@owasp A08 AC-SEC-PLT-35` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 37: ImageProvenanceGate (P0)  [ST-SEC01-024-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-03
  - Tests first: TC-SEC01-024-S03; Unit test beside the class: `backend/scripts/test_gate_image_provenance.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S03` (AC-SEC-PLT-43) in `backend/scripts/test_gate_image_provenance.py` (ca
  - Files: `backend/scripts/gate_image_provenance.py` - New; `backend/scripts/test_gate_image_provenance.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_image_provenance.py`; `backend/scripts/test_gate_image_provenance.py`
  - Security: A08 AC-SEC-PLT-43
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-43` passes, and `@owasp A08 AC-SEC-PLT-43` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 38: ModelIntegrityService (P0)  [ST-SEC01-024-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-04
  - Tests first: TC-SEC01-024-S04; Unit test beside the class: `backend/libs/ml_runtime/services/test_model_integrity_service.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S04` (AC-SEC-PLT-44) in `backend/tests/security/test_mod
  - Files: `backend/libs/ml_runtime/services/model_integrity_service.py` - New; `backend/models/models.manifest.json` - New; `backend/libs/ml_runtime/services/test_model_integrity_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/ml_runtime/services/model_integrity_service.py`; `backend/libs/ml_runtime/services/test_model_integrity_service.py`
  - Security: A08 AC-SEC-PLT-44
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S04` of `AC-SEC-PLT-44` passes, and `@owasp A08 AC-SEC-PLT-44` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 39: RequestIdMiddleware (P0)  [ST-SEC01-026-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_request_id_middleware.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/request_id_middleware.py` - New; `backend/apps/admin_api/middleware/request_id_middleware.py` - New; `backend/apps/recognition_api/middleware/test_request_id_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/request_id_middleware.py`; `backend/apps/recognition_api/middleware/test_request_id_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 40: BaseApiException, ServiceUnavailableException (P0)  [ST-SEC01-026-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/errors/test_base_exception.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).
  - Files: `backend/libs/common/errors/base_exception.py` - New; `backend/libs/common/errors/service_unavailable_exception.py` - New; `backend/libs/common/errors/test_base_exception.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/errors/base_exception.py`; `backend/libs/common/errors/service_unavailable_exception.py`; `backend/libs/common/errors/test_base_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 41: CircuitBreakerService, RetryPolicy (P0)  [ST-SEC01-027-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-027 / AC-SEC01-027-02
  - Tests first: TC-SEC01-027-S02; Unit test beside the class: `backend/libs/common/services/test_circuit_breaker_service.py` (supporting, no TC id; carries US-SEC01-027 and the criterion).; `TC-SEC01-027-S02` (AC-SEC-PLT-53) in `backend/tests/security/test_outside
  - Files: `backend/libs/common/services/circuit_breaker_service.py` - New; `backend/libs/common/policies/retry_policy.py` - New; `backend/libs/common/services/test_circuit_breaker_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/retry_policy.py`; `backend/libs/common/services/circuit_breaker_service.py`; `backend/libs/common/services/test_circuit_breaker_service.py`
  - Security: A10 AC-SEC-PLT-53
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-53` passes, and `@owasp A10 AC-SEC-PLT-53` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 42: OutsideSystemPort, OutsideSystemFake (P0)  [ST-SEC01-027-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-027 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-027; the story's cases are closed in ST-SEC01-027-BE-04.
  - Files: `backend/libs/common/ports/outside_system_port.py` - New; `backend/libs/common/services/outside_system_fakes.py` - New
  - Pseudo-code: `backend/libs/common/ports/outside_system_port.py`; `backend/libs/common/services/outside_system_fakes.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 43: SecurityTestKit (P0)  [ST-SEC01-028-IN-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-028; the story's cases are closed in ST-SEC01-028-IN-03.
  - Files: `backend/tests/security/conftest.py` - New; `backend/pyproject.toml` - Extend (exists in skeleton)
  - Pseudo-code: `backend/tests/security/conftest.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 44: SecurityReportBuilder (P0)  [ST-SEC01-028-IN-04]
  - Result (6 Dec 2026): built, tests passing; packet W1P4; results `test-results/pytest/2026-12-06_W1P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/scripts/test_security_report.py` (supporting, no TC id; carries US-SEC01-028 and the criterion).
  - Files: `backend/scripts/security_report.py` - New; `backend/scripts/test_security_report.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/security_report.py`; `backend/scripts/test_security_report.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 45: RouteInventoryHelper, TestRouteInventory, TestFailClosed (P0)  [ST-SEC01-001-BE-10]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-001 / AC-SEC01-001-01, AC-SEC01-001-02
  - Tests first: TC-SEC01-001-S01, TC-SEC01-001-S02; This card holds the tests; write them first.; `TC-SEC01-001-S01` (AC-SEC-PLT-01): `test_every_route_has_guard_or_public_entry`; `TC-SEC01-001-S02` (AC-SEC-PLT-23): `test_each_check_failing_ends_in_refusal`; This is the test-pack c
  - Files: `backend/tests/security/helpers/route_inventory_helper.py` - New; `backend/tests/security/test_route_inventory.py` - New; `backend/tests/security/test_fail_closed.py` - New
  - Pseudo-code: `backend/tests/security/helpers/route_inventory_helper.py`; `backend/tests/security/test_fail_closed.py`; `backend/tests/security/test_route_inventory.py`
  - Security: A01 AC-SEC-PLT-01
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-001-S01, TC-SEC01-001-S02; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 46: TenantScopeService (P0)  [ST-SEC01-002-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/access/services/test_tenant_scope_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/libs/access/services/tenant_scope_service.py` - New; `backend/libs/access/services/test_tenant_scope_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/tenant_scope_service.py`; `backend/libs/access/services/test_tenant_scope_service.py`
  - Depends on: ST-SEC01-002-BE-01 (TenantScope); ST-SEC01-002-BE-06 (TenantContextService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 47: TenantDependency (P0)  [ST-SEC01-002-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_tenant_dependency.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/tenant_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_tenant_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/tenant_dependency.py`; `backend/apps/recognition_api/dependencies/test_tenant_dependency.py`
  - Depends on: ST-SEC01-002-BE-01 (TenantScope)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 48: TenantScopedQueryService (P0)  [ST-SEC01-002-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / AC-SEC01-002-01
  - Tests first: TC-SEC01-002-S01; Unit test beside the class: `backend/libs/database/services/test_tenant_scoped_query_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).; `TC-SEC01-002-S01` (AC-SEC-PLT-02) in `backend/tests/security/test_t
  - Files: `backend/libs/database/services/tenant_scoped_query_service.py` - New; `backend/libs/database/services/test_tenant_scoped_query_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/tenant_scoped_query_service.py`; `backend/libs/database/services/test_tenant_scoped_query_service.py`
  - Security: A01 AC-SEC-PLT-02
  - Depends on: ST-SEC01-002-BE-01 (TenantScope); ST-SEC01-002-BE-06 (TenantContextService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-02` passes, and `@owasp A01 AC-SEC-PLT-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 49: RlsHelper (P0)  [ST-SEC01-002-BE-07]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / AC-SEC01-002-01
  - Tests first: TC-SEC01-002-S01; `TC-SEC01-002-S01` (AC-SEC-PLT-02) in `backend/tests/security/test_tenant_boundary.py` (card ST-SEC01-002-BE-08)
  - Files: `backend/migrations/rls_helper.py` - New
  - Pseudo-code: `backend/migrations/rls_helper.py`
  - Security: A01 AC-SEC-PLT-02
  - Depends on: ST-SEC01-002-BE-09 (Alembic set-up)
  - Acceptance: the security test `S01` of `AC-SEC-PLT-02` passes, and `@owasp A01 AC-SEC-PLT-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 50: TestTenantBoundary (P0)  [ST-SEC01-002-BE-08]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-002 / AC-SEC01-002-01
  - Tests first: TC-SEC01-002-S01; This card holds the tests; write them first.; `TC-SEC01-002-S01` (AC-SEC-PLT-02): `test_changed_id_returns_nothing`, `test_rls_second_lock`; This is the test-pack card of the story: it closes the story's tests and lists every case
  - Files: `backend/tests/security/test_tenant_boundary.py` - New
  - Pseudo-code: `backend/tests/security/test_tenant_boundary.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-002-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 51: RolePermissionPolicy (P0)  [ST-SEC01-003-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-003 / AC-SEC01-003-01
  - Tests first: TC-SEC01-003-S01; Unit test beside the class: `backend/libs/access/policies/test_role_permission_policy.py` (supporting, no TC id; carries US-SEC01-003 and the criterion).; `TC-SEC01-003-S01` (AC-SEC-PLT-03) in `backend/tests/security/test_role_dir
  - Files: `backend/libs/access/policies/role_permission_policy.py` - New; `backend/libs/access/policies/test_role_permission_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/policies/role_permission_policy.py`; `backend/libs/access/policies/test_role_permission_policy.py`
  - Security: A01 AC-SEC-PLT-03
  - Depends on: ST-SEC01-001-BE-06 (ForbiddenException) - story 001; ST-SEC01-003-BE-01 (RoleCode)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-03` passes, and `@owasp A01 AC-SEC-PLT-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 52: RestrictedActionRegister, TestRoleDirectCalls (P0)  [ST-SEC01-003-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-003 / AC-SEC01-003-01
  - Tests first: TC-SEC01-003-S01; This card holds the tests; write them first.; `TC-SEC01-003-S01` (AC-SEC-PLT-03): `test_direct_call_refused`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started fir
  - Files: `backend/tests/security/restricted_actions_register.py` - New; `backend/tests/security/test_role_direct_calls.py` - New
  - Pseudo-code: `backend/tests/security/restricted_actions_register.py`; `backend/tests/security/test_role_direct_calls.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-003-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 53: TestRoleChange (P0)  [ST-SEC01-004-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-004 / AC-SEC01-004-01
  - Tests first: TC-SEC01-004-S01; This card holds the tests; write them first.; `TC-SEC01-004-S01` (AC-SEC-PLT-04): `test_new_rights_apply_on_next_request`, `test_role_change_is_in_audit_log`; This is the test-pack card of the story: it closes the story's tests an
  - Files: `backend/tests/security/test_role_change.py` - New
  - Pseudo-code: `backend/tests/security/test_role_change.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-004-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 54: UnitOfWorkService, FailAtStepFake (P0)  [ST-SEC01-010-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P1; results `test-results/pytest/2026-12-06_W2P1/`
  - Story / criterion: US-SEC01-010 / AC-SEC01-010-02
  - Tests first: TC-SEC01-010-S02; Unit test beside the class: `backend/libs/database/services/test_unit_of_work_service.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).; `TC-SEC01-010-S02` (AC-SEC-PLT-24) in `backend/tests/security/test_idempote
  - Files: `backend/libs/database/services/unit_of_work_service.py` - New; `backend/libs/database/services/unit_of_work_fakes.py` - New; `backend/libs/database/services/test_unit_of_work_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/test_unit_of_work_service.py`; `backend/libs/database/services/unit_of_work_service.py`
  - Security: A04 AC-SEC-PLT-24
  - Depends on: ST-SEC01-002-BE-06 (TenantContextService) - story 002
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-24` passes, and `@owasp A04 AC-SEC-PLT-24` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 55: KeyVerificationService (P0)  [ST-SEC01-013-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/api_keys/services/test_key_verification_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).
  - Files: `backend/libs/api_keys/services/key_verification_service.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/services/test_key_verification_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/api_keys/services/key_verification_service.py`; `backend/libs/api_keys/services/test_key_verification_service.py`
  - Depends on: ST-SEC01-001-BE-01 (Principal) - story 001
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 56: SessionService (P0)  [ST-SEC01-015-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-015 / AC-SEC01-015-01
  - Tests first: TC-SEC01-015-S01; Unit test beside the class: `backend/libs/accounts/services/test_session_service.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).; `TC-SEC01-015-S01` (AC-SEC-PLT-38) in `backend/tests/security/test_sessions.py`,
  - Files: `backend/libs/accounts/services/session_service.py` - New; `backend/libs/accounts/services/test_session_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/session_service.py`; `backend/libs/accounts/services/test_session_service.py`
  - Security: A07 AC-SEC-PLT-38
  - Depends on: ST-SEC01-013-BE-01 (SecureTokenService) - story 013; ST-SEC01-015-BE-01 (SessionTimePolicy); ST-SEC01-015-BE-02 (SessionRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-38` passes, and `@owasp A07 AC-SEC-PLT-38` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 57: LogMaskingService (P0)  [ST-SEC01-017-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-02
  - Tests first: TC-SEC01-017-S02; Unit test beside the class: `backend/libs/observability/services/test_log_masking_service.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).; `TC-SEC01-017-S02` (AC-SEC-PLT-48) in `backend/scripts/test_gate_log_sc
  - Files: `backend/libs/observability/services/log_masking_service.py` - New; `backend/libs/observability/services/test_log_masking_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/observability/services/log_masking_service.py`; `backend/libs/observability/services/test_log_masking_service.py`
  - Security: A02 AC-SEC-PLT-48
  - Depends on: ST-SEC01-006-BE-02 (LineBreakSanitizerService) - story 006; ST-SEC01-017-BE-01 (SensitiveFieldPolicy)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-48` passes, and `@owasp A02 AC-SEC-PLT-48` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 58: BasePresenter (P0)  [ST-SEC01-017-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/presenters/test_base_presenter.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).
  - Files: `backend/apps/recognition_api/presenters/base_presenter.py` - New; `backend/apps/admin_api/presenters/base_presenter.py` - New; `backend/apps/recognition_api/presenters/test_base_presenter.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/presenters/base_presenter.py`; `backend/apps/recognition_api/presenters/test_base_presenter.py`
  - Depends on: ST-SEC01-017-BE-01 (SensitiveFieldPolicy)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 59: LogScanGate (P0)  [ST-SEC01-017-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-02
  - Tests first: TC-SEC01-017-S02; Unit test beside the class: `backend/scripts/test_gate_log_scan.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).; `TC-SEC01-017-S02` (AC-SEC-PLT-48) in `backend/scripts/test_gate_log_scan.py` (card ST-SEC01-017-
  - Files: `backend/scripts/gate_log_scan.py` - New; `backend/scripts/test_gate_log_scan.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_log_scan.py`; `backend/scripts/test_gate_log_scan.py`
  - Security: A09 AC-SEC-PLT-48
  - Depends on: ST-SEC01-023-BE-01 (GateResult) - story 023
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-48` passes, and `@owasp A09 AC-SEC-PLT-48` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 60: TestMasking (P0)  [ST-SEC01-017-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-017 / AC-SEC01-017-01
  - Tests first: TC-SEC01-017-S01; This card holds the tests; write them first.; `TC-SEC01-017-S01` (AC-SEC-PLT-09): `test_response_leaves_out_field`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is start
  - Files: `backend/tests/security/test_masking.py` - New
  - Pseudo-code: `backend/tests/security/test_masking.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-017-S01, TC-SEC01-017-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 61: AuditChainService (P0)  [ST-SEC01-018-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/audit/services/test_audit_chain_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).
  - Files: `backend/libs/audit/services/audit_chain_service.py` - New; `backend/libs/audit/services/test_audit_chain_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_chain_service.py`; `backend/libs/audit/services/test_audit_chain_service.py`
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 62: AuditVerifyService (P0)  [ST-SEC01-018-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / AC-SEC01-018-01
  - Tests first: TC-SEC01-018-S01; Unit test beside the class: `backend/libs/audit/services/test_audit_verify_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).; `TC-SEC01-018-S01` (AC-SEC-PLT-45) in `backend/tests/security/test_audit_event
  - Files: `backend/libs/audit/services/audit_verify_service.py` - New; `backend/libs/audit/services/test_audit_verify_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_verify_service.py`; `backend/libs/audit/services/test_audit_verify_service.py`
  - Security: A08 AC-SEC-PLT-45
  - Depends on: ST-SEC01-018-BE-02 (AuditLogRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-45` passes, and `@owasp A08 AC-SEC-PLT-45` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 63: AuditRetentionService, InMemoryAuditWriter (P0)  [ST-SEC01-018-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/audit/services/test_audit_retention_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).
  - Files: `backend/libs/audit/services/audit_retention_service.py` - New; `backend/libs/audit/services/audit_fakes.py` - New; `backend/libs/audit/services/test_audit_retention_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_retention_service.py`; `backend/libs/audit/services/test_audit_retention_service.py`
  - Depends on: ST-SEC01-018-BE-02 (AuditLogRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 64: TestAuditEvents, TestAuditChain (P0)  [ST-SEC01-018-BE-09]
  - Result (6 Dec 2026): built, tests passing; packet W2P2; results `test-results/pytest/2026-12-06_W2P2/`
  - Story / criterion: US-SEC01-018 / AC-SEC01-018-01, AC-SEC01-018-02
  - Tests first: TC-SEC01-018-S01, TC-SEC01-018-S02; This card holds the tests; write them first.; `TC-SEC01-018-S01` (AC-SEC-PLT-45): `test_changed_or_removed_entry_detected`; `TC-SEC01-018-S02` (AC-SEC-PLT-47): `test_changed_or_removed_entry_detected`; This is the test-pack card o
  - Files: `backend/tests/security/test_audit_events.py` - New; `backend/tests/security/test_audit_chain.py` - New
  - Pseudo-code: `backend/tests/security/test_audit_chain.py`; `backend/tests/security/test_audit_events.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-018-S01, TC-SEC01-018-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 65: (migration) (P0)  [ST-SEC01-018-BE-10]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/migrations/versions/0003_audit_log.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-018-BE-02 (AuditLogModel); ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 66: AlertRulesCheck, LogStoreSettingsCheck (P0)  [ST-SEC01-019-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-019 / AC-SEC01-019-01, AC-SEC01-019-02
  - Tests first: TC-SEC01-019-S01, TC-SEC01-019-S02; This card holds the tests; write them first.; `TC-SEC01-019-S01` (AC-SEC-PLT-49): see Classes and methods; `TC-SEC01-019-S02` (AC-SEC-PLT-50): see Classes and methods; This is the test-pack card of the story: it closes the story's
  - Files: `backend/tests/security/test_alert_rules.py` - New; `backend/tests/security/test_log_store_settings.py` - New
  - Pseudo-code: `backend/tests/security/test_alert_rules.py`; `backend/tests/security/test_log_store_settings.py`
  - Security: A09 AC-SEC-PLT-49; A09 AC-SEC-PLT-50
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-019-S01, TC-SEC01-019-S02, TC-SEC01-019-S03; the security test `S01` of `AC-SEC-PLT-49` passes, and `@owasp A09 AC-SEC-PLT-49` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-50` passes, and `@owasp A09 AC-SEC-PLT-50` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 67: TransportGuardService (P0)  [ST-SEC01-020-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-020 / AC-SEC01-020-01
  - Tests first: TC-SEC01-020-S01; Unit test beside the class: `backend/libs/common/services/test_transport_guard_service.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).; `TC-SEC01-020-S01` (AC-SEC-PLT-05) in `backend/tests/security/test_transpo
  - Files: `backend/libs/common/services/transport_guard_service.py` - New; `backend/libs/common/services/test_transport_guard_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/test_transport_guard_service.py`; `backend/libs/common/services/transport_guard_service.py`
  - Security: A02 AC-SEC-PLT-05
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-05` passes, and `@owasp A02 AC-SEC-PLT-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 68: TestTransport, InfrastructureEvidenceCheck (P0)  [ST-SEC01-020-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-020 / AC-SEC01-020-01, AC-SEC01-020-02
  - Tests first: TC-SEC01-020-S01, TC-SEC01-020-S02; This card holds the tests; write them first.; `TC-SEC01-020-S01` (AC-SEC-PLT-05): `test_plain_http_redirected_or_refused`; `TC-SEC01-020-S02` (AC-SEC-PLT-06): see Classes and methods; This is the test-pack card of the story: it cl
  - Files: `backend/tests/security/test_transport.py` - New; `backend/tests/security/test_infrastructure_evidence.py` - New; `docs/modules/SEC/evidence/infrastructure-evidence.json` - New
  - Pseudo-code: `backend/tests/security/test_infrastructure_evidence.py`; `backend/tests/security/test_transport.py`
  - Security: A02 AC-SEC-PLT-06
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-020-S01, TC-SEC01-020-S02; the security test `S02` of `AC-SEC-PLT-06` passes, and `@owasp A02 AC-SEC-PLT-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 69: OriginAllowListMiddleware (P0)  [ST-SEC01-021-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-021 / AC-SEC01-021-03
  - Tests first: TC-SEC01-021-S03; Unit test beside the class: `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).; `TC-SEC01-021-S03` (AC-SEC-PLT-26) in `backend/tests/security/te
  - Files: `backend/apps/admin_api/middleware/origin_allow_list_middleware.py` - New; `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/middleware/origin_allow_list_middleware.py`; `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py`
  - Security: A05 AC-SEC-PLT-26
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-26` passes, and `@owasp A05 AC-SEC-PLT-26` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 70: TestHeaders, TestCors (P0)  [ST-SEC01-021-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-021 / AC-SEC01-021-01, AC-SEC01-021-02, AC-SEC01-021-03
  - Tests first: TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03; This card holds the tests; write them first.; `TC-SEC01-021-S01` (AC-SEC-PLT-10): `test_no_store_on_sensitive_routes`; `TC-SEC01-021-S02` (AC-SEC-PLT-25): `test_header_set_on_sample_of_routes`; `TC-SEC01-021-S03` (AC-SEC-PLT-26): 
  - Files: `backend/tests/security/test_headers.py` - New; `backend/tests/security/test_cors.py` - New
  - Pseudo-code: `backend/tests/security/test_cors.py`; `backend/tests/security/test_headers.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 71: buildSecurityHeaders (P0)  [ST-SEC01-021-FE-01]
  - Result (6 Dec 2026): written; 14 cases checked with a node shim only: Vitest is not installed (no frontend package.json yet); packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-021 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-021; the story's cases are closed in ST-SEC01-021-BE-04.
  - Files: `frontend/next.config.ts` - New; `frontend/src/lib/security-headers.ts` - New
  - Pseudo-code: `frontend/next.config.ts`; `frontend/src/lib/security-headers.ts`
  - Depends on: ST-SEC01-021-BE-01 (SecurityHeaderService)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 72: ProductionProfileValidator (P0)  [ST-SEC01-022-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-022 / AC-SEC01-022-01
  - Tests first: TC-SEC01-022-S01; Unit test beside the class: `backend/config/test_production_profile.py` (supporting, no TC id; carries US-SEC01-022 and the criterion).; `TC-SEC01-022-S01` (AC-SEC-PLT-27) in `backend/tests/security/test_production_profile.py`, `b
  - Files: `backend/config/production_profile.py` - New; `backend/config/test_production_profile.py` - New (unit test beside the class)
  - Pseudo-code: `backend/config/production_profile.py`; `backend/config/test_production_profile.py`
  - Security: A05 AC-SEC-PLT-27
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-27` passes, and `@owasp A05 AC-SEC-PLT-27` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 73: TestProductionProfile, ContainerSettingsCheck (P0)  [ST-SEC01-022-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-022 / AC-SEC01-022-01, AC-SEC01-022-02, AC-SEC01-022-03
  - Tests first: TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03; This card holds the tests; write them first.; `TC-SEC01-022-S01` (AC-SEC-PLT-27): `test_production_profile_is_closed`; `TC-SEC01-022-S02` (AC-SEC-PLT-29): `test_production_profile_is_closed`; `TC-SEC01-022-S03` (AC-SEC-PLT-30): se
  - Files: `backend/tests/security/test_production_profile.py` - New; `backend/tests/security/test_container_settings.py` - New
  - Pseudo-code: `backend/tests/security/test_container_settings.py`; `backend/tests/security/test_production_profile.py`
  - Security: A05 AC-SEC-PLT-30
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03; the security test `S03` of `AC-SEC-PLT-30` passes, and `@owasp A05 AC-SEC-PLT-30` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 74: DependencyAuditGate (P0)  [ST-SEC01-023-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P3; results `test-results/pytest/2026-12-06_W2P3/`
  - Story / criterion: US-SEC01-023 / AC-SEC01-023-02
  - Tests first: TC-SEC01-023-S02; Unit test beside the class: `backend/scripts/test_gate_dependency_audit.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).; `TC-SEC01-023-S02` (AC-SEC-PLT-31) in `backend/scripts/test_gate_dependency_audit.py` (ca
  - Files: `backend/scripts/gate_dependency_audit.py` - New; `backend/scripts/test_gate_dependency_audit.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_dependency_audit.py`; `backend/scripts/test_gate_dependency_audit.py`
  - Security: A06 AC-SEC-PLT-31
  - Depends on: ST-SEC01-023-BE-01 (GateResult)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-31` passes, and `@owasp A06 AC-SEC-PLT-31` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 75: (pipeline file) (P0)  [ST-SEC01-023-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-023 / supporting card (no criterion of its own; serves the story)
  - Tests first: This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-023-S01, TC-SEC01-023-S02, TC-SEC01-023-S03, TC-SEC01-023-S04. They run through the suite this card builds; it is started first and closed when 
  - Files: `Jenkinsfile` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 76: ModelFetchScript (P0)  [ST-SEC01-024-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-01
  - Tests first: TC-SEC01-024-S01; Unit test beside the class: `backend/scripts/test_fetch_models.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).; `TC-SEC01-024-S01` (AC-SEC-PLT-34) in `backend/scripts/test_gate_locked_install.py` (card ST-SEC01
  - Files: `backend/scripts/fetch_models.py` - New; `backend/scripts/test_fetch_models.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/fetch_models.py`; `backend/scripts/test_fetch_models.py`
  - Security: A08 AC-SEC-PLT-34
  - Depends on: ST-SEC01-024-BE-04 (ModelIntegrityService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-34` passes, and `@owasp A08 AC-SEC-PLT-34` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 77: TestModelTamper (P0)  [ST-SEC01-024-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-024 / AC-SEC01-024-04
  - Tests first: TC-SEC01-024-S04; This card holds the tests; write them first.; `TC-SEC01-024-S04` (AC-SEC-PLT-44): `test_changed_model_refused_at_fetch_and_start`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 
  - Files: `backend/tests/security/test_model_tamper.py` - New
  - Pseudo-code: `backend/tests/security/test_model_tamper.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-024-S01, TC-SEC01-024-S02, TC-SEC01-024-S03, TC-SEC01-024-S04; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 78: ThreatNoteDocument (P0)  [ST-SEC01-025-BE-01]
  - Result (6 Dec 2026): threat notes written and checked against the code; the dated review row is an OWNER ACTION (xfail until recorded); packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-025 / AC-SEC01-025-01
  - Tests first: TC-SEC01-025-S01; `TC-SEC01-025-S01` (AC-SEC-PLT-22) in `docs/modules/SEC/THREAT-NOTES-v0.1.md` (card ST-SEC01-025-BE-01); This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-025-S01. They run through the suite this c
  - Files: `docs/modules/SEC/THREAT-NOTES-v0.1.md` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the security test `S01` of `AC-SEC-PLT-22` passes, and `@owasp A04 AC-SEC-PLT-22` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 79: TestForcedErrors (P0)  [ST-SEC01-026-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-026 / AC-SEC01-026-01
  - Tests first: TC-SEC01-026-S01; This card holds the tests; write them first.; `TC-SEC01-026-S01` (AC-SEC-PLT-28): `test_no_stack_query_path_or_library_name`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). I
  - Files: `backend/tests/security/test_forced_errors.py` - New
  - Pseudo-code: `backend/tests/security/test_forced_errors.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-026-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 80: OutsideCallService (P0)  [ST-SEC01-027-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-027 / AC-SEC01-027-01
  - Tests first: TC-SEC01-027-S01; Unit test beside the class: `backend/libs/common/services/test_outside_call_service.py` (supporting, no TC id; carries US-SEC01-027 and the criterion).; `TC-SEC01-027-S01` (AC-SEC-PLT-52) in `backend/tests/security/test_outside_ca
  - Files: `backend/libs/common/services/outside_call_service.py` - New; `backend/libs/common/services/test_outside_call_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/outside_call_service.py`; `backend/libs/common/services/test_outside_call_service.py`
  - Security: A10 AC-SEC-PLT-52
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020; ST-SEC01-026-BE-02 (ServiceUnavailableException) - story 026; ST-SEC01-027-BE-02 (CircuitBreakerService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-52` passes, and `@owasp A10 AC-SEC-PLT-52` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 81: TestOutsideCalls (P0)  [ST-SEC01-027-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-027 / AC-SEC01-027-01, AC-SEC01-027-02
  - Tests first: TC-SEC01-027-S01, TC-SEC01-027-S02; This card holds the tests; write them first.; `TC-SEC01-027-S01` (AC-SEC-PLT-52): `test_timeout_and_no_internal_detail`; `TC-SEC01-027-S02` (AC-SEC-PLT-53): `test_retries_wait_longer_then_stop`; This is the test-pack card of the s
  - Files: `backend/tests/security/test_outside_calls.py` - New
  - Pseudo-code: `backend/tests/security/test_outside_calls.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-027-S01, TC-SEC01-027-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 82: TestStandardErrorBody (P0)  [ST-SEC01-028-IN-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: This card holds the tests; write them first.
  - Files: `backend/tests/security/test_standard_error_body.py` - New
  - Pseudo-code: `backend/tests/security/test_standard_error_body.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit)
  - Acceptance: every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 83: StandardErrorSpec (P0)  [ST-SEC01-028-IN-05]
  - Result (6 Dec 2026): spec written; NOT RUN: Playwright is not installed (no frontend package.json yet); packet W2P4; results `test-results/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: This card holds the tests; write them first.
  - Files: `frontend/tests/e2e/standard-error.spec.ts` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit)
  - Acceptance: every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 84: ApiKeyAuthenticationService (P0)  [ST-SEC01-001-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/access/services/test_api_key_authentication_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/libs/access/services/api_key_authentication_service.py` - New; `backend/libs/access/services/test_api_key_authentication_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/api_key_authentication_service.py`; `backend/libs/access/services/test_api_key_authentication_service.py`
  - Depends on: ST-SEC01-001-BE-01 (Principal); ST-SEC01-005-BE-03 (IdentifierPolicy) - story 005; ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009; ST-SEC01-011-BE-05 (KeyCacheService) - story 011; ST-SEC01-013-BE-04 (KeyVerificationService) - story 013
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 85: SessionAuthenticationService (P0)  [ST-SEC01-001-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / AC-SEC01-001-02
  - Tests first: TC-SEC01-001-S02; Unit test beside the class: `backend/libs/access/services/test_session_authentication_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).; `TC-SEC01-001-S02` (AC-SEC-PLT-23) in `backend/tests/security/test_
  - Files: `backend/libs/access/services/session_authentication_service.py` - New; `backend/libs/access/services/test_session_authentication_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/session_authentication_service.py`; `backend/libs/access/services/test_session_authentication_service.py`
  - Security: A01 AC-SEC-PLT-23
  - Depends on: ST-SEC01-001-BE-01 (Principal); ST-SEC01-014-BE-02 (UserRepository) - story 014; ST-SEC01-015-BE-01 (SessionTimePolicy) - story 015; ST-SEC01-015-BE-03 (SessionService) - story 015
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-23` passes, and `@owasp A01 AC-SEC-PLT-23` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 86: (migration) (P0)  [ST-SEC01-002-BE-10]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-002 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-002; the story's cases are closed in ST-SEC01-002-BE-08.
  - Files: `backend/migrations/versions/0004_row_level_security.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-07 (RlsHelper); ST-SEC01-002-BE-09 (Alembic set-up)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 87: AuditService (P0)  [ST-SEC01-018-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `test-results/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-018 / AC-SEC01-018-02
  - Tests first: TC-SEC01-018-S02; Unit test beside the class: `backend/libs/audit/services/test_audit_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).; `TC-SEC01-018-S02` (AC-SEC-PLT-47) in `backend/tests/security/test_audit_events.py`, 
  - Files: `backend/libs/audit/services/audit_service.py` - New; `backend/libs/audit/services/test_audit_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/audit/services/audit_service.py`; `backend/libs/audit/services/test_audit_service.py`
  - Security: A09 AC-SEC-PLT-04; A09 AC-SEC-PLT-47
  - Depends on: ST-SEC01-010-BE-03 (UnitOfWorkService) - story 010; ST-SEC01-014-BE-01 (ClockService) - story 014; ST-SEC01-017-BE-01 (SensitiveFieldPolicy) - story 017; ST-SEC01-018-BE-02 (AuditLogRepository); ST-SEC01-018-BE-04 (AuditChainService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-04` passes, and `@owasp A09 AC-SEC-PLT-04` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-47` passes, and `@owasp A09 AC-SEC-PLT-47` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 88: AuditRetentionTask, AuditIntegrityTask, VerifyAuditChainCommand (P0)  [ST-SEC01-018-BE-07]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `test-results/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/scheduler/tasks/test_audit_retention_task.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).
  - Files: `backend/apps/scheduler/tasks/audit_retention_task.py` - New; `backend/apps/scheduler/tasks/audit_integrity_task.py` - New; `backend/apps/control_panel/commands/verify_audit_chain_command.py` - New; `backend/apps/scheduler/tasks/test_audit_retention_task.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/control_panel/commands/verify_audit_chain_command.py`; `backend/apps/scheduler/tasks/audit_integrity_task.py`; `backend/apps/scheduler/tasks/audit_retention_task.py`; `backend/apps/scheduler/tasks/test_audit_retention_task.py`
  - Depends on: ST-SEC01-018-BE-05 (AuditVerifyService); ST-SEC01-019-BE-01 (MetricsService) - story 019
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 89: LogSettings (P0)  [ST-SEC01-019-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `test-results/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-019 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-019; the story's cases are closed in ST-SEC01-019-BE-05.
  - Files: `backend/config/log_settings.py` - New
  - Pseudo-code: `backend/config/log_settings.py`
  - Depends on: ST-SEC01-019-BE-05 (LogStoreSettingsCheck)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 90: ErrorBodyModel, ErrorBodyService (P0)  [ST-SEC01-026-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `test-results/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-026 / AC-SEC01-026-01
  - Tests first: TC-SEC01-026-S01; Unit test beside the class: `backend/libs/common/models/test_error_body_model.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).; `TC-SEC01-026-S01` (AC-SEC-PLT-28) in `backend/tests/security/test_forced_errors.py
  - Files: `backend/libs/common/models/error_body_model.py` - New; `backend/libs/common/services/error_body_service.py` - New; `backend/libs/common/models/test_error_body_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/error_body_model.py`; `backend/libs/common/models/test_error_body_model.py`; `backend/libs/common/services/error_body_service.py`
  - Security: A05 AC-SEC-PLT-28
  - Depends on: ST-SEC01-017-BE-02 (LogMaskingService) - story 017; ST-SEC01-019-BE-02 (SecurityLogService) - story 019; ST-SEC01-026-BE-02 (BaseApiException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-28` passes, and `@owasp A05 AC-SEC-PLT-28` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 91: create_app (P0)  [ST-SEC01-026-BE-05]
  - Result (6 Dec 2026): create_app built in both apps (error handlers, request id, headers, transport guard, origin list); replaced the skeleton files as decided.
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-026; the story's cases are closed in ST-SEC01-026-BE-06.
  - Files: `backend/apps/recognition_api/main.py` - Extend (exists in skeleton); `backend/apps/admin_api/main.py` - Extend (exists in skeleton)
  - Pseudo-code: `backend/apps/recognition_api/main.py`
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020; ST-SEC01-022-BE-01 (ProductionProfileValidator) - story 022; ST-SEC01-026-BE-02 (BaseApiException)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 92: SecuritySuiteRunner (P0)  [ST-SEC01-028-IN-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `test-results/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-028 / AC-SEC01-028-01, AC-SEC01-028-02
  - Tests first: This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-028-S01, TC-SEC01-028-S02. They run through the suite this card builds; it is started first and closed when all of them pass.
  - Files: `backend/scripts/run_security_suite.py` - New; `scripts/check.sh` - Extend (exists in skeleton); `Makefile` - Extend (exists in skeleton)
  - Pseudo-code: `backend/scripts/run_security_suite.py`
  - Depends on: ST-SEC01-001-BE-10 (RouteInventoryHelper) - story 001; ST-SEC01-006-BE-05 (StaticRulesGate) - story 006; ST-SEC01-017-BE-04 (LogScanGate) - story 017; ST-SEC01-023-BE-01 (SecretsScanGate) - story 023; ST-SEC01-028-IN-01 (SecurityTestKit); ST-SEC01-028-IN-02 (TestStandardErrorBody); ST-SEC01-028-IN-04 (SecurityReportBuilder)
  - Acceptance: the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-03` passes, and `@owasp A01 AC-SEC-PLT-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 93: AccessGuardService (P0)  [ST-SEC01-001-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / AC-SEC01-001-01, AC-SEC01-001-02
  - Tests first: TC-SEC01-001-S01, TC-SEC01-001-S02; Unit test beside the class: `backend/libs/access/services/test_access_guard_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).; `TC-SEC01-001-S01` (AC-SEC-PLT-01) in `backend/tests/security/test_route_inve
  - Files: `backend/libs/access/services/access_guard_service.py` - New; `backend/libs/access/services/test_access_guard_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/access_guard_service.py`; `backend/libs/access/services/test_access_guard_service.py`
  - Security: A01 AC-SEC-PLT-01; A04 AC-SEC-PLT-23
  - Depends on: ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003; ST-SEC01-018-BE-03 (AuditService) - story 018; ST-SEC01-019-BE-01 (MetricsService) - story 019; ST-SEC01-019-BE-02 (SecurityLogService) - story 019; ST-SEC01-026-BE-02 (ServiceUnavailableException) - story 026
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-23` passes, and `@owasp A04 AC-SEC-PLT-23` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 94: UserService (P0)  [ST-SEC01-004-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-004 / AC-SEC01-004-01
  - Tests first: TC-SEC01-004-S01; Unit test beside the class: `backend/libs/accounts/services/test_user_service.py` (supporting, no TC id; carries US-SEC01-004 and the criterion).; `TC-SEC01-004-S01` (AC-SEC-PLT-04) in `backend/tests/security/test_role_change.py` 
  - Files: `backend/libs/accounts/services/user_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_user_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/test_user_service.py`; `backend/libs/accounts/services/user_service.py`
  - Security: A01 AC-SEC-PLT-04
  - Depends on: ST-SEC01-003-BE-01 (RoleCode) - story 003; ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003; ST-SEC01-010-BE-03 (UnitOfWorkService) - story 010; ST-SEC01-014-BE-02 (UserRepository) - story 014; ST-SEC01-018-BE-03 (AuditService) - story 018
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-04` passes, and `@owasp A01 AC-SEC-PLT-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 95: (doors) (P0)  [ST-SEC01-018-BE-08]
  - Result (6 Dec 2026): library doors filled for all libraries; replaced the skeleton doors as decided.
  - Story / criterion: US-SEC01-018 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09.
  - Files: `backend/libs/audit/__init__.py` - Extend (exists in skeleton); `backend/libs/observability/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-018-BE-01 (AuditAction); ST-SEC01-018-BE-02 (AuditLogModel); ST-SEC01-018-BE-03 (AuditService); ST-SEC01-018-BE-04 (AuditChainService); ST-SEC01-018-BE-05 (AuditVerifyService); ST-SEC01-018-BE-06 (AuditRetentionService)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 96: ErrorPresenter (P0)  [ST-SEC01-026-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W3P2; results `test-results/pytest/2026-12-06_W3P2/`
  - Story / criterion: US-SEC01-026 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/presenters/test_error_presenter.py` (supporting, no TC id; carries US-SEC01-026 and the criterion).
  - Files: `backend/apps/recognition_api/presenters/error_presenter.py` - New; `backend/apps/admin_api/presenters/error_presenter.py` - New; `backend/apps/recognition_api/presenters/test_error_presenter.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/presenters/error_presenter.py`; `backend/apps/recognition_api/presenters/test_error_presenter.py`
  - Depends on: ST-SEC01-026-BE-02 (BaseApiException); ST-SEC01-026-BE-03 (ErrorBodyService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 97: (door) (P0)  [ST-SEC01-001-BE-07]
  - Result (6 Dec 2026): library door of libs/access (and the others) filled by the lead.
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-001; the story's cases are closed in ST-SEC01-001-BE-10.
  - Files: `backend/libs/access/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003; ST-SEC01-001-BE-02 (PublicRoutePolicy); ST-SEC01-001-BE-03 (ApiKeyAuthenticationService); ST-SEC01-001-BE-04 (SessionAuthenticationService); ST-SEC01-002-BE-02 (TenantScopeService) - story 002; ST-SEC01-001-BE-05 (AccessGuardService); ST-SEC01-001-BE-06 (UnauthorizedException)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 98: ApiKeyDependency (P0)  [ST-SEC01-001-BE-08]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_api_key_dependency.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/api_key_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_api_key_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/api_key_dependency.py`; `backend/apps/recognition_api/dependencies/test_api_key_dependency.py`
  - Depends on: ST-SEC01-001-BE-05 (AccessGuardService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 99: SessionDependency (P0)  [ST-SEC01-001-BE-09]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `test-results/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_session_dependency.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/session_dependency.py` - New; `backend/apps/admin_api/dependencies/test_session_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/session_dependency.py`; `backend/apps/admin_api/dependencies/test_session_dependency.py`
  - Depends on: ST-SEC01-001-BE-05 (AccessGuardService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 100: Regression and close. Re-run every test of this sprint plus the baseline, save to `sprints/S01/test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): done; closing run 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `test-results/regression/2026-12-06_closing/`, `security/2026-12-06_closing/`, `summary.md`.
  - Acceptance: baseline cases all still pass, none newly skipped; a skipped case names the later story that owns it (S02 remainder or other epics).

## Added during the sprint (6 December 2026)
- [x] Task A1: ConflictException (card ST-SEC01-009-BE-04, story US-SEC01-009 and 010), supporting test only (P0)  [ST-SEC01-009-BE-04]
  - Why: KeyStatusPolicy (Task 13) imports it; the card was outside the closure computed for this sprint, so it was added by the lead. S02 loses one Small card.
  - Result (6 Dec 2026): built with its test (`libs/common/errors/conflict_exception.py`).
- [x] Task A2: UnauthorizedException and ForbiddenException moved to `libs/common/errors` (they were in `libs/access`) so `accounts` and `api_keys` no longer import a higher layer (structure rule B3). They now subclass BaseApiException. Result: structure check PASS, 0 violations.
