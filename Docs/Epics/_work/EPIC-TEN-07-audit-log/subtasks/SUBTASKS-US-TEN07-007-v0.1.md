# Sub-tasks US-TEN07-007 Audit Log Viewer: log table and paging

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-007 Audit Log Viewer: log table and paging (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 11 (`ST-TEN07-007-FE-01` to `ST-TEN07-007-FE-11`) |
| Acceptance criteria | 4 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-007-FE-09` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-007-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-007-AC01 | AC-TEN-14-01 | Given checks have been made, when the administrator opens the Audit Log Viewer ('What happened at each gate: one row per check.'), then each check is one row with Time, Key, Employee, Group, Outcome, Reason code, Score and Time taken, for example 05-Dec 09:41:07, fdk_8f2a, E-1001, Pune Plant - Gate 1, Verified, -, 0.91, 186 ms. | TC-TEN07-007-J01, TC-TEN07-007-E01 | `ST-TEN07-007-FE-04`, `ST-TEN07-007-FE-07`, `ST-TEN07-007-FE-08`, `ST-TEN07-007-FE-09`, `ST-TEN07-007-FE-10` |
| TEN07-007-AC02 | AC-TEN-14-08 | Given more rows than one page, when the list is shown, then it is paged (50 by default, at most 200) and the next page is read with the cursor. | TC-TEN07-007-J02, TC-TEN07-007-E02 | `ST-TEN07-007-FE-07`, `ST-TEN07-007-FE-08`, `ST-TEN07-007-FE-09`, `ST-TEN07-007-FE-10` |
| TEN07-007-AC03 | AC-TEN-14-14 | {blue}Given an employee whose data was deleted, when the rows are read, then the Employee cell shows the employee ID only, with 'deleted employee, ID only (T-D6)', and a check refused before an employee was identified shows a dash. | TC-TEN07-007-J03, TC-TEN07-007-E03 | `ST-TEN07-007-FE-10` |
| TEN07-007-AC04 | AC-SEC-TEN-14-08 | Given a row whose employee ID or reason text holds markup or script, when it is shown in the table, then it appears as text and does not run. | TC-TEN07-007-S01 | `ST-TEN07-007-FE-10` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-009-FE-01` (LogsEmptyState.tsx) | `ST-TEN07-007-FE-01`, `ST-TEN07-007-FE-09`, `ST-TEN07-007-FE-11` | `LogsEmptyState`: message, Clear filters |
| `ST-TEN07-013-FE-01` (ViewerBanner.tsx) | `ST-TEN07-007-FE-01`, `ST-TEN07-007-FE-09`, `ST-TEN07-007-FE-11` | `ViewerBanner.render` (shown for role 20002) |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `TenantShell` | EPIC-TEN-01 | `FE-09` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-007-FE-09` | all: E01, E02, E03, J01, J02, J03, S01 (red) | `AuditLogsPage`: `render` (states: loading, rows, no results, error) |
| 2 | `ST-TEN07-007-FE-01` | supporting test only | `page.tsx` renders `AuditLogsPage` (thin, rule F1) |
| 3 | `ST-TEN07-007-FE-02` | supporting test only | `ROUTES.monitoring.auditlogs` = `/monitoring/auditlogs` |
| 4 | `ST-TEN07-007-FE-03` | supporting test only | `toUtcIso(istLocal)`, `formatIst(utcIso)`, `todayRangeIst()` |
| 5 | `ST-TEN07-007-FE-04` | E01, J01 | `LogRow`, `LogPage`, `LogFilter`, `LogDetail` |
| 6 | `ST-TEN07-007-FE-05` | supporting test only | `OUTCOME_OPTIONS`, `PAGE_SIZE` (50), `DEFAULT_RETENTION_TEXT` |
| 7 | `ST-TEN07-007-FE-06` | supporting test only | `monitoringKeys.logs(filter)`, `monitoringKeys.logDetail(id)` |
| 8 | `ST-TEN07-007-FE-07` | E01, E02, J01, J02 | `listLogs(filter, cursor)`, `getLog(checkId)`, `exportLogs(filter)` |
| 9 | `ST-TEN07-007-FE-08` | E01, E02, J01, J02 | `useAuditLogs(filter)` (TanStack infinite query) |
| 10 | `ST-TEN07-007-FE-10` | E01, E02, E03, J01, J02, J03, S01 | `LogTable`: `render`, `onOpen(checkId)`; cells as text only |
| 11 | `ST-TEN07-007-FE-11` | supporting test only | exports `AuditLogsPage` (rule F7) |

## 5. The sub-tasks

### ST-TEN07-007-FE-01 page.tsx

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/app/(tenant)/monitoring/auditlogs/page.tsx` - New |
| Classes and methods | `page.tsx` renders `AuditLogsPage` (thin, rule F1) |
| What to do | 1. Read the role from the session store<br>2. show `ViewerBanner` for 20002<br>3. default filter = today 00:00 to 23:59 IST through `todayRangeIst`<br>4. `useAuditLogs(filter)`<br>5. loading shows a skeleton, error shows the message and Retry with no stale rows, empty shows `LogsEmptyState`, rows show `LogTable`<br>6. a call after the session ended is not sent (the client sends the user to sign-in) |
| Depends on | `ST-TEN07-007-FE-08`; `ST-TEN07-007-FE-10`; `ST-TEN07-009-FE-01`; `ST-TEN07-013-FE-01` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-007 and the card it supports. Closing card of the story: `ST-TEN07-007-FE-09` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `AuditLogsPage.render` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (route file); the screen it supports is proved by UX-TEN14-main |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-02 ROUTES.monitoring.auditlogs

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` - New or extend (shared file; folder holds `.gitkeep` only) |
| Classes and methods | `ROUTES.monitoring.auditlogs` = `/monitoring/auditlogs` |
| What to do | 1. Add the one route entry named in the class row to the address map; no other entry is changed (rule F18).<br>2. If the file does not exist yet, the first screen epic that needs it creates it. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-007 and the card it supports. Closing card of the story: `ST-TEN07-007-FE-09` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-02` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (address map entry); the screen it supports is proved by UX-TEN14-main |
| Decision register | DR-06: the address map is built first by EPIC-LGN-01 (LLD says New or extend, first epic that needs it); here the card only adds one entry. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-03 toUtcIso(istLocal)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/time.ts` - New or reuse (shared day helper, first epic to need it builds it) |
| Classes and methods | `toUtcIso(istLocal)`, `formatIst(utcIso)`, `todayRangeIst()` |
| What to do | 1. Add the helper functions named in the class row to the shared file; they are pure functions.<br>2. Times are stored in UTC and shown in IST; one place converts. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-007 and the card it supports. Closing card of the story: `ST-TEN07-007-FE-09` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-03` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (IST time helper; it formats the Time column); the screen it supports is proved by UX-TEN14-main |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-007-FE-04 LogRow

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/types/log.types.ts` - New |
| Classes and methods | `LogRow`, `LogPage`, `LogFilter`, `LogDetail` |
| What to do | 1. Write the TypeScript types named in the class row from the contract field tables. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01 in `frontend/tests/e2e/audit-log/log-table.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-04` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (types); the screen it supports is proved by UX-TEN14-main |
| Done when | the tests E01, J01 of story 007 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-05 OUTCOME_OPTIONS

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/constants/logs.constants.ts` - New |
| Classes and methods | `OUTCOME_OPTIONS`, `PAGE_SIZE` (50), `DEFAULT_RETENTION_TEXT` |
| What to do | 1. Write the constants named in the class row; no magic number stays in a component. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-007 and the card it supports. Closing card of the story: `ST-TEN07-007-FE-09` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-05` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (constants; PAGE_SIZE and OUTCOME_OPTIONS); the screen it supports is proved by UX-TEN14-main |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-06 monitoringKeys.logs(filter)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/monitoring.keys.ts` - New or extend (shared with the tenant dashboard) |
| Classes and methods | `monitoringKeys.logs(filter)`, `monitoringKeys.logDetail(id)` |
| What to do | 1. Add the query key helpers named in the class row; the file is shared, so extend it and keep existing keys. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-007 and the card it supports. Closing card of the story: `ST-TEN07-007-FE-09` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-06` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (query keys); the screen it supports is proved by UX-TEN14-main |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-07 listLogs(filter, cursor)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/services/logs.service.ts` - New |
| Classes and methods | `listLogs(filter, cursor)`, `getLog(checkId)`, `exportLogs(filter)` |
| What to do | 1. Write the service functions named in the class row; they call the shared HTTP client only (rule F8).<br>2. No component calls the client directly. |
| Depends on | `ST-TEN07-007-FE-04` |
| Test first | Write first: E01, E02 in `frontend/tests/e2e/audit-log/log-table.spec.ts`; J01, J02 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-07` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (service); the screen it supports is proved by UX-TEN14-main |
| Done when | the tests E01, E02, J01, J02 of story 007 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN07-007-S01 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-007-FE-08 useAuditLogs(filter)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useAuditLogs.ts` - New |
| Classes and methods | `useAuditLogs(filter)` (TanStack infinite query) |
| What to do | 1. Write the hook named in the class row on top of the service; it holds loading, error and data state. |
| Depends on | `ST-TEN07-007-FE-07`; `ST-TEN07-007-FE-06`; `ST-TEN07-007-FE-04` |
| Test first | Write first: E01, E02 in `frontend/tests/e2e/audit-log/log-table.spec.ts`; J01, J02 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-007-FE-08` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (hook); the screen it supports is proved by UX-TEN14-main |
| Done when | the tests E01, E02, J01, J02 of story 007 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-09 AuditLogsPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/AuditLogsPage/AuditLogsPage.tsx` - New |
| Classes and methods | `AuditLogsPage`: `render` (states: loading, rows, no results, error) |
| What to do | 1. Read the role from the session store<br>2. show `ViewerBanner` for 20002<br>3. default filter = today 00:00 to 23:59 IST through `todayRangeIst`<br>4. `useAuditLogs(filter)`<br>5. loading shows a skeleton, error shows the message and Retry with no stale rows, empty shows `LogsEmptyState`, rows show `LogTable`<br>6. a call after the session ended is not sent (the client sends the user to sign-in) |
| Depends on | `ST-TEN07-007-FE-08`; `ST-TEN07-007-FE-10`; `ST-TEN07-009-FE-01`; `ST-TEN07-013-FE-01`; `ST-TEN07-007-FE-04`; `ST-TEN07-007-FE-05`; Reuse TenantShell (EPIC-TEN-01) |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, E03, J01, J02, J03, S01. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/log-table.spec.ts`. S in `frontend/tests/e2e/audit-log/security.spec.ts`. C in `frontend/tests/contract/audit-log/log-table.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `AuditLogsPage.render` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Page head (`page-head`, title and line); state: main, no-results; test ids: UX-TEN14-main, UX-TEN14-no-results |
| Decision register | DR-06: `TenantShell` is built by EPIC-TEN-01 (LLD says built by the first epic that needs it). |
| Done when | the tests E01, E02, J01, J02 of story 007 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Late call: when the session has ended no call is sent and a reply that arrives after sign-out is dropped (supporting case in the page spec). Branch table: 401, 403, 500 and network each show the plain message with no stale rows (E cases of section 2). Date rule: default filter uses `todayRangeIst`; test with the clock at 23:00 local time |

### ST-TEN07-007-FE-10 LogTable

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/LogTable/LogTable.tsx` - New |
| Classes and methods | `LogTable`: `render`, `onOpen(checkId)`; cells as text only |
| What to do | 1. One row per check<br>2. every cell is a React text node (no `dangerouslySetInnerHTML`)<br>3. long employee ID cut with a tooltip<br>4. time shown in IST by `formatIst`<br>5. the time is a link that calls `onOpen(checkId)`<br>6. "More" reads the next page by cursor |
| Depends on | `ST-TEN07-007-FE-08`; `ST-TEN07-007-FE-04`; `ST-TEN07-007-FE-05` |
| Test first | Write first: E01, E02, E03 in `frontend/tests/e2e/audit-log/log-table.spec.ts`; J01, J02, J03 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`); S01 in `frontend/tests/e2e/audit-log/security.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `LogTable.render` |
| OWASP | A03 · AC-SEC-TEN-14-08 · Markup or script in an employee ID or reason text is shown as text (table) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Table (`tbl`: Time, Key, Employee, Group, Outcome, Reason code, Score, Time taken); outcome drawn by shared `Pill`; state: main; test ids: UX-TEN14-main |
| Done when | the tests E01, E02, E03, J01, J02, J03, S01 of story 007 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-14-08 passes, and `@owasp A03 AC-SEC-TEN-14-08` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-007-FE-11 AuditLogsPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/index.ts` - Extend (skeleton, `export {}`) |
| Classes and methods | exports `AuditLogsPage` (rule F7) |
| What to do | 1. Read the role from the session store<br>2. show `ViewerBanner` for 20002<br>3. default filter = today 00:00 to 23:59 IST through `todayRangeIst`<br>4. `useAuditLogs(filter)`<br>5. loading shows a skeleton, error shows the message and Retry with no stale rows, empty shows `LogsEmptyState`, rows show `LogTable`<br>6. a call after the session ended is not sent (the client sends the user to sign-in) |
| Depends on | `ST-TEN07-007-FE-08`; `ST-TEN07-007-FE-10`; `ST-TEN07-009-FE-01`; `ST-TEN07-013-FE-01`; `ST-TEN07-007-FE-09` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-007 and the card it supports. Closing card of the story: `ST-TEN07-007-FE-09` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `AuditLogsPage.render` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (folder door); the screen it supports is proved by UX-TEN14-main |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-007-FE-01` | (supporting) | - | `page.tsx` | 6.6 |
| `ST-TEN07-007-FE-02` | (supporting) | - | `addressMap.ts` | 6.6 |
| `ST-TEN07-007-FE-03` | (supporting) | - | `time.ts` | 6.6 |
| `ST-TEN07-007-FE-04` | TEN07-007-AC01 | E01, J01 | `log.types.ts` | 6.6 |
| `ST-TEN07-007-FE-05` | (supporting) | - | `logs.constants.ts` | 6.6 |
| `ST-TEN07-007-FE-06` | (supporting) | - | `monitoring.keys.ts` | 6.6 |
| `ST-TEN07-007-FE-07` | TEN07-007-AC01, TEN07-007-AC02 | E01, E02, J01, J02 | `logs.service.ts` | 6.6 |
| `ST-TEN07-007-FE-08` | TEN07-007-AC01, TEN07-007-AC02 | E01, E02, J01, J02 | `useAuditLogs.ts` | 6.6 |
| `ST-TEN07-007-FE-09` | TEN07-007-AC01, TEN07-007-AC02 | E01, E02, J01, J02 | `AuditLogsPage.tsx` | 6.6 |
| `ST-TEN07-007-FE-10` | TEN07-007-AC01, TEN07-007-AC02, TEN07-007-AC03, TEN07-007-AC04 | E01, E02, E03, J01, J02, J03, S01 | `LogTable.tsx` | 6.6 |
| `ST-TEN07-007-FE-11` | (supporting) | - | `index.ts` | 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 is not written yet: until it is, build the method from the steps named in the card).
- Test first: write the story's tests (closing card) and the card's own tests before the code, and see them fail.
- Update the LLD with the code in the same change; the LLD and the code never drift.
- Status values of a class block: pseudo -> elaborated -> built. A control class is not marked built before its security test passes and its `@owasp` tag is in the block.
- No secret, photo, template, password or token in a log line, a reply or a test fixture.
- Reuse platform classes by name (EPIC-SEC-01); do not write a second copy. Where the decision register and the LLD differ, the register applies and the card says so.
- Classes stay within 250 lines and methods within 30 lines; routers hold no query and no business rule.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `ST-TEN07-007-FE-02`: DR-06: the address map is built first by EPIC-LGN-01 (LLD says New or extend, first epic that needs it); here the card only adds one entry. | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN07-007-FE-09`: DR-06: `TenantShell` is built by EPIC-TEN-01 (LLD says built by the first epic that needs it). | The register applies; the LLD is corrected in v0.2 | Register |
| 3 | TBD-Future: time-zone label and outcome list (Appendix B points 3 and 8) | {blue}`lib/time.ts` `formatIst`, `OUTCOME_OPTIONS` Label "IST" (blue) in the column head; three options Design, product owner{/blue} | Open |
| 4 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-007-FE-09`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 5 | The HF small note 'deleted employee, ID only' needs a stored flag that does not exist (LLD open point 4). | {blue}Show the ID and no name on every row; no note until the flag exists.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
