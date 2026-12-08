# Sub-tasks US-PLT02-009 Platform user opens the limits of a tenant from the list or the menu (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-009. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-009 - Platform user opens the limits of a tenant from the list or the menu (FE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 14: 009-FE-01 to 009-FE-14 |
| Acceptance criteria | 6 (1 security) |
| Contracts used | C-PLT02-01, C-PLT02-02 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-009-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-009-01 | AC-PLT-06-01 | Given the Tenant List, when the Super Administrator chooses Limits on a row, then the screen opens for that tenant with its name and code in the title; and given the menu item, when it is chosen, then a tenant picker comes first and the form is empty until a tenant is chosen (decision P-D2). | TC-PLT02-009-J01 | TC-PLT02-009-E01 | ST-PLT02-009-FE-01, ST-PLT02-009-FE-02, ST-PLT02-009-FE-03, ST-PLT02-009-FE-04, ST-PLT02-009-FE-06; tests in ST-PLT02-009-FE-14 |
| AC-US-PLT02-009-02 | AC-PLT-06-02 | Given a tenant is chosen, when the screen opens, then it shows the current request limit per minute (per API key), the monthly allowance, and the optional capabilities with their on or off state. | TC-PLT02-009-J02 | TC-PLT02-009-E02 | ST-PLT02-009-FE-05, ST-PLT02-009-FE-08, ST-PLT02-009-FE-11, ST-PLT02-009-FE-12, ST-PLT02-009-FE-13; tests in ST-PLT02-009-FE-14 |
| AC-US-PLT02-009-03 | AC-PLT-06-12 | Given the 80% rule, when the screen is read, then it states that the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT02-009-J03 | TC-PLT02-009-E03 | ST-PLT02-009-FE-05, ST-PLT02-009-FE-13; tests in ST-PLT02-009-FE-14 |
| AC-US-PLT02-009-04 | AC-PLT-06-14 | Given a View-only Support user, when they open the screen, then they read the limits and features, the fields are disabled and Save and apply is not shown (decision P-D7). | TC-PLT02-009-J04 | TC-PLT02-009-E04 | ST-PLT02-009-FE-05, ST-PLT02-009-FE-07; tests in ST-PLT02-009-FE-14 |
| AC-US-PLT02-009-05 | AC-PLT-06-15 | Given the picker, when it is opened, then Active and Suspended tenants are listed (a suspended one marked) and Offboarded tenants are not. | TC-PLT02-009-J05 | TC-PLT02-009-E05 | ST-PLT02-009-FE-06, ST-PLT02-009-FE-09, ST-PLT02-009-FE-11; tests in ST-PLT02-009-FE-14 |
| AC-US-PLT02-009-06 | AC-SEC-PLT-06-01 | Given a View-only Support user, a tenant administrator or a tenant viewer, when they look for the change controls, then Save and apply is not shown and a tenant administrator has no such page for their own tenant; the server refusal, not the hidden button, is the control. | TC-PLT02-009-S01 (security suite) | - | ST-PLT02-009-FE-05; tests in ST-PLT02-009-FE-14 |

UX tests of this story (one per HF state, card ST-PLT02-010-FE-10): UX-PLT-06-main.

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Console shell `PlatformShell` (side menu, top bar, crumbs) | EPIC-PLT-03 | A minimal `PlatformShell` placeholder made by EPIC-LGN-01 or PLT-01 if PLT-03 is later |
| Ported HF stylesheet `frontend/src/styles/hf-tokens.css`, `hf-ui.css` (blocks used here: card, field, input, select, help, err, alert, btn, toasts) | EPIC-LGN-01 (first front-end epic) | Copy from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets/` if not yet ported |
| Shared ui `Card`, `Alert`, `Button`, `Input`, `Select`, `Toast` | first front-end epics (LGN-01, PLT-01) | Plain markup with the HF classes |
| `frontend/src/lib/api-client.ts`, `store` with the session role | EPIC-LGN-01 | None; the role comes from the signed-in session |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-009-FE-14 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-009-FE-12 | TC-PLT02-009-J02, TC-PLT02-009-E02 | LimitsView, PickerItem, FeatureState |
| 3 | ST-PLT02-009-FE-13 | TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03 | LIMITS_TEXT.HF wording |
| 4 | ST-PLT02-009-FE-10 | unit test beside the code | tenantKeys.limits, tenantKeys.picker |
| 5 | ST-PLT02-009-FE-03 | TC-PLT02-009-J01, TC-PLT02-009-E01 | ROUTES.tenantLimits, ROUTES.tenantLimitsFor |
| 6 | ST-PLT02-009-FE-11 | TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J05, TC-PLT02-009-E05 | limitsService.getLimits, limitsService.getPicker |
| 7 | ST-PLT02-009-FE-08 | TC-PLT02-009-J02, TC-PLT02-009-E02 | useTenantLimits.query |
| 8 | ST-PLT02-009-FE-09 | TC-PLT02-009-J05, TC-PLT02-009-E05 | useTenantPicker.query |
| 9 | ST-PLT02-009-FE-04 | TC-PLT02-009-J01, TC-PLT02-009-E01 | TenantLimitsRoute.render |
| 10 | ST-PLT02-009-FE-05 | TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03, TC-PLT02-009-J04, TC-PLT02-009-E04, TC-PLT02-009-S01 | TenantLimitsPage.render, TenantLimitsPage.canEdit |
| 11 | ST-PLT02-009-FE-06 | TC-PLT02-009-J01, TC-PLT02-009-E01, TC-PLT02-009-J05, TC-PLT02-009-E05 | TenantPicker.render, TenantPicker.onChoose |
| 12 | ST-PLT02-009-FE-07 | TC-PLT02-009-J04, TC-PLT02-009-E04 | LimitsStatusBanners.renderReadOnly, LimitsStatusBanners.renderError |
| 13 | ST-PLT02-009-FE-01 | TC-PLT02-009-J01, TC-PLT02-009-E01 | page.default export renders TenantLimitsRoute |
| 14 | ST-PLT02-009-FE-02 | TC-PLT02-009-J01, TC-PLT02-009-E01 | page.default export renders TenantLimitsRoute |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-009-FE-01 page: default export renders TenantLimitsRoute

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(platform)/tenants/tenantlimits/[tenantId]/page.tsx` - New (named in structure 2.2) [not on disk yet] |
| Classes and methods | page: default export renders TenantLimitsRoute |
| What to do | 1. Create `frontend/src/app/(platform)/tenants/tenantlimits/[tenantId]/page.tsx`: page.default export renders TenantLimitsRoute. The page file only renders the route component (no logic). |
| Depends on | ST-PLT02-009-FE-04 (TenantLimitsRoute) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J01, TC-PLT02-009-E01. Closing card: ST-PLT02-009-FE-14. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (page); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-02 page: default export renders TenantLimitsRoute

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(platform)/tenants/tenantlimits/page.tsx` - New (Suggested: menu address with no tenant yet) [not on disk yet] |
| Classes and methods | page: default export renders TenantLimitsRoute |
| What to do | 1. Create `frontend/src/app/(platform)/tenants/tenantlimits/page.tsx`: page.default export renders TenantLimitsRoute. The page file only renders the route component (no logic). |
| Depends on | ST-PLT02-009-FE-04 (TenantLimitsRoute) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J01, TC-PLT02-009-E01. Closing card: ST-PLT02-009-FE-14. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (page); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-03 ROUTES: tenantLimits, tenantLimitsFor

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` - Extend (file made by the first front-end epic, EPIC-LGN-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | ROUTES: tenantLimits, tenantLimitsFor |
| What to do | 1. Extend `frontend/src/constants/addressMap.ts`: add ROUTES.tenantLimits, ROUTES.tenantLimitsFor. All addresses stay in this one file (F18). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J01, TC-PLT02-009-E01. Closing card: ST-PLT02-009-FE-14. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (addressmap); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-04 TenantLimitsRoute: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantLimitsRoute/TenantLimitsRoute.tsx` - New [not on disk yet] |
| Classes and methods | TenantLimitsRoute: render |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantLimitsRoute/TenantLimitsRoute.tsx`: TenantLimitsRoute.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 1: Menu entry: no tenant id, show TenantPicker and an empty form; a Tenant List row opens the page for that tenant. |
| Depends on | ST-PLT02-009-FE-05 (TenantLimitsPage) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J01, TC-PLT02-009-E01. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/components/TenantLimitsRoute/TenantLimitsRoute.test.tsx` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. Draws no block itself (route or wrapper); proof: UX-PLT-06-main in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-05 TenantLimitsPage: render, canEdit

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantLimitsPage/TenantLimitsPage.tsx` - New (named in structure 4.3) [not on disk yet] |
| Classes and methods | TenantLimitsPage: render, canEdit (HF blocks page-head, card, alerts; canEdit is from the session role) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantLimitsPage/TenantLimitsPage.tsx`: TenantLimitsPage.render, TenantLimitsPage.canEdit. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: HF blocks page-head, card, alerts; canEdit is from the session role.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 3: Super Administrator: fields editable; other roles: fields disabled, Save hidden, read-only note shown. |
| Depends on | ST-PLT02-009-FE-08 (useTenantLimits); ST-PLT02-009-FE-09 (useTenantPicker); ST-PLT02-009-FE-12 (limits.types.ts); ST-PLT02-009-FE-13 (LIMITS_TEXT); ST-PLT02-009-FE-06 (TenantPicker); ST-PLT02-009-FE-07 (LimitsStatusBanners) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03, TC-PLT02-009-J04, TC-PLT02-009-E04, TC-PLT02-009-S01. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/components/TenantLimitsPage/TenantLimitsPage.test.tsx` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-06-01 · The Save button is hidden for other roles; this is only a convenience, the server refusal is the control |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. Draws the HF block(s): page-head, card and the alerts; proof: UX-PLT-06-main in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-009-S01` of `AC-SEC-PLT-06-01` passes, and `@owasp A01 AC-SEC-PLT-06-01` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-06 TenantPicker: render, onChoose

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantPicker/TenantPicker.tsx` - New [not on disk yet] |
| Classes and methods | TenantPicker: render, onChoose (HF select with hint text) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantPicker/TenantPicker.tsx`: TenantPicker.render, TenantPicker.onChoose. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: HF select with hint text. |
| Depends on | ST-PLT02-009-FE-12 (limits.types.ts); ST-PLT02-009-FE-13 (LIMITS_TEXT) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J01, TC-PLT02-009-E01, TC-PLT02-009-J05, TC-PLT02-009-E05. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/components/TenantPicker/TenantPicker.test.tsx` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. Draws the HF block(s): select with hint text; proof: UX-PLT-06-main in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-07 LimitsStatusBanners: renderReadOnly, renderError

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx` - New (per DR-06; LLD says renderReadOnly draws the info alert itself) [not on disk yet] |
| Classes and methods | LimitsStatusBanners: renderReadOnly, renderError (HF alert info and alert warning) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx`: LimitsStatusBanners.renderReadOnly, LimitsStatusBanners.renderError. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: HF alert info and alert warning.<br>3. Per DR-06: renderReadOnly shows the shared `ViewerNote` of EPIC-TEN-01 (the name ReadOnlyNotice is retired); the HF wording is passed in.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 3: Super Administrator: fields editable; other roles: fields disabled, Save hidden, read-only note shown. |
| Depends on | ST-PLT02-009-FE-12 (limits.types.ts); ST-PLT02-009-FE-13 (LIMITS_TEXT) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J04, TC-PLT02-009-E04. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.test.tsx` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. Draws the HF block(s): alert info (read-only), alert warning (unsaved, stale) and alert success (saved); proof: UX-PLT-06-main in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-08 useTenantLimits: query

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useTenantLimits.ts` - New [not on disk yet] |
| Classes and methods | useTenantLimits: query |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useTenantLimits.ts`: useTenantLimits.query. Server data goes through this hook and the one service file (F8).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 2: Load the tenant's values; keep the `version` in form state. |
| Depends on | ST-PLT02-009-FE-10 (tenantKeys); ST-PLT02-009-FE-11 (limitsService); ST-PLT02-009-FE-12 (limits.types.ts) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J02, TC-PLT02-009-E02. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/hooks/useTenantLimits.test.ts` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (hook); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-09 useTenantPicker: query

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useTenantPicker.ts` - New [not on disk yet] |
| Classes and methods | useTenantPicker: query |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useTenantPicker.ts`: useTenantPicker.query. Server data goes through this hook and the one service file (F8).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 1: Menu entry: no tenant id, show TenantPicker and an empty form; a Tenant List row opens the page for that tenant. |
| Depends on | ST-PLT02-009-FE-10 (tenantKeys); ST-PLT02-009-FE-11 (limitsService); ST-PLT02-009-FE-12 (limits.types.ts) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J05, TC-PLT02-009-E05. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/hooks/useTenantPicker.test.ts` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (hook); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-10 tenantKeys: limits, picker

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/tenants/hooks/tenants.keys.ts` - Extend (file made by EPIC-PLT-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | tenantKeys: limits, picker |
| What to do | 1. Extend `frontend/src/features/tenants/hooks/tenants.keys.ts`: tenantKeys.limits, tenantKeys.picker. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-009-FE-14. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (keys); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-11 limitsService: getLimits, getPicker

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/limits.service.ts` - New (the epic said tenants.service.ts; a second file keeps both small) [not on disk yet] |
| Classes and methods | limitsService: getLimits, getPicker |
| What to do | 1. Create `frontend/src/features/tenants/services/limits.service.ts`: limitsService.getLimits, limitsService.getPicker. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 2: Load the tenant's values; keep the `version` in form state. |
| Depends on | ST-PLT02-009-FE-12 (limits.types.ts) |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J05, TC-PLT02-009-E05. Closing card: ST-PLT02-009-FE-14. Own unit test beside the code: `frontend/src/features/tenants/services/limits.service.test.ts` (no TC id of its own; it carries story US-PLT02-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (feservice); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-12 LimitsView, PickerItem, FeatureState

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/tenants/types/limits.types.ts` - New [not on disk yet] |
| Classes and methods | LimitsView, PickerItem, FeatureState |
| What to do | 1. Create `frontend/src/features/tenants/types/limits.types.ts`: LimitsView, PickerItem, FeatureState. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J02, TC-PLT02-009-E02. Closing card: ST-PLT02-009-FE-14. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (types); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-13 LIMITS_TEXT: HF wording

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/tenants/constants/limits.constants.ts` - New [not on disk yet] |
| Classes and methods | LIMITS_TEXT: HF wording (hints, 80% line, read-only note) |
| What to do | 1. Create `frontend/src/features/tenants/constants/limits.constants.ts`: LIMITS_TEXT.HF wording.<br>2. LLD note: hints, 80% line, read-only note. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03. Closing card: ST-PLT02-009-FE-14. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. No block of its own (constants); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-main. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-009-FE-14 tenant-limits-open.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-limits-open.spec.ts` - New [not on disk yet] |
| Classes and methods | open from list, open from menu with picker, view-only read |
| What to do | 1. Create `frontend/tests/e2e/tenant-limits-open.spec.ts` with the tests: open from list, open from menu with picker, view-only read. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds open from list, open from menu with picker, view-only read. Test cases of the story: TC-PLT02-009-S01, TC-PLT02-009-J01, TC-PLT02-009-E01, TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03, TC-PLT02-009-J04, TC-PLT02-009-E04, TC-PLT02-009-J05, TC-PLT02-009-E05. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) main. The e2e spec drives the states; their UX test ids (UX-PLT-06-main) belong to ST-PLT02-010-FE-10. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-009-FE-01 | AC-US-PLT02-009-01 | TC-PLT02-009-J01, TC-PLT02-009-E01 | `frontend/src/app/(platform)/tenants/tenantlimits/[tenantId]/page.tsx` | LLD S5 |
| ST-PLT02-009-FE-02 | AC-US-PLT02-009-01 | TC-PLT02-009-J01, TC-PLT02-009-E01 | `frontend/src/app/(platform)/tenants/tenantlimits/page.tsx` | LLD S5 |
| ST-PLT02-009-FE-03 | AC-US-PLT02-009-01 | TC-PLT02-009-J01, TC-PLT02-009-E01 | `frontend/src/constants/addressMap.ts` | LLD S5 |
| ST-PLT02-009-FE-04 | AC-US-PLT02-009-01 | TC-PLT02-009-J01, TC-PLT02-009-E01 | `frontend/src/features/tenants/components/TenantLimitsRoute/TenantLimitsRoute.tsx` | LLD S5 |
| ST-PLT02-009-FE-05 | AC-US-PLT02-009-02, AC-US-PLT02-009-03, AC-US-PLT02-009-04, AC-US-PLT02-009-06 | TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03, TC-PLT02-009-J04, TC-PLT02-009-E04, TC-PLT02-009-S01 | `frontend/src/features/tenants/components/TenantLimitsPage/TenantLimitsPage.tsx` | LLD S5 |
| ST-PLT02-009-FE-06 | AC-US-PLT02-009-01, AC-US-PLT02-009-05 | TC-PLT02-009-J01, TC-PLT02-009-E01, TC-PLT02-009-J05, TC-PLT02-009-E05 | `frontend/src/features/tenants/components/TenantPicker/TenantPicker.tsx` | LLD S5 |
| ST-PLT02-009-FE-07 | AC-US-PLT02-009-04 | TC-PLT02-009-J04, TC-PLT02-009-E04 | `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx` | LLD S5 |
| ST-PLT02-009-FE-08 | AC-US-PLT02-009-02 | TC-PLT02-009-J02, TC-PLT02-009-E02 | `frontend/src/features/tenants/hooks/useTenantLimits.ts` | LLD S5 |
| ST-PLT02-009-FE-09 | AC-US-PLT02-009-05 | TC-PLT02-009-J05, TC-PLT02-009-E05 | `frontend/src/features/tenants/hooks/useTenantPicker.ts` | LLD S5 |
| ST-PLT02-009-FE-10 | - | - | `frontend/src/features/tenants/hooks/tenants.keys.ts` | LLD S5 |
| ST-PLT02-009-FE-11 | AC-US-PLT02-009-02, AC-US-PLT02-009-05 | TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J05, TC-PLT02-009-E05 | `frontend/src/features/tenants/services/limits.service.ts` | LLD S5 |
| ST-PLT02-009-FE-12 | AC-US-PLT02-009-02 | TC-PLT02-009-J02, TC-PLT02-009-E02 | `frontend/src/features/tenants/types/limits.types.ts` | LLD S5 |
| ST-PLT02-009-FE-13 | AC-US-PLT02-009-02, AC-US-PLT02-009-03 | TC-PLT02-009-J02, TC-PLT02-009-E02, TC-PLT02-009-J03, TC-PLT02-009-E03 | `frontend/src/features/tenants/constants/limits.constants.ts` | LLD S5 |
| ST-PLT02-009-FE-14 | - | - | `frontend/tests/e2e/tenant-limits-open.spec.ts` | LLD S5 |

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
| 1 | TBD-PLT02-10: Change limits of a Suspended tenant | {blue}Read allowed; change allowed for Suspended, refused for Offboarded{/blue} |  |
| 2 | ST-PLT02-009-FE-07: register DR-06 differs from the LLD. LLD says renderReadOnly draws the info alert itself | The register wins: renderReadOnly shows the shared `ViewerNote` of EPIC-TEN-01 (the name ReadOnlyNotice is retired); the HF wording is passed in. |  |
| 3 | Menu entry with no tenant uses `tenantlimits/page.tsx` and the picker (Suggested in the LLD). | {blue}Keep; the HF page shows only the loaded state, so UX-PLT-06-main covers the loaded form.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
