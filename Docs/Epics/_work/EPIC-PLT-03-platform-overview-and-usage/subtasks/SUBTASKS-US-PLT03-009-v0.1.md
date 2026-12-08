# Sub-tasks US-PLT03-009 Platform administrator reads the usage report for a period and tenant

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-009 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-009 Platform administrator reads the usage report for a period and tenant (FE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator or View-only Support user, I want to choose a period and a tenant and read the checks of each tenant split by outcome, so that I can review usage at month end. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-009; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT03-01 |
| Sub-tasks | 13 cards (009-FE-12, 009-FE-13, 009-FE-01, 009-FE-02, 009-FE-03, 009-FE-04, 009-FE-05, 009-FE-06, 009-FE-07, 009-FE-08, 009-FE-09, 009-FE-10, 009-FE-11) |
| Security criteria | 2 of 10 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-07-platform-usage-report.html` states main.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-009-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-009-01 | AC-PLT-07-01 | Given the report, when it opens, then it shows this month's figures for all tenants, and offers the period (this month, earlier months, chosen dates) and the tenant (all, or one). | `TC-PLT03-009-J01` | `TC-PLT03-009-E01` | - | `ST-PLT03-009-FE-03` |
| AC-US-PLT03-009-02 | AC-PLT-07-02 | Given a period and a tenant, when they are chosen, then the table shows, for each tenant, the checks made in that period and a total row for all tenants. | `TC-PLT03-009-J02` | `TC-PLT03-009-E02` | - | `ST-PLT03-009-FE-03` |
| AC-US-PLT03-009-03 | AC-PLT-07-03 | {blue}Given the table, when it is read, then each tenant shows separately the checks that matched, did not match, were refused by the quality or presence checks, and were stopped as spoof attempts, and for each tenant the four figures add up to its checks.{/blue} | `TC-PLT03-009-J03` | `TC-PLT03-009-E03` | - | `ST-PLT03-009-FE-03` |
| AC-US-PLT03-009-04 | AC-PLT-07-04 | {blue}Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column.{/blue} | `TC-PLT03-009-J04` | `TC-PLT03-009-E04` | - | `ST-PLT03-009-FE-06` |
| AC-US-PLT03-009-05 | AC-PLT-07-05 | Given the explanation box, when it is read, then it states how checks are counted and that invoicing happens outside the product. | `TC-PLT03-009-J05` | `TC-PLT03-009-E05` | - | `ST-PLT03-009-FE-06` |
| AC-US-PLT03-009-06 | AC-PLT-07-09 | {blue}Given a Suspended tenant with no checks, when the report is read, then it is listed with zeros; an Offboarded tenant is listed for the periods in which it made checks while its usage record is kept.{/blue} | `TC-PLT03-009-J06` | `TC-PLT03-009-E06` | - | `ST-PLT03-009-FE-02`, `ST-PLT03-009-FE-04`, `ST-PLT03-009-FE-05` |
| AC-US-PLT03-009-07 | AC-PLT-07-10 | {blue}Given a View-only Support user, when they open the report, then they can read it (decision P-D7); whether they may export is not stated.{/blue} | `TC-PLT03-009-J07` | `TC-PLT03-009-E07` | - | `ST-PLT03-009-FE-03` |
| AC-US-PLT03-009-08 | AC-PLT-07-11 | Given the report, when it is read, then it offers no invoice, price or payment action (FR-004.2). | `TC-PLT03-009-J08` | `TC-PLT03-009-E08` | - | `ST-PLT03-009-FE-03` |
| AC-US-PLT03-009-09 | AC-SEC-PLT-07-02 | Given a period or tenant filter with a wrong value, when the server refuses it, then the page shows the standard error naming the field and the table is not changed. | - | - | `TC-PLT03-009-S01` | `ST-PLT03-009-FE-04` |
| AC-US-PLT03-009-10 | AC-SEC-PLT-07-08 | Given any failure of the report, when the server answers, then the page shows the standard failure message and no stack, query or path. | - | - | `TC-PLT03-009-S02` | `ST-PLT03-009-FE-03` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/platform-usage-page-009.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-07.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT03-009-FE-03`): `UX-PLT-07-main`.

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-001-BE-01` | `backend/libs/common/services/clock_service.py` (ClockService) | `ST-PLT03-009-FE-11`, `ST-PLT03-009-FE-13` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse EmptyState (EPIC-TEN-01, DR-06)
- Reuse FilterBar (EPIC-TEN-01, DR-06) if its props fit; otherwise a plain form row
- Reuse PlatformShell (this epic, ST-PLT03-006-FE-02)
- Reuse SafeText (EPIC-SEC-01, DR-06)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-009-FE-03` | every test case of this story as a placeholder: J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, J06, E06, J07, E07, J08, E08, S01, S02 | tests only (`frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.tsx` and the files of section 2) |
| 1 | `ST-PLT03-009-FE-12` | supporting test beside the file | addressMap.ts: ROUTES.overview, ROUTES.platformUsage |
| 2 | `ST-PLT03-009-FE-13` | supporting test beside the file | istDay.ts: istDay, istMonthStart |
| 3 | `ST-PLT03-009-FE-11` | supporting test beside the file | periodOptions.ts: buildPeriodOptions |
| 4 | `ST-PLT03-009-FE-09` | supporting test beside the file | usageSchema.ts: usageFilterSchema (zod) |
| 5 | `ST-PLT03-009-FE-10` | supporting test beside the file | usage.types.ts: PlatformUsageReport, UsageRow |
| 6 | `ST-PLT03-009-FE-08` | supporting test beside the file | usage.service.ts: getPlatformUsage, downloadPlatformUsageCsv |
| 7 | `ST-PLT03-009-FE-07` | supporting test beside the file | usePlatformUsage.ts: usePlatformUsage |
| 8 | `ST-PLT03-009-FE-04` | J06, E06, S01 | UsageFilter.tsx: UsageFilter |
| 9 | `ST-PLT03-009-FE-05` | J06, E06 | UsageTable.tsx: UsageTable |
| 10 | `ST-PLT03-009-FE-06` | J04, E04, J05, E05 | HowCountedBox.tsx: HowCountedBox |
| 11 | `ST-PLT03-009-FE-02` | J06, E06 | PlatformUsageRoute.tsx: PlatformUsageRoute |
| 12 | `ST-PLT03-009-FE-01` | supporting test beside the file | page.tsx: page (thin) |
| 13 | `ST-PLT03-009-FE-03` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-009-FE-03`. The card order below is the LLD order.

### ST-PLT03-009-FE-12 ROUTES

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/constants/addressMap.ts` - Extend (file first created by EPIC-LGN-01). LLD says Extend if present; the foundation creates the file; the register wins (DR-06) |
| Classes and methods | ROUTES.overview, ROUTES.platformUsage |
| What to do | 1. Add `ROUTES.overview` and `ROUTES.platformUsage` to `addressMap.ts` (rule F18: one place for addresses). The file itself comes from EPIC-LGN-01 (DR-06).<br>2. Use the route paths of the structure document: overview and `usage/platformusage`. No address is written inside a component. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/constants/addressMap.test.tsx`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-009-FE-12); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: constants); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-13 istDay

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/lib/istDay.ts` - New (not in the skeleton) |
| Classes and methods | istDay, istMonthStart |
| What to do | 1. Write `istDay, istMonthStart` in `istDay.ts`. Same IST rule as ClockService; a shared test case file keeps them equal.<br>2. Pure functions; shared test cases keep it equal to the back-end rule. |
| Depends on | `ST-PLT03-001-BE-01` |
| Test first | Supporting test with no TC id of its own: `frontend/src/lib/istDay.test.ts`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-009-FE-13); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: util); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `istDay.ts` (front end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-01 page route platformusage

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/app/(platform)/usage/platformusage/page.tsx` - New (not in the skeleton) |
| Classes and methods | page (thin) |
| What to do | 1. Create the route file `page.tsx`: thin, it only renders the page component of this story. Renders PlatformUsageRoute.<br>2. No data call and no logic here. |
| Depends on | `ST-PLT03-009-FE-02`; `ST-PLT03-009-FE-03` |
| Test first | Supporting test with no TC id of its own: `frontend/src/app/(platform)/usage/platformusage/page.test.tsx`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-01); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: app page); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-02 PlatformUsageRoute

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/src/features/usage/components/PlatformUsageRoute/PlatformUsageRoute.tsx` - New (not in the skeleton) |
| Classes and methods | PlatformUsageRoute |
| What to do | 1. Build `PlatformUsageRoute` in `PlatformUsageRoute.tsx`: it reads the address query values (rule F3) and renders the page with them. Reads from, to, tenant from the address (F3) and renders the page. |
| Depends on | `ST-PLT03-009-FE-13`; `ST-PLT03-009-FE-04`; `ST-PLT03-009-FE-05`; `ST-PLT03-009-FE-06`; `ST-PLT03-009-FE-07`; `ST-PLT03-009-FE-08`; `ST-PLT03-009-FE-09`; `ST-PLT03-009-FE-10`; `ST-PLT03-009-FE-11` |
| Test first | `TC-PLT03-009-J06`, `TC-PLT03-009-E06` (write first from the pack; they fail before the code). Test file: `frontend/src/features/usage/components/PlatformUsageRoute/PlatformUsageRoute.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-02); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: route); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | the tests J06, E06 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-03 PlatformUsagePage

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.tsx` - New (not in the skeleton) |
| Classes and methods | PlatformUsagePage |
| What to do | 1. Build `PlatformUsagePage` in `PlatformUsagePage.tsx`. Main and error state; picks the empty state from the reply.<br>2. The page decides nothing: it draws what the hook returns and picks the state (main, empty, error) from the reply.<br>3. A 401 sends the user to sign-in; any other failure shows the standard message and no figures. |
| Depends on | `ST-PLT03-009-FE-13`; `ST-PLT03-009-FE-04`; `ST-PLT03-009-FE-05`; `ST-PLT03-009-FE-06`; `ST-PLT03-009-FE-07`; `ST-PLT03-009-FE-08`; `ST-PLT03-009-FE-09`; `ST-PLT03-009-FE-10`; `ST-PLT03-009-FE-11`; Reuse PlatformShell (this epic, ST-PLT03-006-FE-02); Reuse EmptyState (EPIC-TEN-01, DR-06) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-009-J01`, `TC-PLT03-009-J02`, `TC-PLT03-009-J03`, `TC-PLT03-009-J04`, `TC-PLT03-009-J05`, `TC-PLT03-009-J06`, `TC-PLT03-009-J07`, `TC-PLT03-009-J08` in `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.test.tsx`; E: `TC-PLT03-009-E01`, `TC-PLT03-009-E02`, `TC-PLT03-009-E03`, `TC-PLT03-009-E04`, `TC-PLT03-009-E05`, `TC-PLT03-009-E06`, `TC-PLT03-009-E07`, `TC-PLT03-009-E08` in `frontend/tests/e2e/platform-usage-page-009.spec.ts`; S: `TC-PLT03-009-S01`, `TC-PLT03-009-S02` in `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-07-main` in `frontend/tests/ux/plt-07.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-03); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-07-02 · tested here (built in ST-PLT03-003-BE-06): Wrong date, start after end, tenant not on the list, quote characters: refused naming the field; no query altered; A05 · AC-SEC-PLT-07-08 · tested here (built in ST-PLT03-003-BE-12): Any failure answers with the standard failure body: no stack, query or path |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: page); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | the tests J01, E01, J02, E02, J03, E03, J04, E04, J05, E05 ... pass; the security test `TC-PLT03-009-S01` of `AC-SEC-PLT-07-02` passes, and `@owasp A03 AC-SEC-PLT-07-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT03-009-S02` of `AC-SEC-PLT-07-08` passes, and `@owasp A05 AC-SEC-PLT-07-08` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-04 UsageFilter

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/usage/components/UsageFilter/UsageFilter.tsx` - New (not in the skeleton) |
| Classes and methods | UsageFilter |
| What to do | 1. Build `UsageFilter` in `UsageFilter.tsx`. Period list (this month, earlier months, Choose dates) and tenant list.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `UsageFilter.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-009-FE-07`; `ST-PLT03-009-FE-10`; Reuse FilterBar (EPIC-TEN-01, DR-06) if its props fit; otherwise a plain form row |
| Test first | `TC-PLT03-009-J06`, `TC-PLT03-009-E06`, `TC-PLT03-009-S01` (write first from the pack; they fail before the code). Test file: `frontend/src/features/usage/components/UsageFilter/UsageFilter.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-04); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. Draws: Period list and tenant list (state main, no-data-for-period). UX test ids: `UX-PLT-07-main` (spec owned by `ST-PLT03-009-FE-03`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J06, E06, S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Date rule: uses the shared day helper `istDay.ts` (front end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-05 UsageTable

| Row | Detail |
|---|---|
| Relative size | Medium (several states) |
| Files | `frontend/src/features/usage/components/UsageTable/UsageTable.tsx` - New (not in the skeleton) |
| Classes and methods | UsageTable |
| What to do | 1. Build `UsageTable` in `UsageTable.tsx`. Seven columns and the All tenants total row; tenant text as plain text.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `UsageTable.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-009-FE-07`; `ST-PLT03-009-FE-10`; Reuse SafeText (EPIC-SEC-01, DR-06) |
| Test first | `TC-PLT03-009-J06`, `TC-PLT03-009-E06` (write first from the pack; they fail before the code). Test file: `frontend/src/features/usage/components/UsageTable/UsageTable.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-05); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. Draws: Table: Tenant, Checks, Matched, Not matched, Refused, Spoof, Photos received, total row (state main). UX test ids: `UX-PLT-07-main` (spec owned by `ST-PLT03-009-FE-03`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J06, E06 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-06 HowCountedBox

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/usage/components/HowCountedBox/HowCountedBox.tsx` - New (not in the skeleton) |
| Classes and methods | HowCountedBox |
| What to do | 1. Build `HowCountedBox` in `HowCountedBox.tsx`. The P-D6 and P-D9 box; says invoicing is outside the product.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `HowCountedBox.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-009-FE-07`; `ST-PLT03-009-FE-10` |
| Test first | `TC-PLT03-009-J04`, `TC-PLT03-009-E04`, `TC-PLT03-009-J05`, `TC-PLT03-009-E05` (write first from the pack; they fail before the code). Test file: `frontend/src/features/usage/components/HowCountedBox/HowCountedBox.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-06); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. Draws: How checks are counted (P-D6, P-D9) box (state main). UX test ids: `UX-PLT-07-main` (spec owned by `ST-PLT03-009-FE-03`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J04, E04, J05, E05 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-07 usePlatformUsage

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/usage/hooks/usePlatformUsage.ts` - New (not in the skeleton) |
| Classes and methods | usePlatformUsage |
| What to do | 1. Write `usePlatformUsage` in `usePlatformUsage.ts` on TanStack Query (rule F8). <br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | `ST-PLT03-009-FE-08`; `ST-PLT03-009-FE-10` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/usage/hooks/usePlatformUsage.test.ts`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-07); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: hook); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT03-009-J03`, `TC-PLT03-009-E03`, `TC-PLT03-009-J07`, `TC-PLT03-009-E07`, `TC-PLT03-009-S01`, `TC-PLT03-009-S02`; Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-08 getPlatformUsage

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/usage/services/usage.service.ts` - New (not in the skeleton) |
| Classes and methods | getPlatformUsage, downloadPlatformUsageCsv |
| What to do | 1. Write `getPlatformUsage` in `usage.service.ts`. Only file that calls the api-client for usage (F8).<br>2. The only file of the feature that calls the shared `ApiClient` (EPIC-LGN-01); one function per route. |
| Depends on | `ST-PLT03-009-FE-10`; Reuse ApiClient (EPIC-LGN-01, DR-06) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/usage/services/usage.service.test.ts`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-08); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: fe service); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT03-009-J03`, `TC-PLT03-009-E03`, `TC-PLT03-009-J07`, `TC-PLT03-009-E07`, `TC-PLT03-009-S01`, `TC-PLT03-009-S02`; Late call: a reply that arrives after sign-out or after the dialog closed is dropped, and the page is not updated; one Vitest case; Not applicable here: rollback, date rule, identifiers in the path, credential question (no such call or shape in this file) |

### ST-PLT03-009-FE-09 usageFilterSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/usage/schemas/usageSchema.ts` - New (not in the skeleton) |
| Classes and methods | usageFilterSchema (zod) |
| What to do | 1. Write `usageFilterSchema` (zod) in `usageSchema.ts`. Comfort check only; the server decides.<br>2. A comfort check only; the server decides. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/usage/schemas/usageSchema.test.ts`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-09); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: fe schema); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-10 PlatformUsageReport

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/usage/types/usage.types.ts` - New (not in the skeleton) |
| Classes and methods | PlatformUsageReport, UsageRow |
| What to do | 1. Write the types `PlatformUsageReport, UsageRow` in `usage.types.ts` to match the contract reply.  |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/usage/types/usage.types.test.ts`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-10); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: types); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-009-FE-11 buildPeriodOptions

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/usage/utils/periodOptions.ts` - New (not in the skeleton) |
| Classes and methods | buildPeriodOptions |
| What to do | 1. Write `buildPeriodOptions` in `periodOptions.ts`. Uses src/lib/istDay.ts (new, front-end twin of ClockService).<br>2. Pure functions; shared test cases keep it equal to the back-end rule. |
| Depends on | `ST-PLT03-001-BE-01`; `ST-PLT03-009-FE-13` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/usage/utils/periodOptions.test.ts`; it carries story US-PLT03-009 and the criteria of the cards that use it. The card is covered by `ST-PLT03-009-FE-03`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-009-FE-11); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: util); the states it serves are main. UX test ids: `UX-PLT-07-main`, owned by `ST-PLT03-009-FE-03`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `istDay.ts` (front end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-009-FE-12` | - | supporting | `frontend/src/constants/addressMap.ts` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-009-FE-13` | - | supporting | `frontend/src/lib/istDay.ts` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-009-FE-01` | - | supporting | `frontend/src/app/(platform)/usage/platformusage/page.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-02` | AC-US-PLT03-009-06 | J06, E06 | `frontend/src/features/usage/components/PlatformUsageRoute/PlatformUsageRoute.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-03` | AC-US-PLT03-009-01, AC-US-PLT03-009-02, AC-US-PLT03-009-03, AC-US-PLT03-009-04, AC-US-PLT03-009-05, AC-US-PLT03-009-06, AC-US-PLT03-009-07, AC-US-PLT03-009-08 ... | J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, J06, E06, J07, E07, J08, E08, S01, S02 | `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-04` | AC-US-PLT03-009-06, AC-US-PLT03-009-09 | J06, E06, S01 | `frontend/src/features/usage/components/UsageFilter/UsageFilter.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-05` | AC-US-PLT03-009-06 | J06, E06 | `frontend/src/features/usage/components/UsageTable/UsageTable.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-06` | AC-US-PLT03-009-04, AC-US-PLT03-009-05 | J04, E04, J05, E05 | `frontend/src/features/usage/components/HowCountedBox/HowCountedBox.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-07` | - | supporting | `frontend/src/features/usage/hooks/usePlatformUsage.ts` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-08` | - | supporting | `frontend/src/features/usage/services/usage.service.ts` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-09` | - | supporting | `frontend/src/features/usage/schemas/usageSchema.ts` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-10` | - | supporting | `frontend/src/features/usage/types/usage.types.ts` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-009-FE-11` | - | supporting | `frontend/src/features/usage/utils/periodOptions.ts` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |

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
| 1 | `ST-PLT03-009-FE-12`: LLD says Extend if present; the foundation creates the file; the register (DR-06) says EPIC-LGN-01 builds the address map first; this card only adds `ROUTES.overview` and `ROUTES.platformUsage`. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | TBD-PLT03-01: Outcome names and one call per processed check, inside the check transaction (from EPIC-API-02, 03, 04). | {blue}Stand-in until it exists: Stand-in recorder in tests; provisional mapping table; counts start when the pipeline calls the port{/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
