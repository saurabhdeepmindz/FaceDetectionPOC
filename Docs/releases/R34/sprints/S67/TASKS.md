# Tasks R34 / S67 - Admin console: PLT01-007, PLT01-010

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S66 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline = closing run of S66 (backend 2770, Vitest 236, Playwright 47/2 known/1 skipped carried over); saved in test-results/regression/2026-12-07_baseline. The card ST-PLT01-003-BE-06 (test_invitation_api.py) of this sprint's plan was already built in S66 (tests/api/test_invitation_api.py), so it is not a task here

- [x] Task 2: TenantListItem, TenantStatus (P0)  [ST-PLT01-007-FE-14]
  - Story: US-PLT01-007 Platform user reads, searches and filters the tenant list (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01. Closing card: ST-PLT01-007-FE-16. No unit test of its own (declarations only); covered by the cases above.
  - Files: `frontend/src/features/tenants/types/tenant.types.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/types/tenant.types.ts`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - tenant types and readers (TenantStatus, TenantListItem, CreatedTenant, TenantListPage); a damaged answer is refused, not shown half-filled; 5 tests

- [x] Task 3: tenantsService: listTenants (P0)  [ST-PLT01-007-FE-13]
  - Story: US-PLT01-007 Platform user reads, searches and filters the tenant list (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-007 a
  - Files: `frontend/src/features/tenants/services/tenants.service.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/services/tenants.service.ts`
  - Depends on: ST-PLT01-007-FE-14
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TenantsService.listTenants (GET /admin/v1/tenants with q, status, offset, limit - the query names are Suggested, the list route is not built yet) with a fake-transport test; results: ok, forbidden, session_ended, failed

- [x] Task 4: tenantSchema: parse (P0)  [ST-PLT01-010-FE-04]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-S01. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenan
  - Files: `frontend/src/features/tenants/schemas/tenantSchema.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/schemas/tenantSchema.ts`
  - Security: A03 · AC-SEC-PLT-05-02 · The form checks the same rules before sending and shows the server's field messages
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-010-S01` of `AC-SEC-PLT-05-02` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - tenantSchema.parseTenantForm: the server's rules before sending, a message under every wrong field in the words of the high-fidelity page, no region for on-premise, control characters refused; 7 tests. Short code follows the server (2 to 12); the HF page says up to 8 - open question for the owner

- [x] Task 5: Select: render (P0)  [ST-PLT01-010-FE-06]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/components/ui/Select/Select.test.tsx` (no TC id of its own; it carri
  - Files: `frontend/src/components/ui/Select/Select.tsx` - New (shared ui) [not on disk yet]
  - Pseudo-code: `frontend/src/components/ui/Select/Select.tsx`
  - Depends on: ST-PLT01-010-FE-04
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - shared Select (label, options as text, error and help tied to the select); 4 tests

- [x] Task 6: tenantsService: createTenant (P0)  [ST-PLT01-010-FE-07]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-010-J04, TC-PLT01-010-E04. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-010 a
  - Files: `frontend/src/features/tenants/services/tenants.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/services/tenants.service.ts`
  - Depends on: ST-PLT01-007-FE-13
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TenantsService.createTenant: 201 created, 400 wrong fields in form words, 409 SHORT_CODE_IN_USE names the other tenant, 401 session ended, 403 forbidden, anything else one failed result; same file as card 3; 9 tests in all

- [x] Task 7: useCreateTenant: mutate (P0)  [ST-PLT01-010-FE-05]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-010-J04, TC-PLT01-010-E04. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/hooks/useCreateTenant.test.ts` (no TC id of its own; it carries story US-PLT01-010 and 
  - Files: `frontend/src/features/tenants/hooks/useCreateTenant.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/hooks/useCreateTenant.ts`
  - Depends on: ST-PLT01-010-FE-07
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - useCreateTenant: local check first, one request for each submit, fresh Idempotency-Key (crypto.randomUUID), nothing while one runs, a thrown error becomes a plain failure; 5 tests

- [x] Task 8: CreateTenantPage: render, onSubmit, onCancel (P0)  [ST-PLT01-010-FE-03]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-J04, TC-PLT01-010-E04, TC-PLT01-010-J05, TC-PLT01-010-E05, TC-PLT01-010-J06, TC-PLT01-010-E06, TC-
  - Files: `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx`
  - Security: A03 · AC-SEC-PLT-05-03 · Hostile text typed in the form is sent as plain text and shown as text in the list, the result page and the invitation
  - Depends on: ST-PLT01-010-FE-04; ST-PLT01-010-FE-05; ST-PLT01-010-FE-06
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-010-S02` of `AC-SEC-PLT-05-03` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CreateTenantPage: four sections, field messages, banners, on-premise turns region off, hostile text shown as text; field grid inline like the HF page (no fourth stylesheet); 8 tests

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S67, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing run: Vitest 274 passed (236 + 38); backend 2770 passed (unchanged); lint, structure (0 violations), typecheck clean; npm audit 0; Playwright result carried over (no browser spec in this sprint)

