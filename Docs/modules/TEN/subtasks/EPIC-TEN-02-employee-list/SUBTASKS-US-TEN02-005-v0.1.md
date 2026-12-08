# Sub-tasks US-TEN02-005 Tenant Admin or Viewer finds employees with search, filters and paging

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-005** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-005 - Tenant Admin or Viewer finds employees with search, filters and paging (FE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-01, C-TEN04-01 |
| High-fidelity page | `HF-TEN-09-employee-list.html` states: main, empty-list |
| Sub-tasks | 15 (closing the tests: ST-TEN02-005-FE-15) |
| Test cases | 13 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-005-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| TEN02-005-A1 | AC-TEN-09-01 | Given the tenant has enrolled employees, when a Tenant Admin or Viewer opens Employee List, then a table lists Employee ID, Name, Group and State, and the footer reads like '8 of 701 employees shown - a deactivated employee is not recognised' with the real numbers. | TC-TEN02-005-J01, TC-TEN02-005-E01 | ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-11, ST-TEN02-005-FE-14 and 1 more |
| TEN02-005-A2 | AC-TEN-09-02 | Given the list, when the user types an ID, a name or a group name in the search, then only matching employees are listed; with no match the list says so. | TC-TEN02-005-J02, TC-TEN02-005-E02 | ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-11, ST-TEN02-005-FE-14 and 1 more |
| TEN02-005-A3 | AC-TEN-09-03 | Given the group filter is set to a group, when it is applied, then only employees of that group are listed; 'All groups' lists all. | TC-TEN02-005-J03, TC-TEN02-005-E03 | ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-11, ST-TEN02-005-FE-14 and 1 more |
| TEN02-005-A4 | AC-TEN-09-13 | Given the tenant has no employee yet, when the list opens, then it shows 'No employees yet' and 'Enrol the first employee with a photo, or upload a list for many.' with a button Add employees. | TC-TEN02-005-J04, TC-TEN02-005-E04 | ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-11, ST-TEN02-005-FE-14 and 1 more |
| {blue}TEN02-005-A5{/blue} | AC-TEN-09-15 | {blue}Given a tenant with many employees, when the user moves to the next page, then the next employees are listed in the same order with the same search and filters.{/blue} | TC-TEN02-005-J05, TC-TEN02-005-E05 | ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-11, ST-TEN02-005-FE-14 and 1 more |
| {blue}TEN02-005-A6{/blue} | AC-TEN-09-16 | {blue}Given the state filter on the page, when the user picks Active or Deactivated, then only employees in that state are listed ('All states' shows both).{/blue} | TC-TEN02-005-J06, TC-TEN02-005-E06 | ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-11, ST-TEN02-005-FE-14 and 1 more |
| TEN02-005-A7 | AC-SEC-TEN-09-03 | Given a call with no valid sign-in, when the list asks for employees and the server refuses, then the page shows no employee data and takes the user to sign-in. | TC-TEN02-005-S01 | ST-TEN02-005-FE-06 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-005-FE-15) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-001-BE-05 | `RolePermissionPolicy` (policy) | used by ST-TEN02-005-FE-04 |
| ST-TEN02-001-BE-10 | `EmployeeItem` (schema) | used by ST-TEN02-005-FE-13 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-005-FE-15 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-005-FE-01 | none (behaviour tested by the callers) | Port (stylesheet port) |
| 3 | ST-TEN02-005-FE-03 | none (behaviour tested by the callers) | frontend/src/lib/api-client.ts (helper) |
| 4 | ST-TEN02-005-FE-04 | TC-TEN02-005-{J01-J06, E01-E06} | ROUTES (types) |
| 5 | ST-TEN02-005-FE-13 | TC-TEN02-005-{J01-J06, E01-E06} | EmployeeRow (types) |
| 6 | ST-TEN02-005-FE-12 | TC-TEN02-005-{J01-J06, E01-E06} | employeesService (service file) |
| 7 | ST-TEN02-005-FE-02 | none (behaviour tested by the callers) | TenantShell (shell) |
| 8 | ST-TEN02-005-FE-11 | TC-TEN02-005-{J01-J06, E01-E06} | useEmployees (hook) |
| 9 | ST-TEN02-005-FE-14 | TC-TEN02-005-{J01-J06, E01-E06} | useGroupChoices (hook) |
| 10 | ST-TEN02-005-FE-07 | TC-TEN02-005-{J01-J06, E01-E06} | EmployeeTable (component) |
| 11 | ST-TEN02-005-FE-08 | TC-TEN02-005-{J01-J06, E01-E06} | EmployeePager (component) |
| 12 | ST-TEN02-005-FE-09 | none (behaviour tested by the callers) | FilterBar (component) |
| 13 | ST-TEN02-005-FE-10 | none (behaviour tested by the callers) | EmptyState (component) |
| 14 | ST-TEN02-005-FE-06 | TC-TEN02-005-{J01-J06, E01-E06, S01} | EmployeeListPage (page component) |
| 15 | ST-TEN02-005-FE-05 | TC-TEN02-005-{J01-J06, E01-E06} | frontend/src/app/(tenant)/employees/employeelist/page.tsx (page) |
| 16 | ST-TEN02-005-FE-15 (code part) | the cases are red; make them green | EmployeeListPageTests; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-005-FE-01 hf-tokens.css (stylesheet port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/styles/hf-tokens.css and hf-ui.css` - Reuse (built first by EPIC-LGN-01); New only if absent (per DR-06; LLD says new (shared, ported from the HF mock-ups)) |
| Classes and methods | Port of docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/hf-tokens.css and hf-ui.css; no .module.css (F11) |
| What to do | Register (DR-06): DR-06: EPIC-LGN-01 builds the ported HF stylesheets first. Create them with the same names only if it is not built yet.<br>Do not rebuild `Port`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.0 file table row ST-TEN02-005-FE-01 |
| HF reference | Source `HF-TEN-09-employee-list.html` set 03-Tenant-Admin: assets/hf-tokens.css and hf-ui.css; UX tests of every state prove the port (UX-TEN09-01, UX-TEN09-05, UX-TEN09-02 and the rest) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-02 TenantShell (shell)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/layout/TenantShell/TenantShell.tsx (+ index.ts)` - Reuse (built by EPIC-TEN-01, DR-06) (per DR-06; LLD says new (shared; first epic that needs it builds it)) |
| Classes and methods | TenantShell: side menu, top bar, breadcrumb, toast area; wraps (tenant) pages |
| What to do | Register (DR-06): DR-06: EPIC-TEN-01 builds TenantShell (card ST-TEN01-008-FE-02). This card only wraps the page in it.<br>Do not rebuild `TenantShell`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.0 file table row ST-TEN02-005-FE-02 |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-03 api (helper)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/api-client.ts` - Reuse (ApiClient, built by EPIC-LGN-01) (per DR-06; LLD says new (shared; EPIC-LGN-01 or first user)) |
| Classes and methods | api-client: base URL, session cookie, standard error body, 401 to sign-in |
| What to do | Register (DR-06): DR-06: EPIC-LGN-01 builds ApiClient (base URL, session cookie, standard error body, 401 to sign-in).<br>Do not rebuild `this item`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.0 file table row ST-TEN02-005-FE-03 |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); the answer class decides the message in the component |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-04 addressMap.ts (types)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` - Extend (created by EPIC-LGN-01; new only if absent) (per DR-06; LLD says extend or new (shared)) |
| Classes and methods | ROUTES.tenant.employees.employeeList = /tenant/employees/employeelist (F18) |
| What to do | Register (DR-06): DR-06: the address map is part of the console base built by EPIC-LGN-01.<br>Create the types and constants (ROUTES.tenant.employees.employeeList = /tenant/employees/employeelist (F18)) used by the feature. |
| Depends on | ST-TEN02-001-BE-05, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN02-005-FE-04 (Foundation (thin, shared)) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-05 page (page)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(tenant)/employees/employeelist/page.tsx` - new (thin, F1) |
| Classes and methods | page: renders EmployeeListPage |
| What to do | Create the thin Next.js page that renders the route component. No logic here (rule F1). |
| Depends on | ST-TEN02-005-FE-06, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, file table row ST-TEN02-005-FE-05 (Slice 5 - Page: search, filters, table, paging) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; UX test ids: UX-TEN09-01, UX-TEN09-05 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-06 EmployeeListPage (page component)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.tsx (+ index.ts)` - new |
| Classes and methods | EmployeeListPage: holds search, filters, dialogs; role-aware (US-TEN02-009) |
| What to do | Note: The Add employees button goes to the page of EPIC-TEN-03. Until that page exists it shows the shared Coming soon placeholder; EPIC-TEN-03's card says it replaces the Coming soon page of Add employees. Search and filters are kept in page state, never in the address.<br>Build `EmployeeListPage` (EmployeeListPage: holds search, filters, dialogs; role-aware (US-TEN02-009)). It chooses what to draw from the reply (main, table view, no data, suspended, error) and wires the hooks and child components.<br>Steps (from the LLD steps table):<br>1. On open ask C-TEN02-01 with no search, All groups, All states; keep search and filters in page state only (not in the address, because the address would show names) [A02: no personal data in the URL]<br>2. Typing waits 300 ms (suggested), cuts at 100 characters; a filter change resets the cursor [comfort only; the server decides]<br>3. Next and Previous send the cursor of the earlier reply with the same filters<br>4. 401: go to sign-in and draw no employee data; 403: show the no-access message; 5xx or network: message and Retry [A07: AC-SEC-TEN-09-03]<br>5. Draw the state as a word (Active, Deactivated), never by colour alone; names as plain text (no raw HTML) [A03: console output rules (EPIC-SEC-01)] |
| Depends on | ST-TEN02-005-FE-09, ST-TEN02-005-FE-11, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-04, ST-TEN02-005-FE-10, ST-TEN02-005-FE-14, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD); TC-TEN02-005-{S01} in `backend/tests/security/test_story_005_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table "Steps: useEmployees and EmployeeListPage" (slice 6.5 Slice 5 - Page: search, filters, table, paging) |
| OWASP | A01 · AC-SEC-TEN-09-03 · proved by the security test TC-TEN02-005-S01 of this story (the security pack); A07 · AC-SEC-TEN-09-03 · proved by the security test TC-TEN02-005-S01 of this story (the security pack) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: Page header and 'Add employees' button (state page-head, page-actions, btn btn-primary); UX test ids: UX-TEN09-01, UX-TEN09-05 |
| Prevention checks | Late call: a reply that arrives after sign-out or a 401 draws no data and is ignored (supporting test) |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-03` passes, and `@owasp A01 AC-SEC-TEN-09-03`, `@owasp A07 AC-SEC-TEN-09-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-07 EmployeeTable (component)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/EmployeeTable/EmployeeTable.tsx (+ index.ts)` - new |
| Classes and methods | EmployeeTable: table, cards on a phone, state badge in words, footer 'n of N' |
| What to do | Build the component `EmployeeTable` (EmployeeTable: table, cards on a phone, state badge in words, footer 'n of N') with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>Steps (from the LLD steps table):<br>1. Draw the state as a word (Active, Deactivated), never by colour alone; names as plain text (no raw HTML) [A03: console output rules (EPIC-SEC-01)] |
| Depends on | ST-TEN02-005-FE-04, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table "Steps: useEmployees and EmployeeListPage" (slice 6.5 Slice 5 - Page: search, filters, table, paging) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: Table with ID, Name, Group, State, actions (state table-wrap, tbl, badge b-success or b-neutral, act); Footer 'n of N employees shown' (state card-foot); UX test ids: UX-TEN09-01, UX-TEN09-05 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-08 EmployeePager (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/components/EmployeePager/EmployeePager.tsx (+ index.ts)` - new |
| Classes and methods | EmployeePager: Previous and Next with the cursor |
| What to do | Build the component `EmployeePager` (EmployeePager: Previous and Next with the cursor) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>Steps (from the LLD steps table):<br>1. Next and Previous send the cursor of the earlier reply with the same filters |
| Depends on | ST-TEN02-005-FE-11, ST-TEN02-005-FE-04, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table "Steps: useEmployees and EmployeeListPage" (slice 6.5 Slice 5 - Page: search, filters, table, paging) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: Paging (not drawn, B-05, suggested) (state btn btn-text); UX test ids: UX-TEN09-01, UX-TEN09-05 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-09 FilterBar (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/FilterBar/FilterBar.tsx (+ index.ts)` - Reuse (FilterBar, built by EPIC-TEN-01, DR-06) (per DR-06; LLD says new (shared with EPIC-TEN-07)) |
| Classes and methods | FilterBar: search box (100 characters), group dropdown, state dropdown |
| What to do | Register (DR-06): DR-06: EPIC-TEN-01 builds FilterBar. This epic uses it with a search box (100 characters), a group list and a state list.<br>Do not rebuild `FilterBar`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-04, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.5 file table row ST-TEN02-005-FE-09 |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: Search, group dropdown, state dropdown (state toolbar, search, input, select); UX test ids: UX-TEN09-01, UX-TEN09-05 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-10 EmptyState (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/EmptyState/EmptyState.tsx (+ index.ts)` - Reuse (EmptyState, built by EPIC-TEN-01, DR-06) (per DR-06; LLD says new (shared; first builder wins)) |
| Classes and methods | EmptyState: title, text, action slot |
| What to do | Register (DR-06): DR-06: EPIC-TEN-01 builds EmptyState (card ST-TEN01-014-FE-01).<br>Do not rebuild `EmptyState`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-04, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.5 file table row ST-TEN02-005-FE-10 |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: Empty list 'No employees yet' (state card-body, muted); UX test ids: UX-TEN09-01, UX-TEN09-05 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; the UX test of its states passes (UX-TEN09-01, UX-TEN09-05) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-11 useEmployees (hook)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/hooks/useEmployees.ts and employees.keys.ts` - new |
| Classes and methods | useEmployees (TanStack Query, cursor, filters kept in page state); employeesKeys |
| What to do | Create the hook `useEmployees` (useEmployees (TanStack Query, cursor, filters kept in page state); employeesKeys) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component.<br>Steps (from the LLD steps table):<br>1. On open ask C-TEN02-01 with no search, All groups, All states; keep search and filters in page state only (not in the address, because the address would show names) [A02: no personal data in the URL]<br>2. Typing waits 300 ms (suggested), cuts at 100 characters; a filter change resets the cursor [comfort only; the server decides]<br>3. Next and Previous send the cursor of the earlier reply with the same filters<br>4. 401: go to sign-in and draw no employee data; 403: show the no-access message; 5xx or network: message and Retry [A07: AC-SEC-TEN-09-03]<br>5. Draw the state as a word (Active, Deactivated), never by colour alone; names as plain text (no raw HTML) [A03: console output rules (EPIC-SEC-01)] |
| Depends on | ST-TEN02-005-FE-09, ST-TEN02-005-FE-07, ST-TEN02-005-FE-06, ST-TEN02-005-FE-08, ST-TEN02-005-FE-12, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table "Steps: useEmployees and EmployeeListPage" (slice 6.5 Slice 5 - Page: search, filters, table, paging) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-12 employeesService (service file)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/services/employees.service.ts` - new |
| Classes and methods | employeesService: listEmployees, updateEmployee, setEmployeeState, deleteFaceData |
| What to do | Create the service file `employeesService` (employeesService: listEmployees, updateEmployee, setEmployeeState, deleteFaceData). It is the only file that calls the api-client for these routes. Plain functions, typed in and out. |
| Depends on | ST-TEN02-005-FE-04, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, file table row ST-TEN02-005-FE-12 (Slice 5 - Page: search, filters, table, paging) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); the answer class decides the message in the component |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-13 employee.types.ts (types)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/types/employee.types.ts and constants/employees.constants.ts` - new |
| Classes and methods | EmployeeRow, EmployeePage types; PAGE_SIZE = 50, SEARCH_MAX = 100 |
| What to do | Create the types and constants (EmployeeRow, EmployeePage types; PAGE_SIZE = 50, SEARCH_MAX = 100) used by the feature. |
| Depends on | ST-TEN02-001-BE-10, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, file table row ST-TEN02-005-FE-13 (Slice 5 - Page: search, filters, table, paging) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-14 useGroupChoices (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/hooks/useGroupChoices.ts` - new |
| Classes and methods | useGroupChoices: wraps useActiveGroups imported from features/sites (EPIC-TEN-04, stand-in fixture) |
| What to do | Create the hook `useGroupChoices` (useGroupChoices: wraps useActiveGroups imported from features/sites (EPIC-TEN-04, stand-in fixture)) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component. |
| Depends on | ST-TEN02-005-FE-12, ST-TEN02-005-FE-15 (the tests of the story, written first) |
| Test first | TC-TEN02-005-{J01-J06, E01-E06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, file table row ST-TEN02-005-FE-14 (Slice 5 - Page: search, filters, table, paging) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-005-FE-15 EmployeeListPage.test.tsx (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx and EmployeeTable.test.tsx` - new |
| Classes and methods | EmployeeListPageTests, EmployeeTableTests (J) |
| What to do | Write the test file(s) with the cases listed (EmployeeListPageTests, EmployeeTableTests (J)). Cases start red and become green as the component cards are built. |
| Depends on | ST-TEN02-005-FE-01, ST-TEN02-005-FE-02, ST-TEN02-005-FE-03, ST-TEN02-005-FE-04, ST-TEN02-005-FE-05, ST-TEN02-005-FE-06, ST-TEN02-005-FE-07, ST-TEN02-005-FE-08, ST-TEN02-005-FE-09, ST-TEN02-005-FE-10, ST-TEN02-005-FE-11, ST-TEN02-005-FE-12, ST-TEN02-005-FE-13, ST-TEN02-005-FE-14 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx`: EmployeeListPageTests, EmployeeTableTests (J); TC-TEN02-005-{J01-J06} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` (LLD); TC-TEN02-005-{E01-E06} in `frontend/tests/e2e/employees/story_005.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-005-{S01} in `backend/tests/security/test_story_005_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN09-01, UX-TEN09-05 in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, file table row ST-TEN02-005-FE-15 (Slice 5 - Page: search, filters, table, paging) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-01, UX-TEN09-05 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (13 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-005-FE-01 | supports the story | none of its own | `frontend/src/styles/hf-tokens.css` | 6.0 Foundation (thin, shared) |
| ST-TEN02-005-FE-02 | supports the story | none of its own | `frontend/src/components/layout/TenantShell/TenantShell.tsx` | 6.0 Foundation (thin, shared) |
| ST-TEN02-005-FE-03 | supports the story | none of its own | `frontend/src/lib/api-client.ts` | 6.0 Foundation (thin, shared) |
| ST-TEN02-005-FE-04 | supports the story | none of its own | `frontend/src/constants/addressMap.ts` | 6.0 Foundation (thin, shared) |
| ST-TEN02-005-FE-05 | supports the story | none of its own | `frontend/src/app/(tenant)/employees/employeelist/page.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-06 | TEN02-005-A1, TEN02-005-A2, TEN02-005-A3, TEN02-005-A4, TEN02-005-A5, TEN02-005-A6, TEN02-005-A7 | TC-TEN02-005-{J01-J06, E01-E06, S01} | `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-07 | TEN02-005-A1, TEN02-005-A2, TEN02-005-A3, TEN02-005-A4, TEN02-005-A5, TEN02-005-A6 | TC-TEN02-005-{J01-J06, E01-E06} | `frontend/src/features/employees/components/EmployeeTable/EmployeeTable.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-08 | TEN02-005-A1, TEN02-005-A2, TEN02-005-A3, TEN02-005-A4, TEN02-005-A5, TEN02-005-A6 | TC-TEN02-005-{J01-J06, E01-E06} | `frontend/src/features/employees/components/EmployeePager/EmployeePager.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-09 | supports the story | none of its own | `frontend/src/components/console/FilterBar/FilterBar.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-10 | supports the story | none of its own | `frontend/src/components/console/EmptyState/EmptyState.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-11 | TEN02-005-A1, TEN02-005-A2, TEN02-005-A3, TEN02-005-A4, TEN02-005-A5, TEN02-005-A6 | TC-TEN02-005-{J01-J06, E01-E06} | `frontend/src/features/employees/hooks/useEmployees.ts` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-12 | supports the story | none of its own | `frontend/src/features/employees/services/employees.service.ts` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-13 | supports the story | none of its own | `frontend/src/features/employees/types/employee.types.ts` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-14 | TEN02-005-A1, TEN02-005-A2, TEN02-005-A3, TEN02-005-A4, TEN02-005-A5, TEN02-005-A6 | TC-TEN02-005-{J01-J06, E01-E06} | `frontend/src/features/employees/hooks/useGroupChoices.ts` | 6.5 Slice 5 - Page: search, filters, table, paging |
| ST-TEN02-005-FE-15 | TEN02-005-A1, TEN02-005-A2, TEN02-005-A3, TEN02-005-A4, TEN02-005-A5, TEN02-005-A6 | TC-TEN02-005-{J01-J06, E01-E06} | `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` | 6.5 Slice 5 - Page: search, filters, table, paging |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (when pass 2 exists, the card gains its file path). Until then build from the steps in the card.
- Test first: write the failing test of the card from the test-pack card, then the code.
- Update the LLD with the code in the same pull request; if code and LLD differ, the LLD is corrected first.
- Status values in the class block: `pseudo`, `elaborated`, `built`. A class with a security row is `built` only when its S test passes.
- Platform classes are reused, never copied (EPIC-SEC-01, EPIC-PLT-03, EPIC-LGN-01 as named in Depends on).
- No secret, name, image, template or token in any log line or test output.
- Where the LLD and the decision register differ, the register wins (it is named in the card).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-TEN02-005-FE-01: LLD says new (shared, ported from the HF mock-ups); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | ST-TEN02-005-FE-02: LLD says new (shared; first epic that needs it builds it); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 3 | ST-TEN02-005-FE-03: LLD says new (shared; EPIC-LGN-01 or first user); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 4 | ST-TEN02-005-FE-04: LLD says extend or new (shared); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 5 | ST-TEN02-005-FE-09: LLD says new (shared with EPIC-TEN-07); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 6 | ST-TEN02-005-FE-10: LLD says new (shared; first builder wins); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 7 | 'Add employees' goes to EPIC-TEN-03, built later; ids are fixed so there is no separate Coming soon card | {blue}Inside the EmployeeListPage card the button links to the shared Coming soon placeholder; EPIC-TEN-03's card says 'replaces the Coming soon page of Add employees'.{/blue} | Open |
| 8 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-03 (on ST-TEN02-005-FE-06). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 9 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 10 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
