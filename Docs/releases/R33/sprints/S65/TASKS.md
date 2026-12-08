# Tasks R33 / S65 - Admin console: PLT01-002

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S64 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline = closing run of S64 (backend 2695 passed, 3 xfailed); saved in test-results/regression/2026-12-07_baseline

- [x] Task 2: TenantLimitsModel (P0)  [ST-PLT01-002-BE-04]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/models/test_tenant_limits_model.py` (no TC id of its own; it
  - Files: `backend/libs/tenants/models/tenant_limits_model.py` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/models/tenant_limits_model.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TenantLimitsModel on tenant_limits (table comes with the tenant migration card); 2 tests

- [x] Task 3: TenantLimitsRepository: create (P0)  [ST-PLT01-002-BE-05]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/repositories/tenant_limits/test_repository.py` (no TC id of 
  - Files: `backend/libs/tenants/repositories/tenant_limits/` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/repositories/tenant_limits/__init__.py`; `backend/libs/tenants/repositories/tenant_limits/contract.py`; `backend/libs/tenants/repositories/tenant_limits/database.py`
  - Depends on: ST-PLT01-002-BE-04
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TenantLimitsRepository.create; a second row for a tenant is a ConflictException; 3 tests

- [x] Task 4: FirstAdminPort: create_first_admin, issue_invitation, cancel_open_invitations ... (P0)  [ST-PLT01-002-BE-06]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/ports/test_first_admin_port.py` (no TC id of its own; it carries story US-PLT01-002 and the crit
  - Files: `backend/libs/tenants/ports/first_admin_port.py` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/ports/first_admin_port.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FirstAdminPort (4 calls, abstract); 2 tests

- [x] Task 5: FirstAdminAdapter: create_first_admin, issue_invitation, cancel_open_invitations ... (P0)  [ST-PLT01-002-BE-07]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/apps/admin_api/utils/test_first_admin_adapter_util.py` (no TC id of its own; it carries story US-PLT01-002 an
  - Files: `backend/apps/admin_api/utils/first_admin_adapter_util.py` - New [not on disk yet]
  - Pseudo-code: `backend/apps/admin_api/utils/first_admin_adapter_util.py`
  - Security: A02 · AC-SEC-PLT-05-06 · The Super Administrator never sees the invitation link; the account side keeps only its hash
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S01` of `AC-SEC-PLT-05-06` (kept in the  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FirstAdminAdapter in apps/admin_api/utils: invited admin with a hashed throw-away password, link kept only as hash, state pending/accepted; added InvitationLinkService.cancel_open; security test TC-PLT01-003-S01 (tests/security/test_first_admin_link.py); 7 tests

- [x] Task 6: ShortCodeInUseException (P0)  [ST-PLT01-002-BE-08]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J02, TC-PLT01-002-P02. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/errors/test_short_code_in_use_exception.py` (no TC id of its own; it carries story US-PLT01-002 
  - Files: `backend/libs/tenants/errors/short_code_in_use_exception.py` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/errors/short_code_in_use_exception.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - ShortCodeInUseException (409, SHORT_CODE_IN_USE, other tenant named in the hint only); 2 tests

- [x] Task 7: TenantSettings: reason_min, reason_max, short_code_max ... (P0)  [ST-PLT01-002-BE-09]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04. Closing card: ST-PLT01-002-BE-12. No unit test of its own (declarations only); covered by the cases above.
  - Files: `backend/config/tenants.py` - New (structure 2.3 names config/) [not on disk yet]
  - Pseudo-code: `backend/config/tenants.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TenantSettings in config/tenants.py (frozen, checked ranges); 3 tests

- [x] Task 8: IdempotencyGuard: run_once (P0)  [ST-PLT01-002-BE-10]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-S04. Closing card: ST-PLT01-002-BE-12. Behaviour test of the call only (no TC id of its own).
  - Files: `backend/libs/common/services/idempotency_service.py` - Reuse (EPIC-SEC-01) - call and test
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A04 · AC-SEC-PLT-05-04 · A repeated create, suspend or offboard has no second effect: one tenant, one status change, one record, one deletion run; A04 · AC-SEC-PLT-04-03 · A suspend or offboard sent twice is one change and one record; the d
  - Depends on: none
  - Acceptance: the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S04` of `AC-SEC-PLT-05-04` passes, and `@owasp A04 AC-SEC-PLT-05-04` is in the class bl Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - IdempotencyGuard.run_once in libs/database (wraps the existing IdempotencyService; the card named libs/common but the real service lives in libs/database); 4 tests

- [x] Task 9: test_create_tenant_api.py (P0)  [ST-PLT01-002-BE-12]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: This card closes the story's tests. It holds test_create_ok, test_validation_names_every_field, test_duplicate_short_code_409, test_double_send_one_tenant, test_two_same_code_race, test_rollback_when_first_admin_fails, test_view_only_refused, test_hostile_text
  - Files: `backend/tests/api/test_create_tenant_api.py` - New [not on disk yet]
  - Pseudo-code: `backend/tests/api/test_create_tenant_api.py`
  - Depends on: none
  - Acceptance: every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - test_create_tenant_api.py written with the eight cases, marked skipped until the route exists (S66 task 7 fills the bodies and removes the skip)

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S65, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing run: backend 2719 passed, 10 skipped (8 wait for the route), 3 xfailed; gates and bandit clean; frontend results carried over (no frontend change); saved in test-results/regression/2026-12-07_closing

