# Sub-tasks US-TEN01-008 Tenant user reads the dashboard tiles and chooses period and gate

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-008** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-008 - Tenant user reads the dashboard tiles and chooses period and gate (FE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-03 |
| High-fidelity page | `HF-TEN-03-tenant-dashboard.html` states: main |
| Sub-tasks | 17 (closing the tests: ST-TEN01-008-IN-01) |
| Test cases | 12 named in section 2 (2 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-008-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-008-01 | AC-TEN-03-01 | Given a Tenant Admin or Viewer has signed in, when the console opens, then the Tenant Dashboard is the landing page and shows the tiles checks this month, spoof attempts blocked, response time p95 against the 250 ms target and refused (all reasons), for the signed-in user's tenant. | TC-TEN01-008-J01, TC-TEN01-008-E01 | ST-TEN01-008-FE-02, ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09 and 4 more |
| AC-US-TEN01-008-02 | AC-TEN-03-02 | Given checks were made today, when the summary is read, then the tile figures equal the values of the summary for the same period. | TC-TEN01-008-J02, TC-TEN01-008-E02 | ST-TEN01-008-FE-02, ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09 and 4 more |
| AC-US-TEN01-008-03 | AC-TEN-03-03 | Given the user picks today, this week or this month and one gate, when the choice is applied, then every tile and panel shows only that period and gate; with 'All gates' the figures of all gates of the tenant are added up. | TC-TEN01-008-J03, TC-TEN01-008-E03 | ST-TEN01-008-FE-02, ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09 and 4 more |
| {blue}AC-US-TEN01-008-04{/blue} | AC-TEN-03-04 | {blue}Given the user wants a period that is not today, week or month, when they choose a date range, then the dashboard shows that range.{/blue} | TC-TEN01-008-J04, TC-TEN01-008-E04 | ST-TEN01-008-FE-02, ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09 and 4 more |
| {blue}AC-US-TEN01-008-05{/blue} | AC-TEN-03-14 | {blue}Given the dashboard is open, when new checks arrive, then the 'data to' time on the page shows how fresh the figures are and the figures are refreshed at a stated interval.{/blue} | TC-TEN01-008-J05, TC-TEN01-008-E05 | ST-TEN01-008-FE-02, ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09 and 4 more |
| AC-US-TEN01-008-06 | AC-SEC-TEN-03-03 | Given a session idle for more than 15 minutes, when the user acts on the dashboard, then the request is refused and the user is taken to sign-in; after sign-out the dashboard data calls are refused. | TC-TEN01-008-S01 | ST-TEN01-008-FE-06 |
| {blue}AC-US-TEN01-008-07{/blue} | AC-SEC-TEN-03-05 | {blue}Given a gate name that contains markup, quotes or a leading = + - @, when it is shown on the dashboard, then it is shown as plain text.{/blue} | TC-TEN01-008-S02 | ST-TEN01-008-FE-09 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-008-IN-01) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-002-BE-01 | `MetricName` (enum) | used by ST-TEN01-008-FE-15 |

Platform classes used, not rebuilt: Reuse SessionAuthenticationService (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-008-IN-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-008-FE-01 | none (behaviour tested by the callers) | frontend/tokens/ (stylesheet port) |
| 3 | ST-TEN01-008-FE-03 | TC-TEN01-008-{J01-J05, E01-E05} | ROUTES (types) |
| 4 | ST-TEN01-008-FE-04 | none (behaviour tested by the callers) | istDay (helper) |
| 5 | ST-TEN01-008-FE-15 | TC-TEN01-008-{J01-J05, E01-E05} | KpisReply (types) |
| 6 | ST-TEN01-008-FE-16 | TC-TEN01-008-{J01-J05, E01-E05} | buildPeriodPresets (helper) |
| 7 | ST-TEN01-008-FE-13 | TC-TEN01-008-{J01-J05, E01-E05} | getKpis (service file) |
| 8 | ST-TEN01-008-FE-14 | TC-TEN01-008-{J01-J05, E01-E05} | dashboardFilterSchema (zod schema) |
| 9 | ST-TEN01-008-FE-02 | TC-TEN01-008-{J01-J05, E01-E05} | TenantShell (shell) |
| 10 | ST-TEN01-008-FE-10 | TC-TEN01-008-{J01-J05, E01-E05} | useDashboardKpis (hook) |
| 11 | ST-TEN01-008-FE-11 | TC-TEN01-008-{J01-J05, E01-E05} | useDashboardFilter (hook) |
| 12 | ST-TEN01-008-FE-12 | TC-TEN01-008-{J01-J05, E01-E05} | monitoringKeys (hook) |
| 13 | ST-TEN01-008-FE-08 | TC-TEN01-008-{J01-J05, E01-E05} | KpiTiles (component) |
| 14 | ST-TEN01-008-FE-09 | TC-TEN01-008-{J01-J05, E01-E05, S02} | PeriodGateFilter (component) |
| 15 | ST-TEN01-008-FE-06 | TC-TEN01-008-{J01-J05, E01-E05, S01} | DashboardRoute (page component) |
| 16 | ST-TEN01-008-FE-07 | TC-TEN01-008-{J01-J05, E01-E05} | DashboardPage (page component) |
| 17 | ST-TEN01-008-FE-05 | TC-TEN01-008-{J01-J05, E01-E05} | frontend/src/app/(tenant)/dashboard/page.tsx (page) |
| 18 | ST-TEN01-008-IN-01 (code part) | the cases are red; make them green | frontend/tests/e2e/tenant-dashboard.spec.ts; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-008-FE-01 design (stylesheet port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css of 03-Tenant-Admin)` - Reuse (built first by EPIC-LGN-01); New only if absent (per DR-06; LLD says New (IA 02, ported once)) |
| Classes and methods | design tokens, base styles |
| What to do | Register (DR-06): DR-06: EPIC-LGN-01 ports the HF stylesheets first. Check the files exist; create them with the same names only if EPIC-LGN-01 is not built yet.<br>Do not rebuild `this item`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit.<br>LLD note: Source: docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets. |
| Depends on | ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.0 file table row ST-TEN01-008-FE-01 |
| HF reference | Source `HF-TEN-03-tenant-dashboard.html` set 03-Tenant-Admin: assets/hf-tokens.css and hf-ui.css; UX tests of every state prove the port (UX-TEN03-main, UX-TEN03-main, UX-TEN03-main and the rest) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-02 TenantShell (shell)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/layout/TenantShell/TenantShell.tsx` - New (built here, DR-06) (per DR-06; LLD says Reuse (shell of EPIC-LGN-01 or EPIC-TEN-02)) |
| Classes and methods | TenantShell, SideMenu, TopBar |
| What to do | Register (DR-06): DR-06: EPIC-TEN-01 builds TenantShell (with SideMenu and TopBar). EPIC-TEN-02 and the other tenant epics reuse it.<br>Build (or reuse) the shell component TenantShell, SideMenu, TopBar: side menu, top bar, breadcrumb and toast area as in the HF frame; it wraps the tenant pages.<br>From the LLD: HF fidelity (once for IA 02): stylesheet port from hf-tokens.css and hf-ui.css of 03-Tenant-Admin; frame component TenantShell. The pseudo-code header of every front-end file carries @hf TEN-03.<br>LLD note: The HF frame; the dashboard is the landing page after sign-in. |
| Depends on | ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/components/layout/TenantShell/TenantShell.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 (slice text under the file table, Foundation (shared, thin)) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-03 addressMap.ts (types)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` - Extend (created by EPIC-LGN-01; new only if absent) (per DR-06; LLD says Extend if present) |
| Classes and methods | ROUTES.dashboard (/dashboard), ROUTES.apiKeys link |
| What to do | Register (DR-06): DR-06: the address map is part of the console base built by EPIC-LGN-01.<br>Create the types and constants (ROUTES.dashboard (/dashboard), ROUTES.apiKeys link) used by the feature.<br>LLD note: F18. |
| Depends on | ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/constants/addressMap.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-008-FE-03 (Foundation (shared, thin)) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-04 istDay (helper)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/istDay.ts` - Reuse (EPIC-PLT-03; extend with week) |
| Classes and methods | istDay, istWeekStart, istMonthStart |
| What to do | Do not rebuild `istDay`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit.<br>LLD note: Period presets are IST days. |
| Depends on | ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.0 file table row ST-TEN01-008-FE-04 |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-05 page (page)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(tenant)/dashboard/page.tsx` - New |
| Classes and methods | page (thin) |
| What to do | Create the thin Next.js page that renders the route component. No logic here (rule F1).<br>LLD note: Renders DashboardRoute. |
| Depends on | ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/app/(tenant)/dashboard/page.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-05 (Slice F - Dashboard page, tiles and filter) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-06 DashboardRoute (page component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/DashboardRoute/DashboardRoute.tsx` - New |
| Classes and methods | DashboardRoute, DashboardRoute.handleUnauthorised |
| What to do | Build `DashboardRoute` (DashboardRoute, DashboardRoute.handleUnauthorised). It chooses what to draw from the reply (main, table view, no data, suspended, error) and wires the hooks and child components.<br>From the LLD: Behaviour: the page sends only period and gate; both stay in the address. A 401 or an idle session over 15 minutes goes to sign-in (DashboardRoute.handleUnauthorised). Gate and reason names are plain text. A p95 above the target shows "target not met" (wording to confirm).<br>LLD note: Reads period, gate (and range) from the address; a 401 goes to sign-in. 9c puts DashboardPage in app; F1 moves it to the feature. |
| Depends on | ST-TEN01-008-FE-07, ST-TEN01-008-FE-03, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09, ST-TEN01-008-FE-10, ST-TEN01-008-FE-11, ST-TEN01-008-FE-12, Reuse SessionAuthenticationService (EPIC-SEC-01), ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/components/DashboardRoute/DashboardRoute.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-008-{S01} in `backend/tests/security/test_story_008_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (slice text under the file table, Slice F - Dashboard page, tiles and filter) |
| OWASP | A07 · AC-SEC-TEN-03-03 · A session idle over 15 minutes is refused and the user goes to sign-in; after sign-out the data calls are refused |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; UX test ids: UX-TEN03-main |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); the answer class decides the message in the component<br>Late call: a reply that arrives after sign-out or a 401 draws no data and is ignored (supporting test) |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-03-03` passes, and `@owasp A07 AC-SEC-TEN-03-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-07 DashboardPage (page component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/DashboardPage/DashboardPage.tsx` - New |
| Classes and methods | DashboardPage |
| What to do | Build `DashboardPage` (DashboardPage). It chooses what to draw from the reply (main, table view, no data, suspended, error) and wires the hooks and child components.<br>LLD note: Chooses main, table view, no data, suspended, error from the tiles reply. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09, ST-TEN01-008-FE-10, ST-TEN01-008-FE-11, ST-TEN01-008-FE-12, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/components/DashboardPage/DashboardPage.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-07 (Slice F - Dashboard page, tiles and filter) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Title, subtitle, month and data to line (state main); UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-08 KpiTiles (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/KpiTiles/KpiTiles.tsx` - New |
| Classes and methods | KpiTiles |
| What to do | Build the component `KpiTiles` (KpiTiles) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Four tiles; target met or not. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/components/KpiTiles/KpiTiles.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-08 (Slice F - Dashboard page, tiles and filter) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Four tiles: Checks this month, Spoof attempts blocked, Response time p95 against 250 ms, Refused (all reasons) (state main); UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-09 PeriodGateFilter (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/PeriodGateFilter/PeriodGateFilter.tsx` - New |
| Classes and methods | PeriodGateFilter |
| What to do | Build the component `PeriodGateFilter` (PeriodGateFilter) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Today, This week, This month, a date range (suggested); All gates or one. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/components/PeriodGateFilter/PeriodGateFilter.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-008-{S02} in `backend/tests/security/test_story_008_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-09 (Slice F - Dashboard page, tiles and filter) |
| OWASP | A03 · AC-SEC-TEN-03-05 · proved by the security test TC-TEN01-008-S02 of this story (the security pack) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Period list and gate list (state main, table-view); UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S02` of `AC-SEC-TEN-03-05` passes, and `@owasp A03 AC-SEC-TEN-03-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-10 useDashboardKpis (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useDashboardKpis.ts` - New |
| Classes and methods | useDashboardKpis |
| What to do | Create the hook `useDashboardKpis` (useDashboardKpis) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component.<br>LLD note: TanStack Query (F8); refetch on load and by a button. |
| Depends on | ST-TEN01-008-FE-13, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/hooks/useDashboardKpis.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-10 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-11 useDashboardFilter (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useDashboardFilter.ts` - New |
| Classes and methods | useDashboardFilter |
| What to do | Create the hook `useDashboardFilter` (useDashboardFilter) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component.<br>LLD note: Period and gate kept in the address. |
| Depends on | ST-TEN01-008-FE-13, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/hooks/useDashboardFilter.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-11 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-12 monitoringKeys (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/monitoring.keys.ts` - New |
| Classes and methods | monitoringKeys |
| What to do | Create the hook `monitoringKeys` (monitoringKeys) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component. |
| Depends on | ST-TEN01-008-FE-13, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/hooks/monitoring.keys.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-12 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-13 getKpis (service file)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/services/telemetry.service.ts` - New |
| Classes and methods | getKpis, getKpiSeries, downloadSeriesCsv |
| What to do | Create the service file `getKpis` (getKpis, getKpiSeries, downloadSeriesCsv). It is the only file that calls the api-client for these routes. Plain functions, typed in and out.<br>LLD note: Only file that calls the api-client for these routes. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/services/telemetry.service.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-13 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); the answer class decides the message in the component |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-14 dashboardFilterSchema (zod schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/schemas/telemetrySchema.ts` - New |
| Classes and methods | dashboardFilterSchema, kpisReplySchema (zod) |
| What to do | Create the zod schema(s) (dashboardFilterSchema, kpisReplySchema (zod)). They are a comfort check and the shape of the reply; the server decides.<br>LLD note: Comfort check and reply shape; server decides. |
| Depends on | ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/schemas/telemetrySchema.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-14 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-15 telemetry.types.ts (types)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/types/telemetry.types.ts` - New |
| Classes and methods | KpisReply, SeriesReply, MetricName |
| What to do | Create the types and constants (KpisReply, SeriesReply, MetricName) used by the feature. |
| Depends on | ST-TEN01-002-BE-01, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/types/telemetry.types.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-15 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-FE-16 buildPeriodPresets (helper)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/utils/periodPresets.ts` - New |
| Classes and methods | buildPeriodPresets |
| What to do | Create the helper `buildPeriodPresets` (buildPeriodPresets). Pure functions; dates use the shared IST day helper.<br>LLD note: Uses src/lib/istDay.ts. |
| Depends on | ST-TEN01-008-FE-04, ST-TEN01-008-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-008-{J01-J05, E01-E05} in `frontend/src/features/monitoring/utils/periodPresets.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-FE-16 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-008-IN-01 tenant-dashboard.spec.ts (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/e2e/tenant-dashboard.spec.ts` - New |
| Classes and methods | dashboard journeys and UX per state (Playwright) |
| What to do | Write the test file(s) with the cases listed (dashboard journeys and UX per state (Playwright)). Cases start red and become green as the component cards are built.<br>LLD note: Also frontend/tests/ux/tenant-dashboard.ux.spec.ts for the four states. |
| Depends on | ST-TEN01-008-FE-01, ST-TEN01-008-FE-02, ST-TEN01-008-FE-03, ST-TEN01-008-FE-04, ST-TEN01-008-FE-05, ST-TEN01-008-FE-06, ST-TEN01-008-FE-07, ST-TEN01-008-FE-08, ST-TEN01-008-FE-09, ST-TEN01-008-FE-10, ST-TEN01-008-FE-11, ST-TEN01-008-FE-12, ST-TEN01-008-FE-13, ST-TEN01-008-FE-14, ST-TEN01-008-FE-15, ST-TEN01-008-FE-16 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `frontend/tests/e2e/tenant-dashboard.spec.ts`: dashboard journeys and UX per state (Playwright); TC-TEN01-008-{J01-J05} in `frontend/tests/e2e/tenant-dashboard.spec.test.ts` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-008-{E01-E05} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); TC-TEN01-008-{S01-S02} in `backend/tests/security/test_story_008_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN03-main in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN01-008-IN-01 (Slice F - Dashboard page, tiles and filter) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (12 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-008-FE-01 | supports the story | none of its own | `frontend/tokens/` | 6.0 Foundation (shared, thin) |
| ST-TEN01-008-FE-02 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/src/components/layout/TenantShell/TenantShell.tsx` | 6.0 Foundation (shared, thin) |
| ST-TEN01-008-FE-03 | supports the story | none of its own | `frontend/src/constants/addressMap.ts` | 6.0 Foundation (shared, thin) |
| ST-TEN01-008-FE-04 | supports the story | none of its own | `frontend/src/lib/istDay.ts` | 6.0 Foundation (shared, thin) |
| ST-TEN01-008-FE-05 | supports the story | none of its own | `frontend/src/app/(tenant)/dashboard/page.tsx` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-06 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05, AC-US-TEN01-008-06 | TC-TEN01-008-{J01-J05, E01-E05, S01} | `frontend/src/features/monitoring/components/DashboardRoute/DashboardRoute.tsx` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-07 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/src/features/monitoring/components/DashboardPage/DashboardPage.tsx` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-08 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/src/features/monitoring/components/KpiTiles/KpiTiles.tsx` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-09 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05, AC-US-TEN01-008-07 | TC-TEN01-008-{J01-J05, E01-E05, S02} | `frontend/src/features/monitoring/components/PeriodGateFilter/PeriodGateFilter.tsx` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-10 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/src/features/monitoring/hooks/useDashboardKpis.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-11 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/src/features/monitoring/hooks/useDashboardFilter.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-12 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/src/features/monitoring/hooks/monitoring.keys.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-13 | supports the story | none of its own | `frontend/src/features/monitoring/services/telemetry.service.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-14 | supports the story | none of its own | `frontend/src/features/monitoring/schemas/telemetrySchema.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-15 | supports the story | none of its own | `frontend/src/features/monitoring/types/telemetry.types.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-FE-16 | supports the story | none of its own | `frontend/src/features/monitoring/utils/periodPresets.ts` | 6.6 Slice F - Dashboard page, tiles and filter |
| ST-TEN01-008-IN-01 | AC-US-TEN01-008-01, AC-US-TEN01-008-02, AC-US-TEN01-008-03, AC-US-TEN01-008-04, AC-US-TEN01-008-05 | TC-TEN01-008-{J01-J05, E01-E05} | `frontend/tests/e2e/tenant-dashboard.spec.ts` | 6.6 Slice F - Dashboard page, tiles and filter |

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
| 1 | ST-TEN01-008-FE-01: LLD says New (IA 02, ported once); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | ST-TEN01-008-FE-02: LLD says Reuse (shell of EPIC-LGN-01 or EPIC-TEN-02); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 3 | ST-TEN01-008-FE-03: LLD says Extend if present; the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 4 | DR-06 makes EPIC-TEN-01 the builder of `FilterBar`, but the LLD reserves no card for it (only `PeriodGateFilter`) | {blue}Reserve a FilterBar card in LLD v0.2; until then `PeriodGateFilter` carries the filter and EPIC-TEN-02 uses its own stand-in.{/blue} | Open |
| 5 | The accuracy link (`ROUTES.accuracy`) goes to EPIC-TEN-10 | {blue}Hide the link until the page exists (LLD section 8).{/blue} | Open |
| 6 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-05 (on ST-TEN01-008-FE-09). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 7 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 8 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
