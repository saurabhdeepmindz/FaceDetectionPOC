# Sub-tasks US-PLT01-010 Platform administrator fills in the Create Tenant form (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-010. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-010 - Platform administrator fills in the Create Tenant form (FE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 9: 010-FE-01 to 010-FE-09 |
| Acceptance criteria | 8 (2 security) |
| Contracts used | C-PLT01-02 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-010-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-010-01 | AC-PLT-05-01 | Given the Create Tenant form, when it opens, then it asks for company name, short code (letters and digits, up to 8), primary contact, deployment type (Cloud-hosted or On-premise), region, requests per minute per key, monthly check allowance, and the first administrator's name and e-mail. | TC-PLT01-010-J01 | TC-PLT01-010-E01 | ST-PLT01-010-FE-03, ST-PLT01-010-FE-04, ST-PLT01-010-FE-06; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-02 | AC-PLT-05-02 | Given the deployment type, when Cloud-hosted is chosen, then the region is required and offers India (Mumbai); when On-premise is chosen, the region is disabled and not required (decision P-D3). | TC-PLT01-010-J02 | TC-PLT01-010-E02 | ST-PLT01-010-FE-03, ST-PLT01-010-FE-04, ST-PLT01-010-FE-06; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-03 | AC-PLT-05-03 | Given a required field is empty or wrong, when Create tenant is pressed, then the page says 'Please correct the highlighted fields', marks each field with its message, and the tenant is not created. | TC-PLT01-010-J03 | TC-PLT01-010-E03 | ST-PLT01-010-FE-03, ST-PLT01-010-FE-04; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-04 | AC-PLT-05-04 | Given a short code already used by another tenant, when Create tenant is pressed, then the page says the code is already used by that tenant and asks for another; nothing is created (workflow W1). | TC-PLT01-010-J04 | TC-PLT01-010-E04 | ST-PLT01-010-FE-03, ST-PLT01-010-FE-05, ST-PLT01-010-FE-07; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-05 | AC-PLT-05-10 | Given the starting limits, when they are saved, then they can be changed later on Tenant Limits and Features, and the form says that the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT01-010-J05 | TC-PLT01-010-E05 | ST-PLT01-010-FE-03; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-06 | AC-PLT-05-11 | Given a View-only Support user, when they look for Create Tenant, then the menu item and the button are not shown (decision P-D7). | TC-PLT01-010-J06 | TC-PLT01-010-E06 | ST-PLT01-010-FE-02, ST-PLT01-010-FE-03; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-07 | AC-SEC-PLT-05-02 | Given a field with a wrong type, length, format or range, when it is sent, then the page shows the server's message named for that field and nothing is saved. | TC-PLT01-010-S01 (security suite) | - | ST-PLT01-010-FE-04; tests in ST-PLT01-010-FE-08 |
| AC-US-PLT01-010-08 | AC-SEC-PLT-05-03 | Given hostile strings (quote, comment, markup) in any field, when they are typed and saved, then they are sent as plain text and show as text in the list, on the result page and in the invitation. | TC-PLT01-010-S02 (security suite) | - | ST-PLT01-010-FE-03; tests in ST-PLT01-010-FE-08 |

UX tests of this story (one per HF state, card ST-PLT01-010-FE-09): UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code.

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Console shell `PlatformShell` (side menu, top bar, crumbs), breadcrumb 'Platform Overview / Tenant List and Status' | EPIC-PLT-03 | Minimal placeholder shell |
| Ported HF stylesheet `frontend/src/styles/hf-tokens.css`, `hf-ui.css` (blocks used here: card, field, input, select, btn, badge, alert, modal, scrim, toolbar, tbl, toasts) | EPIC-LGN-01 (first front-end epic) | Copy from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets/` |
| `ui` Card, Alert, Button, Input; `lib/api-client.ts`; session store with the role | EPIC-LGN-01 | Plain markup with the HF classes |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-010-FE-08 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-010-FE-04 | TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-S01 | tenantSchema.parse |
| 3 | ST-PLT01-010-FE-07 | TC-PLT01-010-J04, TC-PLT01-010-E04 | tenantsService.createTenant |
| 4 | ST-PLT01-010-FE-05 | TC-PLT01-010-J04, TC-PLT01-010-E04 | useCreateTenant.mutate |
| 5 | ST-PLT01-010-FE-02 | TC-PLT01-010-J06, TC-PLT01-010-E06 | CreateTenantRoute.render |
| 6 | ST-PLT01-010-FE-03 | TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-J04, TC-PLT01-010-E04, TC-PLT01-010-J05, TC-PLT01-010-E05, TC-PLT01-010-J06, TC-PLT01-010-E06, TC-PLT01-010-S02 | CreateTenantPage.render, CreateTenantPage.onSubmit, CreateTenantPage.onCancel |
| 7 | ST-PLT01-010-FE-06 | TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02 | Select.render |
| 8 | ST-PLT01-010-FE-01 | unit test beside the code | page.default export renders CreateTenantRoute |
| 9 | ST-PLT01-010-FE-09 | unit test beside the code | UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-010-FE-01 page: default export renders CreateTenantRoute

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(platform)/tenants/createtenant/page.tsx` - New (named in structure 2.2) [not on disk yet] |
| Classes and methods | page: default export renders CreateTenantRoute |
| What to do | 1. Create `frontend/src/app/(platform)/tenants/createtenant/page.tsx`: page.default export renders CreateTenantRoute. The page file only renders the route component (no logic). |
| Depends on | ST-PLT01-010-FE-02 (CreateTenantRoute) |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-010-FE-08. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. No block of its own (page); it feeds the screen, which ST-PLT01-010-FE-09 proves with UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-010-FE-02 CreateTenantRoute: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx` - New [not on disk yet] |
| Classes and methods | CreateTenantRoute: render |
| What to do | 1. Create the component `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx`: CreateTenantRoute.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-010-FE-03 (CreateTenantPage) |
| Test first | Write first, in the closing card's file: TC-PLT01-010-J06, TC-PLT01-010-E06. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.test.tsx` (no TC id of its own; it carries story US-PLT01-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. Draws no block itself (route or wrapper); proof: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code in ST-PLT01-010-FE-09. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-010-FE-03 CreateTenantPage: render, onSubmit, onCancel

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx` - New [not on disk yet] |
| Classes and methods | CreateTenantPage: render, onSubmit, onCancel (form states only; the result moves to TenantCreatedResult) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx`: CreateTenantPage.render, CreateTenantPage.onSubmit, CreateTenantPage.onCancel. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: form states only; the result moves to TenantCreatedResult.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 4: Create: check with `tenantSchema`; on 400 mark each field with the server message; on 409 show the other tenant; on 201 show the result page. |
| Depends on | ST-PLT01-010-FE-04 (tenantSchema); ST-PLT01-010-FE-05 (useCreateTenant); ST-PLT01-010-FE-06 (Select) |
| Test first | Write first, in the closing card's file: TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-J04, TC-PLT01-010-E04, TC-PLT01-010-J05, TC-PLT01-010-E05, TC-PLT01-010-J06, TC-PLT01-010-E06, TC-PLT01-010-S02. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.test.tsx` (no TC id of its own; it carries story US-PLT01-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-05-03 · Hostile text typed in the form is sent as plain text and shown as text in the list, the result page and the invitation |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. Draws the HF block(s): four cards (Company, Delivery, Starting limits, First administrator), field, input, select, help, err, and the two danger alerts; proof: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code in ST-PLT01-010-FE-09. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-010-S02` of `AC-SEC-PLT-05-03` passes, and `@owasp A03 AC-SEC-PLT-05-03` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Credential question: the form carries an e-mail address (first administrator) and a short code, so it uses `method="post"` and never a query string; a markup test checks it (test in ST-PLT01-010-FE-08). It carries no password. Branch table: see ST-PLT01-010-FE-05. Others: not applicable. |

### ST-PLT01-010-FE-04 tenantSchema: parse

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/schemas/tenantSchema.ts` - New [not on disk yet] |
| Classes and methods | tenantSchema: parse |
| What to do | 1. Create `frontend/src/features/tenants/schemas/tenantSchema.ts`: tenantSchema.parse. The same rules as the server; the server message still wins under the field.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 4: Create: check with `tenantSchema`; on 400 mark each field with the server message; on 409 show the other tenant; on 201 show the result page. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-S01. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/schemas/tenantSchema.test.ts` (no TC id of its own; it carries story US-PLT01-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-05-02 · The form checks the same rules before sending and shows the server's field messages |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. No block of its own (feschema); it feeds the screen, which ST-PLT01-010-FE-09 proves with UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-010-S01` of `AC-SEC-PLT-05-02` passes, and `@owasp A03 AC-SEC-PLT-05-02` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-010-FE-05 useCreateTenant: mutate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useCreateTenant.ts` - New [not on disk yet] |
| Classes and methods | useCreateTenant: mutate (one request per submit; fresh Idempotency-Key) |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useCreateTenant.ts`: useCreateTenant.mutate. Server data goes through this hook and the one service file (F8).<br>2. LLD note: one request per submit; fresh Idempotency-Key. |
| Depends on | ST-PLT01-010-FE-07 (tenantsService) |
| Test first | Write first, in the closing card's file: TC-PLT01-010-J04, TC-PLT01-010-E04. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/hooks/useCreateTenant.test.ts` (no TC id of its own; it carries story US-PLT01-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. No block of its own (hook); it feeds the screen, which ST-PLT01-010-FE-09 proves with UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 201 -> result page; 400 -> field messages under each field; 403 -> refusal message; 409 -> names the other tenant; 503 -> standard error; network error -> standard error; a second click while the call runs sends nothing. Tests in ST-PLT01-010-FE-08. Others: not applicable. |

### ST-PLT01-010-FE-06 Select: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Select/Select.tsx` - New (shared ui) [not on disk yet] |
| Classes and methods | Select: render |
| What to do | 1. Create the component `frontend/src/components/ui/Select/Select.tsx`: Select.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-010-FE-04 (tenantSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/components/ui/Select/Select.test.tsx` (no TC id of its own; it carries story US-PLT01-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. Draws the HF block(s): field with select; proof: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code in ST-PLT01-010-FE-09. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-010-FE-07 tenantsService: createTenant

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/tenants.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | tenantsService: createTenant |
| What to do | 1. Extend `frontend/src/features/tenants/services/tenants.service.ts`: tenantsService.createTenant. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it. |
| Depends on | ST-PLT01-007-FE-13 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT01-010-J04, TC-PLT01-010-E04. Closing card: ST-PLT01-010-FE-08. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. No block of its own (feservice); it feeds the screen, which ST-PLT01-010-FE-09 proves with UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-010-FE-08 tenant-create.spec.ts

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/tests/e2e/tenant-create.spec.ts` - New [not on disk yet] |
| Classes and methods | valid create, validation errors, duplicate code, on-premise disables region, view-only has no form |
| What to do | 1. Create `frontend/tests/e2e/tenant-create.spec.ts` with the tests: valid create, validation errors, duplicate code, on-premise disables region, view-only has no form. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds valid create, validation errors, duplicate code, on-premise disables region, view-only has no form. Test cases of the story: TC-PLT01-010-S01, TC-PLT01-010-S02, TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-J04, TC-PLT01-010-E04, TC-PLT01-010-J05, TC-PLT01-010-E05, TC-PLT01-010-J06, TC-PLT01-010-E06. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. The e2e spec drives the states; their UX test ids (UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code) belong to ST-PLT01-010-FE-09. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-010-FE-09 tenant-create.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-create.ux.spec.ts` - New [not on disk yet] |
| Classes and methods | UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code |
| What to do | 1. Create `frontend/tests/ux/tenant-create.ux.spec.ts` with the tests: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-010-FE-08). Cases it holds: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code. It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) main, validation-errors, duplicate-short-code. This card owns the UX spec: UX-PLT-05-main, UX-PLT-05-validation-errors, UX-PLT-05-duplicate-short-code (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-010-FE-01 | - | - | `frontend/src/app/(platform)/tenants/createtenant/page.tsx` | LLD S8 |
| ST-PLT01-010-FE-02 | AC-US-PLT01-010-06 | TC-PLT01-010-J06, TC-PLT01-010-E06 | `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx` | LLD S8 |
| ST-PLT01-010-FE-03 | AC-US-PLT01-010-01, AC-US-PLT01-010-02, AC-US-PLT01-010-03, AC-US-PLT01-010-04, AC-US-PLT01-010-05, AC-US-PLT01-010-06, AC-US-PLT01-010-08 | TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-J04, TC-PLT01-010-E04, TC-PLT01-010-J05, TC-PLT01-010-E05, TC-PLT01-010-J06, TC-PLT01-010-E06, TC-PLT01-010-S02 | `frontend/src/features/tenants/components/CreateTenantPage/CreateTenantPage.tsx` | LLD S8 |
| ST-PLT01-010-FE-04 | AC-US-PLT01-010-01, AC-US-PLT01-010-02, AC-US-PLT01-010-03, AC-US-PLT01-010-07 | TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02, TC-PLT01-010-J03, TC-PLT01-010-E03, TC-PLT01-010-S01 | `frontend/src/features/tenants/schemas/tenantSchema.ts` | LLD S8 |
| ST-PLT01-010-FE-05 | AC-US-PLT01-010-04 | TC-PLT01-010-J04, TC-PLT01-010-E04 | `frontend/src/features/tenants/hooks/useCreateTenant.ts` | LLD S8 |
| ST-PLT01-010-FE-06 | AC-US-PLT01-010-01, AC-US-PLT01-010-02 | TC-PLT01-010-J01, TC-PLT01-010-E01, TC-PLT01-010-J02, TC-PLT01-010-E02 | `frontend/src/components/ui/Select/Select.tsx` | LLD S8 |
| ST-PLT01-010-FE-07 | AC-US-PLT01-010-04 | TC-PLT01-010-J04, TC-PLT01-010-E04 | `frontend/src/features/tenants/services/tenants.service.ts` | LLD S8 |
| ST-PLT01-010-FE-08 | - | - | `frontend/tests/e2e/tenant-create.spec.ts` | LLD S8 |
| ST-PLT01-010-FE-09 | - | - | `frontend/tests/ux/tenant-create.ux.spec.ts` | LLD S8 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT01-03: TEN-nnn display number against internal id | {blue}`display_no` column; internal id non-guessable{/blue} |  |
| 2 | TBD-PLT01-07: Defaults and range of starting limits | {blue}Range from `TenantSettings`; default 600{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
