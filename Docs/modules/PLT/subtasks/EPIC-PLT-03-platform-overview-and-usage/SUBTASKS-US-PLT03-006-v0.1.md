# Sub-tasks US-PLT03-006 Platform administrator reads the platform overview

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-006 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-006 Platform administrator reads the platform overview (FE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want a landing page that shows tenants by status, the checks this month, the busiest tenants and the tenants close to their allowance, so that I see how the platform stands without opening each tenant. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-006; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT03-03 |
| Sub-tasks | 12 cards (006-FE-01, 006-FE-02, 006-FE-03, 006-FE-04, 006-FE-05, 006-FE-06, 006-FE-07, 006-FE-08, 006-FE-09, 006-FE-10, 006-FE-11, 006-FE-12) |
| Security criteria | 1 of 6 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-02-platform-overview.html` states main.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-006-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-006-01 | AC-PLT-02-01 | Given a signed-in platform administrator, when the overview opens, then it shows the number of Active, Suspended and Offboarded tenants, and the total checks this month for all tenants. | `TC-PLT03-006-J01` | `TC-PLT03-006-E01` | - | `ST-PLT03-006-FE-07` |
| AC-US-PLT03-006-02 | AC-PLT-02-02 | Given tenants have made checks this month, when the overview opens, then it lists the busiest tenants with their checks and their share of the total, and a check of several photos is counted once. | `TC-PLT03-006-J02` | `TC-PLT03-006-E02` | - | `ST-PLT03-006-FE-07`, `ST-PLT03-006-FE-08` |
| AC-US-PLT03-006-03 | AC-PLT-02-03 | Given a tenant that has used 80% or more of its monthly allowance, when the overview opens, then it appears under Close to their allowance with used and allowance, the percentage and a Limits link. | `TC-PLT03-006-J03` | `TC-PLT03-006-E03` | - | `ST-PLT03-006-FE-07`, `ST-PLT03-006-FE-09` |
| AC-US-PLT03-006-04 | AC-PLT-02-04 | Given the busiest-tenants block, when the administrator chooses Usage report, then the usage report opens. | `TC-PLT03-006-J04` | `TC-PLT03-006-E04` | - | `ST-PLT03-006-FE-08` |
| AC-US-PLT03-006-05 | AC-PLT-02-08 | {blue}Given the overview, when the busiest-tenant block is read, then it shows the three busiest tenants; the number of tenants listed is not stated.{/blue} | `TC-PLT03-006-J05` | `TC-PLT03-006-E05` | - | `ST-PLT03-006-FE-07`, `ST-PLT03-006-FE-08` |
| AC-US-PLT03-006-06 | AC-SEC-PLT-02-04 | Given a tenant name or code with markup or script text, when it is shown on the overview, then it is shown as text and does not run. | - | - | `TC-PLT03-006-S01` | `ST-PLT03-006-FE-08` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/platform-overview-page-006.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/tenants/components/BusiestTenantsCard/BusiestTenantsCard.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-02.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT03-006-FE-06`): `UX-PLT-02-main`.

## 3. What must exist first

No sub-task of another story is needed first.

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse PlatformShell (this epic, ST-PLT03-006-FE-02)
- Reuse SafeText (EPIC-SEC-01, DR-06)
- Reuse console output rule (EPIC-SEC-01)
- Reuse the ported tokens and base styles (EPIC-LGN-01, DR-06)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-006-FE-06` | every test case of this story as a placeholder: J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, S01 | tests only (`frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.tsx` and the files of section 2) |
| 1 | `ST-PLT03-006-FE-01` | supporting test beside the file | style sheet port: design tokens, base styles |
| 2 | `ST-PLT03-006-FE-02` | supporting test beside the file | PlatformShell.tsx: PlatformShell, SideMenu, TopBar |
| 3 | `ST-PLT03-006-FE-03` | supporting test beside the file | MeterBar.tsx: MeterBar |
| 4 | `ST-PLT03-006-FE-04` | supporting test beside the file | Pill.tsx: Pill (status pill) |
| 5 | `ST-PLT03-006-FE-12` | supporting test beside the file | overview.types.ts: PlatformOverview, BusiestTenant, NearAllowanceTenant |
| 6 | `ST-PLT03-006-FE-11` | supporting test beside the file | overview.service.ts: getPlatformOverview |
| 7 | `ST-PLT03-006-FE-10` | supporting test beside the file | usePlatformOverview.ts: usePlatformOverview |
| 8 | `ST-PLT03-006-FE-07` | J01, E01, J02, E02, J03, E03, J05, E05 | OverviewTiles.tsx: OverviewTiles |
| 9 | `ST-PLT03-006-FE-08` | J02, E02, J04, E04, J05, E05, S01 | BusiestTenantsCard.tsx: BusiestTenantsCard |
| 10 | `ST-PLT03-006-FE-09` | J03, E03 | NearAllowanceCard.tsx: NearAllowanceCard |
| 11 | `ST-PLT03-006-FE-05` | supporting test beside the file | page.tsx: page (thin) |
| 12 | `ST-PLT03-006-FE-06` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-006-FE-06`. The card order below is the LLD order.

### ST-PLT03-006-FE-01 HF style sheet port (tokens and base styles)

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css)` - Reuse (ported once by EPIC-LGN-01). LLD says New (shared by IA 01, ported once here); the register wins (DR-06) |
| Classes and methods | design tokens, base styles |
| What to do | 1. Do not port the style sheets again. Use the tokens and base styles that EPIC-LGN-01 ported from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets` (DR-06).<br>2. Check that every token the overview and report screens use exists (colours of the Active, Suspended and Offboarded pills, the meter bar, spacing). If one is missing, ask EPIC-LGN-01 to add it; do not add a private copy.<br>3. Tailwind tokens, no `.module.css` (rule F11). |
| Depends on | Reuse the ported tokens and base styles (EPIC-LGN-01, DR-06) |
| Test first | Supporting test with no TC id of its own: `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.test.tsx`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-006-FE-01); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`: the frame and style sheet of every state (main); not drawn by this card. UX ids: `UX-PLT-02-main`, proved by `ST-PLT03-006-FE-06`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-02 PlatformShell

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/components/layout/PlatformShell/PlatformShell.tsx` - New (built in this epic). LLD says Reuse (shell of EPIC-LGN-01 or EPIC-PLT-01); the register wins (DR-06) |
| Classes and methods | PlatformShell, SideMenu, TopBar |
| What to do | 1. Build `PlatformShell` in `PlatformShell.tsx` with `SideMenu` and `TopBar`: side menu, top bar and breadcrumb as drawn in the HF frame of PLT-02.<br>2. It takes the page as children and the menu entries for the platform roles; it holds no page logic and makes no data call.<br>3. The menu shows only entries the role may use (View-only Support sees the read entries); the server still decides.<br>4. This card is the first user of the ported tokens (ST-PLT03-006-FE-01). EPIC-PLT-04 (PLT-08) and EPIC-PLT-01 reuse it; keep the props small and stable. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/components/layout/PlatformShell/PlatformShell.test.tsx`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-006-FE-02); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`: the frame and style sheet of every state (main); not drawn by this card. UX ids: `UX-PLT-02-main`, proved by `ST-PLT03-006-FE-06`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-03 MeterBar

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/components/ui/MeterBar/MeterBar.tsx` - New (not in the skeleton) |
| Classes and methods | MeterBar |
| What to do | 1. Build `MeterBar` in `MeterBar.tsx`. Bar with a percentage, used for share and used-of-allowance.<br>2. Presentational only: props in, markup out. Text from the server is drawn through `SafeText` (EPIC-SEC-01). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/components/ui/MeterBar/MeterBar.test.tsx`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-006-FE-03); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: Checks this month: busiest tenants with share bar and P-D6 note (state main); Close to their allowance with Limits button (state main). UX test ids: `UX-PLT-02-main` (spec owned by `ST-PLT03-006-FE-06`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-04 Pill

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/components/ui/Pill/Pill.tsx` - New (not in the skeleton) |
| Classes and methods | Pill (status pill) |
| What to do | 1. Build `Pill` in `Pill.tsx`. Active, Suspended, Offboarded labels.<br>2. Presentational only: props in, markup out. Text from the server is drawn through `SafeText` (EPIC-SEC-01). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/components/ui/Pill/Pill.test.tsx`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-006-FE-04); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: Four tiles: Active, Suspended, Offboarded, Checks this month (state main, no-tenants-yet (all 0)). UX test ids: `UX-PLT-02-main` (spec owned by `ST-PLT03-006-FE-06`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-05 page route overview

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/app/(platform)/overview/page.tsx` - New (not in the skeleton) |
| Classes and methods | page (thin) |
| What to do | 1. Create the route file `page.tsx`: thin, it only renders the page component of this story. Renders PlatformOverviewPage. No URL parameter, so no Route wrapper (F3).<br>2. No data call and no logic here. |
| Depends on | `ST-PLT03-006-FE-06` |
| Test first | Supporting test with no TC id of its own: `frontend/src/app/(platform)/overview/page.test.tsx`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-05); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. This card draws no block itself (supporting file: app page); the states it serves are main. UX test ids: `UX-PLT-02-main`, owned by `ST-PLT03-006-FE-06`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-06 PlatformOverviewPage

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.tsx` - New (not in the skeleton) |
| Classes and methods | PlatformOverviewPage |
| What to do | 1. Build `PlatformOverviewPage` in `PlatformOverviewPage.tsx`. Plus PlatformOverviewPage.test.tsx and index.ts. Chooses main, empty or error state from the reply.<br>2. The page decides nothing: it draws what the hook returns and picks the state (main, empty, error) from the reply.<br>3. A 401 sends the user to sign-in; any other failure shows the standard message and no figures. |
| Depends on | `ST-PLT03-006-FE-07`; `ST-PLT03-006-FE-08`; `ST-PLT03-006-FE-09`; `ST-PLT03-006-FE-10`; `ST-PLT03-006-FE-11`; `ST-PLT03-006-FE-12`; Reuse PlatformShell (this epic, ST-PLT03-006-FE-02) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-006-J01`, `TC-PLT03-006-J02`, `TC-PLT03-006-J03`, `TC-PLT03-006-J04`, `TC-PLT03-006-J05` in `frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.test.tsx`; E: `TC-PLT03-006-E01`, `TC-PLT03-006-E02`, `TC-PLT03-006-E03`, `TC-PLT03-006-E04`, `TC-PLT03-006-E05` in `frontend/tests/e2e/platform-overview-page-006.spec.ts`; S: `TC-PLT03-006-S01` in `frontend/src/features/tenants/components/BusiestTenantsCard/BusiestTenantsCard.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-02-main` in `frontend/tests/ux/plt-02.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-06); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: Title and subtitle (state main); Usage report button (state main). UX test ids: `UX-PLT-02-main` (spec owned by `ST-PLT03-006-FE-06`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02, J03, E03, J04, E04, J05, E05 ... pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-07 OverviewTiles

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/tenants/components/OverviewTiles/OverviewTiles.tsx` - New (not in the skeleton) |
| Classes and methods | OverviewTiles |
| What to do | 1. Build `OverviewTiles` in `OverviewTiles.tsx`. Four tiles; each opens the tenant list or the usage report.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `OverviewTiles.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-006-FE-03`; `ST-PLT03-006-FE-04`; `ST-PLT03-006-FE-10`; `ST-PLT03-006-FE-12` |
| Test first | `TC-PLT03-006-J01`, `TC-PLT03-006-E01`, `TC-PLT03-006-J02`, `TC-PLT03-006-E02`, `TC-PLT03-006-J03`, `TC-PLT03-006-E03`, `TC-PLT03-006-J05`, `TC-PLT03-006-E05` (write first from the pack; they fail before the code). Test file: `frontend/src/features/tenants/components/OverviewTiles/OverviewTiles.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-07); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: Four tiles: Active, Suspended, Offboarded, Checks this month (state main, no-tenants-yet (all 0)). UX test ids: `UX-PLT-02-main` (spec owned by `ST-PLT03-006-FE-06`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02, J03, E03, J05, E05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-08 BusiestTenantsCard

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/tenants/components/BusiestTenantsCard/BusiestTenantsCard.tsx` - New (not in the skeleton) |
| Classes and methods | BusiestTenantsCard |
| What to do | 1. Build `BusiestTenantsCard` in `BusiestTenantsCard.tsx`. Tenant, Checks, Share bar; note on P-D6.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `BusiestTenantsCard.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-006-FE-03`; `ST-PLT03-006-FE-04`; `ST-PLT03-006-FE-10`; `ST-PLT03-006-FE-12`; Reuse console output rule (EPIC-SEC-01); Reuse SafeText (EPIC-SEC-01, DR-06) |
| Test first | `TC-PLT03-006-J02`, `TC-PLT03-006-E02`, `TC-PLT03-006-J04`, `TC-PLT03-006-E04`, `TC-PLT03-006-J05`, `TC-PLT03-006-E05`, `TC-PLT03-006-S01` (write first from the pack; they fail before the code). Test file: `frontend/src/features/tenants/components/BusiestTenantsCard/BusiestTenantsCard.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-08); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-02-04 · Tenant name or code with markup is shown as text on the overview (also NearAllowanceCard.render) |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: Checks this month: busiest tenants with share bar and P-D6 note (state main). UX test ids: `UX-PLT-02-main` (spec owned by `ST-PLT03-006-FE-06`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J02, E02, J04, E04, J05, E05, S01 pass; the security test `TC-PLT03-006-S01` of `AC-SEC-PLT-02-04` passes, and `@owasp A03 AC-SEC-PLT-02-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-09 NearAllowanceCard

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/tenants/components/NearAllowanceCard/NearAllowanceCard.tsx` - New (not in the skeleton) |
| Classes and methods | NearAllowanceCard |
| What to do | 1. Build `NearAllowanceCard` in `NearAllowanceCard.tsx`. Used of allowance, bar, Limits button (link to EPIC-PLT-02).<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `NearAllowanceCard.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-006-FE-03`; `ST-PLT03-006-FE-04`; `ST-PLT03-006-FE-10`; `ST-PLT03-006-FE-12`; Reuse SafeText (EPIC-SEC-01, DR-06) |
| Test first | `TC-PLT03-006-J03`, `TC-PLT03-006-E03` (write first from the pack; they fail before the code). Test file: `frontend/src/features/tenants/components/NearAllowanceCard/NearAllowanceCard.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-09); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: Close to their allowance with Limits button (state main). UX test ids: `UX-PLT-02-main` (spec owned by `ST-PLT03-006-FE-06`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J03, E03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-10 usePlatformOverview

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/tenants/hooks/usePlatformOverview.ts` - New (not in the skeleton) |
| Classes and methods | usePlatformOverview |
| What to do | 1. Write `usePlatformOverview` in `usePlatformOverview.ts` on TanStack Query (rule F8). TanStack Query (F8). Key file tenants.keys.ts is owned by EPIC-PLT-01; add one key.<br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | `ST-PLT03-006-FE-11`; `ST-PLT03-006-FE-12` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/tenants/hooks/usePlatformOverview.test.ts`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-10); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. This card draws no block itself (supporting file: hook); the states it serves are main. UX test ids: `UX-PLT-02-main`, owned by `ST-PLT03-006-FE-06`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT03-006-J03`, `TC-PLT03-006-E03`; Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-006-FE-11 getPlatformOverview

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/tenants/services/overview.service.ts` - New (not in the skeleton) |
| Classes and methods | getPlatformOverview |
| What to do | 1. Write `getPlatformOverview` in `overview.service.ts`. Calls the shared api-client.<br>2. The only file of the feature that calls the shared `ApiClient` (EPIC-LGN-01); one function per route. |
| Depends on | `ST-PLT03-006-FE-12`; Reuse ApiClient (EPIC-LGN-01, DR-06) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/tenants/services/overview.service.test.ts`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-11); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. This card draws no block itself (supporting file: fe service); the states it serves are main. UX test ids: `UX-PLT-02-main`, owned by `ST-PLT03-006-FE-06`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT03-006-J03`, `TC-PLT03-006-E03`; Late call: a reply that arrives after sign-out or after the dialog closed is dropped, and the page is not updated; one Vitest case; Not applicable here: rollback, date rule, identifiers in the path, credential question (no such call or shape in this file) |

### ST-PLT03-006-FE-12 PlatformOverview

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/tenants/types/overview.types.ts` - New (not in the skeleton) |
| Classes and methods | PlatformOverview, BusiestTenant, NearAllowanceTenant |
| What to do | 1. Write the types `PlatformOverview, BusiestTenant, NearAllowanceTenant` in `overview.types.ts` to match the contract reply.  |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/tenants/types/overview.types.test.ts`; it carries story US-PLT03-006 and the criteria of the cards that use it. The card is covered by `ST-PLT03-006-FE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-006-FE-12); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. This card draws no block itself (supporting file: types); the states it serves are main. UX test ids: `UX-PLT-02-main`, owned by `ST-PLT03-006-FE-06`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-006-FE-01` | - | supporting | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css)` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-006-FE-02` | - | supporting | `frontend/src/components/layout/PlatformShell/PlatformShell.tsx` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-006-FE-03` | - | supporting | `frontend/src/components/ui/MeterBar/MeterBar.tsx` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-006-FE-04` | - | supporting | `frontend/src/components/ui/Pill/Pill.tsx` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-006-FE-05` | - | supporting | `frontend/src/app/(platform)/overview/page.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-06` | AC-US-PLT03-006-01, AC-US-PLT03-006-02, AC-US-PLT03-006-03, AC-US-PLT03-006-04, AC-US-PLT03-006-05, AC-US-PLT03-006-06 | J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, S01 | `frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-07` | AC-US-PLT03-006-01, AC-US-PLT03-006-02, AC-US-PLT03-006-03, AC-US-PLT03-006-05 | J01, E01, J02, E02, J03, E03, J05, E05 | `frontend/src/features/tenants/components/OverviewTiles/OverviewTiles.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-08` | AC-US-PLT03-006-02, AC-US-PLT03-006-04, AC-US-PLT03-006-05, AC-US-PLT03-006-06 | J02, E02, J04, E04, J05, E05, S01 | `frontend/src/features/tenants/components/BusiestTenantsCard/BusiestTenantsCard.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-09` | AC-US-PLT03-006-03 | J03, E03 | `frontend/src/features/tenants/components/NearAllowanceCard/NearAllowanceCard.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-10` | - | supporting | `frontend/src/features/tenants/hooks/usePlatformOverview.ts` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-11` | - | supporting | `frontend/src/features/tenants/services/overview.service.ts` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |
| `ST-PLT03-006-FE-12` | - | supporting | `frontend/src/features/tenants/types/overview.types.ts` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `ST-PLT03-006-FE-01`: LLD says New (shared by IA 01, ported once here); the register (DR-06) says EPIC-LGN-01 builds the console base first: the ported `hf-tokens.css` and `hf-ui.css`, ApiClient, proxy.ts, ui kit and address map. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | `ST-PLT03-006-FE-02`: LLD says Reuse (shell of EPIC-LGN-01 or EPIC-PLT-01); the register (DR-06) says EPIC-PLT-03 builds `PlatformShell` (EPIC-PLT-04 and the other IA 01 epics reuse it). | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
