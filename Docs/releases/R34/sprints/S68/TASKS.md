# Tasks R34 / S68 - Admin console: PLT01-010, PLT01-011

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S67 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline = closing run of S67 (backend 2770; Vitest 274; Playwright 47 passed, 2 known failures, 1 skipped); saved in test-results/regression/2026-12-07_baseline

- [x] Task 2: CreateTenantRoute: render (P0)  [ST-PLT01-010-FE-02]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-010-J06, TC-PLT01-010-E06. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.test.tsx` (no TC id of its own; it carri
  - Files: `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx`
  - Depends on: ST-PLT01-010-FE-03
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CreateTenantRoute: joins the form, the create hook and the result page; a known role other than the Super Administrator sees a sentence and no form, an unknown role (empty screen state after a reload) sees the form and the server decides; an ended session goes to the Session ended page (in an effect, not during render); 5 tests

- [x] Task 3: page: default export renders CreateTenantRoute (P0)  [ST-PLT01-010-FE-01]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-010-FE-08. No unit test of its own (declarations only); covered by the cases above.
  - Files: `frontend/src/app/(platform)/tenants/createtenant/page.tsx` - New (named in structure 2.2) [not on disk yet]
  - Pseudo-code: `frontend/src/app/(platform)/tenants/createtenant/page.tsx`
  - Depends on: ST-PLT01-010-FE-02
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - page.tsx of (platform)/tenants/createtenant: default export renders CreateTenantRoute; Cancel and Back go to /platform/tenants (the list page is not built yet)

- [x] Task 4: tenant-create.spec.ts (P0)  [ST-PLT01-010-FE-08]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: This card closes the story's tests. It holds valid create, validation errors, duplicate code, on-premise disables region, view-only has no form. Test cases of the story: TC-PLT01-010-S01, TC-PLT01-010-S02, TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, 
  - Files: `frontend/tests/e2e/tenant-create.spec.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/tests/e2e/tenant-create.spec.ts`
  - Depends on: none
  - Acceptance: every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - tests/e2e/tenant-create.spec.ts: 9 browser tests (valid create with key and body, empty form names every field and sends nothing, duplicate code, on-premise region off, view-only role has no form, not-sent and Send again, already accepted, hostile text, ended session); screenshots saved

- [x] Task 5: tenant-create.ux.spec.ts (P0)  [ST-PLT01-010-FE-09]
  - Story: US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)
  - Tests first: Supporting test card of the story (the closing card is ST-PLT01-010-FE-08). Cases it holds: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. It proves the UX ids against the HF page; the criteria are proved by the closing card.
  - Files: `frontend/tests/ux/tenant-create.ux.spec.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/tests/ux/tenant-create.ux.spec.ts`
  - Depends on: none
  - Acceptance: every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - tests/ux/tenant-create.ux.spec.ts: UX-PLT-05-main, validation-errors, duplicate-short-code against the HF page (four section cards, primary button, danger banner above the form); 3 tests

- [x] Task 6: TenantCreatedResult: render, renderNotSent (P0)  [ST-PLT01-011-FE-01]
  - Story: US-PLT01-011 Platform administrator sees the Tenant created result and can send the invitation again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-011-J01, TC-PLT01-011-E01, TC-PLT01-011-J02, TC-PLT01-011-E02, TC-PLT01-011-S01. Closing card: ST-PLT01-011-FE-04. Own unit test beside the code: `frontend/src/features/tenants/components/TenantCreatedResult/Te
  - Files: `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx`
  - Security: A02 · AC-SEC-PLT-05-07 · The page shows the administrator's e-mail as text only on the result page and holds no password, link or secret
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-011-S01` of `AC-SEC-PLT-05-07` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - TenantCreatedResult: render, renderNotSent (warning plus Send again), next-step list, plain-text output; 7 tests. The HF 'Review limits' button is left out until the limits page (PLT-06) exists

- [x] Task 7: tenantsService: resendInvitation (P0)  [ST-PLT01-011-FE-03]
  - Story: US-PLT01-011 Platform administrator sees the Tenant created result and can send the invitation again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-011-J02, TC-PLT01-011-E02. Closing card: ST-PLT01-011-FE-04. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-011 a
  - Files: `frontend/src/features/tenants/services/tenants.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/services/tenants.service.ts`
  - Depends on: ST-PLT01-007-FE-13
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - tenantsService.resendInvitation was built in S67 task 6 (same file, 9 tests there): sent, not_sent, already_accepted, forbidden, session_ended, failed; an identifier that is not one never builds a path

- [x] Task 8: useResendInvitation: mutate (P0)  [ST-PLT01-011-FE-02]
  - Story: US-PLT01-011 Platform administrator sees the Tenant created result and can send the invitation again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-011-J02, TC-PLT01-011-E02. Closing card: ST-PLT01-011-FE-04. Own unit test beside the code: `frontend/src/features/tenants/hooks/useResendInvitation.test.ts` (no TC id of its own; it carries story US-PLT01-011 
  - Files: `frontend/src/features/tenants/hooks/useResendInvitation.ts` - New [not on disk yet]
  - Pseudo-code: `frontend/src/features/tenants/hooks/useResendInvitation.ts`
  - Depends on: ST-PLT01-011-FE-03
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - useResendInvitation: one request at a time, only the tenant identifier is sent; 3 tests

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S68, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing run: Vitest 290 passed (274 + 16); Playwright 59 passed, 2 known failures (standard-error.spec.ts), 1 skipped; backend 2770; lint, structure (0 violations), typecheck clean; npm audit 0. Also fixed a gap of R31 found while building: the sign-in code step never filled the screen state with the role (only the unused AuthService did); useCodeSignIn now sets the role and only the role

- [x] Task 10: Release gate R34: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R34/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R34: backend 2770 passed, Vitest 290, Playwright 59 passed (2 known failures, 1 skipped), PostgreSQL 16 gate 23 passed (pg_gate.txt in test-results/regression/2026-12-07_release); go.
