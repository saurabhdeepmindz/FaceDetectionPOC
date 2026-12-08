# Tasks R1 / S02 - EPIC-SEC-01 security baseline: stories 003, 005, 006, 009

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S01 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: RoleCode, PermissionCode (P0)  [ST-SEC01-003-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-003 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-003; the story's cases are closed in ST-SEC01-003-BE-04.
  - Files: `backend/libs/common/enums/role_code_enum.py` - New; `backend/libs/common/enums/permission_code_enum.py` - New
  - Pseudo-code: `backend/libs/common/enums/permission_code_enum.py`; `backend/libs/common/enums/role_code_enum.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: RoleDependency (P0)  [ST-SEC01-003-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-003 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_role_dependency.py` (supporting, no TC id; carries US-SEC01-003 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/role_dependency.py` - New; `backend/apps/admin_api/dependencies/test_role_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/role_dependency.py`; `backend/apps/admin_api/dependencies/test_role_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: IdentifierPolicy (P0)  [ST-SEC01-005-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/policies/test_identifier_policy.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).
  - Files: `backend/libs/common/policies/identifier_policy.py` - New; `backend/libs/common/policies/test_identifier_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/identifier_policy.py`; `backend/libs/common/policies/test_identifier_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: LineBreakSanitizerService (P0)  [ST-SEC01-006-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P1/`
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-02
  - Tests first: TC-SEC01-006-S02; Unit test beside the class: `backend/libs/common/services/test_line_break_sanitizer_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).; `TC-SEC01-006-S02` (AC-SEC-PLT-17) in `backend/tests/security/test_in
  - Files: `backend/libs/common/services/line_break_sanitizer_service.py` - New; `backend/libs/common/services/test_line_break_sanitizer_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/line_break_sanitizer_service.py`; `backend/libs/common/services/test_line_break_sanitizer_service.py`
  - Security: A03 AC-SEC-PLT-17
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-17` passes, and `@owasp A03 AC-SEC-PLT-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: StaticRulesGate (P0)  [ST-SEC01-006-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-01, AC-SEC01-006-03
  - Tests first: TC-SEC01-006-S01, TC-SEC01-006-S03; Unit test beside the class: `backend/scripts/test_gate_static_rules.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).; `TC-SEC01-006-S03` (AC-SEC-PLT-18) in `backend/scripts/test_gate_static_rules.py` (card ST-SE
  - Files: `backend/scripts/gate_static_rules.py` - New; `backend/scripts/test_gate_static_rules.py` - New (unit test beside the class)
  - Pseudo-code: `backend/scripts/gate_static_rules.py`; `backend/scripts/test_gate_static_rules.py`
  - Security: A03 AC-SEC-PLT-18
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-18` passes, and `@owasp A03 AC-SEC-PLT-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: KeyStatusPolicy (P0)  [ST-SEC01-009-BE-03]
  - Result (6 Dec 2026): ConflictException (card 009-BE-04) was added to this sprint by the lead: KeyStatusPolicy needs it; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/api_keys/policies/test_key_status_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).
  - Files: `backend/libs/api_keys/policies/key_status_policy.py` - New; `backend/libs/api_keys/policies/test_key_status_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/api_keys/policies/key_status_policy.py`; `backend/libs/api_keys/policies/test_key_status_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 9: Release gate R1: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
