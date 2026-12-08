# Sub-tasks US-PLT01-007 Platform user reads, searches and filters the tenant list (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-007. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-007 - Platform user reads, searches and filters the tenant list (FE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 17: 007-FE-01 to 007-FE-17 |
| Acceptance criteria | 8 (2 security) |
| Contracts used | C-PLT01-01, C-PLT01-03, C-PLT01-04, C-PLT01-05 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-007-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-007-01 | AC-PLT-04-01 | Given tenants exist, when the Super Administrator opens the list, then every tenant is shown with name, code, delivery type, status (Active, Suspended or Offboarded) and last activity. | TC-PLT01-007-J01 | TC-PLT01-007-E01 | ST-PLT01-007-FE-03, ST-PLT01-007-FE-04, ST-PLT01-007-FE-05, ST-PLT01-007-FE-08, ST-PLT01-007-FE-11, ST-PLT01-007-FE-13, ST-PLT01-007-FE-14, ST-PLT01-007-FE-15; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-02 | AC-PLT-04-02 | Given the list, when the administrator types part of a name or code, or picks a status, then only matching tenants are shown; when nothing matches, the page says 'No tenants found' and offers Clear filter. | TC-PLT01-007-J02 | TC-PLT01-007-E02 | ST-PLT01-007-FE-04, ST-PLT01-007-FE-09, ST-PLT01-007-FE-10, ST-PLT01-007-FE-11; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-03 | AC-PLT-04-10 | Given an Offboarded tenant, when the list is read, then it shows 'Data deleted' and offers no Suspend, Reactivate or Offboard for that tenant. | TC-PLT01-007-J03 | TC-PLT01-007-E03 | ST-PLT01-007-FE-05, ST-PLT01-007-FE-06, ST-PLT01-007-FE-08; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-04 | AC-PLT-04-13 | Given a View-only Support user, when they open the list, then they can read it and open Limits; Create tenant, Suspend, Reactivate and Offboard are not shown (decision P-D7). | TC-PLT01-007-J04 | TC-PLT01-007-E04 | ST-PLT01-007-FE-06, ST-PLT01-007-FE-07; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-05 | AC-PLT-04-14 | Given a row, when the administrator chooses Limits, then Tenant Limits and Features opens for that tenant (decision P-D2). | TC-PLT01-007-J05 | TC-PLT01-007-E05 | ST-PLT01-007-FE-02, ST-PLT01-007-FE-06; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-06 | AC-PLT-04-15 | {blue}Given the Last activity column, when it is shown, then it holds the time of the tenant's most recent check or sign-in. The meaning is not defined in the FRD.{/blue} | TC-PLT01-007-J06 | TC-PLT01-007-E06 | ST-PLT01-007-FE-05, ST-PLT01-007-FE-15; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-07 | AC-SEC-PLT-04-08 | Given a tenant name or reason that holds markup or quote characters, when it is shown anywhere on the page, then it is shown as text and nothing runs. | TC-PLT01-007-S01 (security suite) | - | ST-PLT01-007-FE-05; tests in ST-PLT01-007-FE-16 |
| AC-US-PLT01-007-08 | AC-SEC-PLT-04-09 | Given a search text with quote, comment or markup characters, when it is typed, then it is sent as plain text and the list shows only matching tenants or 'No tenants found'. | TC-PLT01-007-S02 (security suite) | - | ST-PLT01-007-FE-04; tests in ST-PLT01-007-FE-16 |

UX tests of this story (one per HF state, card ST-PLT01-007-FE-17): UX-PLT-04-main, UX-PLT-04-empty-list.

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
| 1 | ST-PLT01-007-FE-16 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-007-FE-14 | TC-PLT01-007-J01, TC-PLT01-007-E01 | TenantListItem, TenantStatus |
| 3 | ST-PLT01-007-FE-15 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J06, TC-PLT01-007-E06 | TENANT_TEXT.HF wording |
| 4 | ST-PLT01-007-FE-12 | unit test beside the code | tenantKeys.list, tenantKeys.detail |
| 5 | ST-PLT01-007-FE-02 | TC-PLT01-007-J05, TC-PLT01-007-E05 | ROUTES.tenantList, ROUTES.createTenant |
| 6 | ST-PLT01-007-FE-13 | TC-PLT01-007-J01, TC-PLT01-007-E01 | tenantsService.listTenants |
| 7 | ST-PLT01-007-FE-11 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02 | useTenants.query |
| 8 | ST-PLT01-007-FE-03 | TC-PLT01-007-J01, TC-PLT01-007-E01 | TenantListRoute.render |
| 9 | ST-PLT01-007-FE-04 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02, TC-PLT01-007-S02 | TenantListPage.render, TenantListPage.onSearch, TenantListPage.onFilter ... |
| 10 | ST-PLT01-007-FE-05 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J06, TC-PLT01-007-E06, TC-PLT01-007-S01 | TenantTable.render, TenantTable.renderCell |
| 11 | ST-PLT01-007-FE-06 | TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J04, TC-PLT01-007-E04, TC-PLT01-007-J05, TC-PLT01-007-E05 | TenantRowActions.render, TenantRowActions.canAct |
| 12 | ST-PLT01-007-FE-07 | TC-PLT01-007-J04, TC-PLT01-007-E04 | TenantListBanners.renderSuspendedNote, TenantListBanners.renderReadOnlyNote, TenantListBanners.renderError |
| 13 | ST-PLT01-007-FE-08 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J03, TC-PLT01-007-E03 | Pill.render |
| 14 | ST-PLT01-007-FE-01 | unit test beside the code | page.default export renders TenantListRoute |
| 15 | ST-PLT01-007-FE-09 | TC-PLT01-007-J02, TC-PLT01-007-E02 | FilterBar.render, FilterBar.onChange |
| 16 | ST-PLT01-007-FE-10 | TC-PLT01-007-J02, TC-PLT01-007-E02 | EmptyState.render |
| 17 | ST-PLT01-007-FE-17 | unit test beside the code | UX-PLT-04-main, UX-PLT-04-empty-list |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-007-FE-01 page: default export renders TenantListRoute

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(platform)/tenants/tenantlist/page.tsx` - New (named in structure 2.2) [not on disk yet] |
| Classes and methods | page: default export renders TenantListRoute |
| What to do | 1. Create `frontend/src/app/(platform)/tenants/tenantlist/page.tsx`: page.default export renders TenantListRoute. The page file only renders the route component (no logic). |
| Depends on | ST-PLT01-007-FE-03 (TenantListRoute) |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-007-FE-16. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (page); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-02 ROUTES: tenantList, createTenant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` - Extend (file made by the first front-end epic, EPIC-LGN-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | ROUTES: tenantList, createTenant |
| What to do | 1. Extend `frontend/src/constants/addressMap.ts`: add ROUTES.tenantList, ROUTES.createTenant. All addresses stay in this one file (F18). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J05, TC-PLT01-007-E05. Closing card: ST-PLT01-007-FE-16. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (addressmap); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-03 TenantListRoute: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantListRoute/TenantListRoute.tsx` - New [not on disk yet] |
| Classes and methods | TenantListRoute: render |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantListRoute/TenantListRoute.tsx`: TenantListRoute.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-007-FE-04 (TenantListPage) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/components/TenantListRoute/TenantListRoute.test.tsx` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws no block itself (route or wrapper); proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-04 TenantListPage: render, onSearch, onFilter ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/src/features/tenants/components/TenantListPage/TenantListPage.tsx` - New (named in structure 4.3) [not on disk yet] |
| Classes and methods | TenantListPage: render, onSearch, onFilter, onClear |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantListPage/TenantListPage.tsx`: TenantListPage.render, TenantListPage.onSearch, TenantListPage.onFilter, TenantListPage.onClear. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 1: List: load with `useTenants`; typing or choosing a status reloads; no match shows 'No tenants found' with Clear filter; a View-only Support user sees no action button. |
| Depends on | ST-PLT01-007-FE-11 (useTenants); ST-PLT01-007-FE-14 (tenant.types.ts); ST-PLT01-007-FE-15 (TENANT_TEXT); ST-PLT01-007-FE-05 (TenantTable); ST-PLT01-007-FE-06 (TenantRowActions); ST-PLT01-007-FE-07 (TenantListBanners); ST-PLT01-007-FE-08 (Pill) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02, TC-PLT01-007-S02. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/components/TenantListPage/TenantListPage.test.tsx` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-04-09 · onSearch sends the typed text as plain text; the server binds it as a parameter |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): page-head and crumbs (PlatformShell), toolbar, the table or empty card; proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-007-S02` of `AC-SEC-PLT-04-09` passes, and `@owasp A03 AC-SEC-PLT-04-09` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-05 TenantTable: render, renderCell

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantTable/TenantTable.tsx` - New [not on disk yet] |
| Classes and methods | TenantTable: render, renderCell (text is escaped; no raw HTML) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantTable/TenantTable.tsx`: TenantTable.render, TenantTable.renderCell. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: text is escaped; no raw HTML. |
| Depends on | ST-PLT01-007-FE-14 (tenant.types.ts); ST-PLT01-007-FE-15 (TENANT_TEXT) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J06, TC-PLT01-007-E06, TC-PLT01-007-S01. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/components/TenantTable/TenantTable.test.tsx` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-04-08 · The search box sends plain text and the table shows tenant names as text |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): table-wrap and tbl; proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-007-S01` of `AC-SEC-PLT-04-08` passes, and `@owasp A03 AC-SEC-PLT-04-08` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-06 TenantRowActions: render, canAct

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantRowActions/TenantRowActions.tsx` - New [not on disk yet] |
| Classes and methods | TenantRowActions: render, canAct (hidden for View-only Support; the server refuses anyway) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantRowActions/TenantRowActions.tsx`: TenantRowActions.render, TenantRowActions.canAct. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: hidden for View-only Support; the server refuses anyway.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 1: List: load with `useTenants`; typing or choosing a status reloads; no match shows 'No tenants found' with Clear filter; a View-only Support user sees no action button. |
| Depends on | ST-PLT01-007-FE-14 (tenant.types.ts); ST-PLT01-007-FE-15 (TENANT_TEXT) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J04, TC-PLT01-007-E04, TC-PLT01-007-J05, TC-PLT01-007-E05. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/components/TenantRowActions/TenantRowActions.test.tsx` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): row actions (btn sm); proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-07 TenantListBanners: renderSuspendedNote, renderReadOnlyNote, renderError

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantListBanners/TenantListBanners.tsx` - New (per DR-06; LLD says renderReadOnlyNote draws its own note) [not on disk yet] |
| Classes and methods | TenantListBanners: renderSuspendedNote, renderReadOnlyNote, renderError |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantListBanners/TenantListBanners.tsx`: TenantListBanners.renderSuspendedNote, TenantListBanners.renderReadOnlyNote, TenantListBanners.renderError. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. Per DR-06: The read-only note is the shared `ViewerNote` of EPIC-TEN-01 (the name ReadOnlyNotice is retired). renderReadOnlyNote only chooses the wording and calls ViewerNote. |
| Depends on | ST-PLT01-007-FE-14 (tenant.types.ts); ST-PLT01-007-FE-15 (TENANT_TEXT) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J04, TC-PLT01-007-E04. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/components/TenantListBanners/TenantListBanners.test.tsx` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): alert warning 'A suspended tenant', the read-only note and the error note; proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-08 Pill: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Pill/Pill.tsx` - New (shared ui, first needed here) [not on disk yet] |
| Classes and methods | Pill: render |
| What to do | 1. Create the component `frontend/src/components/ui/Pill/Pill.tsx`: Pill.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-007-FE-14 (tenant.types.ts); ST-PLT01-007-FE-15 (TENANT_TEXT) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J03, TC-PLT01-007-E03. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/components/ui/Pill/Pill.test.tsx` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): badge b-success, b-warning, b-neutral; proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-09 FilterBar: render, onChange

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/FilterBar/FilterBar.tsx` - Reuse (EPIC-TEN-01 per DR-06) (per DR-06; LLD says New (shared console piece), owner EPIC-PLT-01) |
| Classes and methods | FilterBar: render, onChange |
| What to do | 1. Do not rebuild FilterBar: it is made by EPIC-TEN-01 (DR-06). This card uses FilterBar.render, FilterBar.onChange in the code of this story and tests only the behaviour this story needs (the call, its result, its failure).<br>2. Per DR-06: FilterBar is built by EPIC-TEN-01 (DR-06). Use it; do not build a copy (DR-01). If EPIC-TEN-01 is not built when this card starts, make the minimal stand-in described in section 8 and hand it over. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J02, TC-PLT01-007-E02. Closing card: ST-PLT01-007-FE-16. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): toolbar (search field and status select); proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-10 EmptyState: render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/EmptyState/EmptyState.tsx` - Reuse (EPIC-TEN-01 per DR-06) (per DR-06; LLD says New (shared console piece), owner EPIC-PLT-01) |
| Classes and methods | EmptyState: render |
| What to do | 1. Do not rebuild EmptyState: it is made by EPIC-TEN-01 (DR-06). This card uses EmptyState.render in Front-end handling of the HF states and tests only the behaviour this story needs (the call, its result, its failure).<br>2. Per DR-06: EmptyState is built by EPIC-TEN-01 (DR-06). Use it with the two wordings of the list; do not build a copy (DR-01). Same stand-in rule as FilterBar.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 1: List: load with `useTenants`; typing or choosing a status reloads; no match shows 'No tenants found' with Clear filter; a View-only Support user sees no action button. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J02, TC-PLT01-007-E02. Closing card: ST-PLT01-007-FE-16. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. Draws the HF block(s): empty card; proof: UX-PLT-04-main, UX-PLT-04-empty-list in ST-PLT01-007-FE-17. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-11 useTenants: query

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useTenants.ts` - New [not on disk yet] |
| Classes and methods | useTenants: query |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useTenants.ts`: useTenants.query. Server data goes through this hook and the one service file (F8).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 1: List: load with `useTenants`; typing or choosing a status reloads; no match shows 'No tenants found' with Clear filter; a View-only Support user sees no action button. |
| Depends on | ST-PLT01-007-FE-12 (tenantKeys); ST-PLT01-007-FE-13 (tenantsService); ST-PLT01-007-FE-14 (tenant.types.ts) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/hooks/useTenants.test.ts` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (hook); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-12 tenantKeys: list, detail

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/tenants/hooks/tenants.keys.ts` - New [not on disk yet] |
| Classes and methods | tenantKeys: list, detail |
| What to do | 1. Create `frontend/src/features/tenants/hooks/tenants.keys.ts`: tenantKeys.list, tenantKeys.detail. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-007-FE-16. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (keys); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-13 tenantsService: listTenants

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/tenants.service.ts` - New [not on disk yet] |
| Classes and methods | tenantsService: listTenants |
| What to do | 1. Create `frontend/src/features/tenants/services/tenants.service.ts`: tenantsService.listTenants. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it. |
| Depends on | ST-PLT01-007-FE-14 (tenant.types.ts) |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01. Closing card: ST-PLT01-007-FE-16. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-007 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (feservice); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-14 TenantListItem, TenantStatus

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/tenants/types/tenant.types.ts` - New [not on disk yet] |
| Classes and methods | TenantListItem, TenantStatus |
| What to do | 1. Create `frontend/src/features/tenants/types/tenant.types.ts`: TenantListItem, TenantStatus. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01. Closing card: ST-PLT01-007-FE-16. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (types); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-15 TENANT_TEXT: HF wording

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/tenants/constants/tenants.constants.ts` - New [not on disk yet] |
| Classes and methods | TENANT_TEXT: HF wording (titles, hints, empty state, read-only note) |
| What to do | 1. Create `frontend/src/features/tenants/constants/tenants.constants.ts`: TENANT_TEXT.HF wording.<br>2. LLD note: titles, hints, empty state, read-only note. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J06, TC-PLT01-007-E06. Closing card: ST-PLT01-007-FE-16. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. No block of its own (constants); it feeds the screen, which ST-PLT01-007-FE-17 proves with UX-PLT-04-main, UX-PLT-04-empty-list. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-007-FE-16 tenant-list.spec.ts

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/tests/e2e/tenant-list.spec.ts` - New [not on disk yet] |
| Classes and methods | list, search, filter, empty state, view-only |
| What to do | 1. Create `frontend/tests/e2e/tenant-list.spec.ts` with the tests: list, search, filter, empty state, view-only. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds list, search, filter, empty state, view-only. Test cases of the story: TC-PLT01-007-S01, TC-PLT01-007-S02, TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02, TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J04, TC-PLT01-007-E04, TC-PLT01-007-J05, TC-PLT01-007-E05, TC-PLT01-007-J06, TC-PLT01-007-E06. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. The e2e spec drives the states; their UX test ids (UX-PLT-04-main, UX-PLT-04-empty-list) belong to ST-PLT01-007-FE-17. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-007-FE-17 tenant-list.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-list.ux.spec.ts` - New [not on disk yet] |
| Classes and methods | UX-PLT-04-main, UX-PLT-04-empty-list |
| What to do | 1. Create `frontend/tests/ux/tenant-list.ux.spec.ts` with the tests: UX-PLT-04-main, UX-PLT-04-empty-list. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-007-FE-16). Cases it holds: UX-PLT-04-main, UX-PLT-04-empty-list. It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) main, empty-list. This card owns the UX spec: UX-PLT-04-main, UX-PLT-04-empty-list (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-007-FE-01 | - | - | `frontend/src/app/(platform)/tenants/tenantlist/page.tsx` | LLD S5 |
| ST-PLT01-007-FE-02 | AC-US-PLT01-007-05 | TC-PLT01-007-J05, TC-PLT01-007-E05 | `frontend/src/constants/addressMap.ts` | LLD S5 |
| ST-PLT01-007-FE-03 | AC-US-PLT01-007-01 | TC-PLT01-007-J01, TC-PLT01-007-E01 | `frontend/src/features/tenants/components/TenantListRoute/TenantListRoute.tsx` | LLD S5 |
| ST-PLT01-007-FE-04 | AC-US-PLT01-007-01, AC-US-PLT01-007-02, AC-US-PLT01-007-08 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02, TC-PLT01-007-S02 | `frontend/src/features/tenants/components/TenantListPage/TenantListPage.tsx` | LLD S5 |
| ST-PLT01-007-FE-05 | AC-US-PLT01-007-01, AC-US-PLT01-007-03, AC-US-PLT01-007-06, AC-US-PLT01-007-07 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J06, TC-PLT01-007-E06, TC-PLT01-007-S01 | `frontend/src/features/tenants/components/TenantTable/TenantTable.tsx` | LLD S5 |
| ST-PLT01-007-FE-06 | AC-US-PLT01-007-03, AC-US-PLT01-007-04, AC-US-PLT01-007-05 | TC-PLT01-007-J03, TC-PLT01-007-E03, TC-PLT01-007-J04, TC-PLT01-007-E04, TC-PLT01-007-J05, TC-PLT01-007-E05 | `frontend/src/features/tenants/components/TenantRowActions/TenantRowActions.tsx` | LLD S5 |
| ST-PLT01-007-FE-07 | AC-US-PLT01-007-04 | TC-PLT01-007-J04, TC-PLT01-007-E04 | `frontend/src/features/tenants/components/TenantListBanners/TenantListBanners.tsx` | LLD S5 |
| ST-PLT01-007-FE-08 | AC-US-PLT01-007-01, AC-US-PLT01-007-03 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J03, TC-PLT01-007-E03 | `frontend/src/components/ui/Pill/Pill.tsx` | LLD S5 |
| ST-PLT01-007-FE-09 | AC-US-PLT01-007-02 | TC-PLT01-007-J02, TC-PLT01-007-E02 | `frontend/src/components/console/FilterBar/FilterBar.tsx` | LLD S5 |
| ST-PLT01-007-FE-10 | AC-US-PLT01-007-02 | TC-PLT01-007-J02, TC-PLT01-007-E02 | `frontend/src/components/console/EmptyState/EmptyState.tsx` | LLD S5 |
| ST-PLT01-007-FE-11 | AC-US-PLT01-007-01, AC-US-PLT01-007-02 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J02, TC-PLT01-007-E02 | `frontend/src/features/tenants/hooks/useTenants.ts` | LLD S5 |
| ST-PLT01-007-FE-12 | - | - | `frontend/src/features/tenants/hooks/tenants.keys.ts` | LLD S5 |
| ST-PLT01-007-FE-13 | AC-US-PLT01-007-01 | TC-PLT01-007-J01, TC-PLT01-007-E01 | `frontend/src/features/tenants/services/tenants.service.ts` | LLD S5 |
| ST-PLT01-007-FE-14 | AC-US-PLT01-007-01 | TC-PLT01-007-J01, TC-PLT01-007-E01 | `frontend/src/features/tenants/types/tenant.types.ts` | LLD S5 |
| ST-PLT01-007-FE-15 | AC-US-PLT01-007-01, AC-US-PLT01-007-06 | TC-PLT01-007-J01, TC-PLT01-007-E01, TC-PLT01-007-J06, TC-PLT01-007-E06 | `frontend/src/features/tenants/constants/tenants.constants.ts` | LLD S5 |
| ST-PLT01-007-FE-16 | - | - | `frontend/tests/e2e/tenant-list.spec.ts` | LLD S5 |
| ST-PLT01-007-FE-17 | - | - | `frontend/tests/ux/tenant-list.ux.spec.ts` | LLD S5 |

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
| 1 | TBD-PLT01-13: 'No tenants yet' state | {blue}`EmptyState` with two wordings; second one Suggested{/blue} |  |
| 2 | TBD-PLT01-20: Meaning of Last activity | {blue}Time of the last check or sign-in; empty until the source exists{/blue} |  |
| 3 | ST-PLT01-007-FE-07: register DR-06 differs from the LLD. LLD says renderReadOnlyNote draws its own note | The register wins: The read-only note is the shared `ViewerNote` of EPIC-TEN-01 (the name ReadOnlyNotice is retired). renderReadOnlyNote only chooses the wording and calls ViewerNote. |  |
| 4 | ST-PLT01-007-FE-09: register DR-06 differs from the LLD. LLD says New (shared console piece), owner EPIC-PLT-01 | The register wins: FilterBar is built by EPIC-TEN-01 (DR-06). Use it; do not build a copy (DR-01). If EPIC-TEN-01 is not built when this card starts, make the minimal stand-in described in section 8 and hand it over. |  |
| 5 | ST-PLT01-007-FE-10: register DR-06 differs from the LLD. LLD says New (shared console piece), owner EPIC-PLT-01 | The register wins: EmptyState is built by EPIC-TEN-01 (DR-06). Use it with the two wordings of the list; do not build a copy (DR-01). Same stand-in rule as FilterBar. |  |
| 6 | The Limits row action opens a screen of EPIC-PLT-02, which may not be built yet. The skill's Coming soon card needs its own sub-task id and the LLD reserved none. | {blue}ST-PLT01-007-FE-06 links to the route constant; until PLT-02 exists it links to the shared Coming soon placeholder; the PLT-02 card then replaces it.{/blue} |  |
| 7 | Page paths under `app/(platform)/tenants/tenantlist` follow the structure; the HF page is the only picture of the list. | {blue}Keep; accepted differences between the HF page and the build are written here.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
