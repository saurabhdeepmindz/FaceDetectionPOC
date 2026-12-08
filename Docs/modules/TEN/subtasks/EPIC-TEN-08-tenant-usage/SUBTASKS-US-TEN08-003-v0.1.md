# Sub-tasks US-TEN08-003 Allowance meter on the usage page

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-003 Allowance meter on the usage page (front end) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.3); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 10 (`ST-TEN08-003-FE-01` to `ST-TEN08-003-FE-10`) |
| Acceptance criteria | 4 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-003-FE-03` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-003-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-003.1 | AC-TEN-15-01 | Given a tenant with an allowance, when the administrator opens Tenant Usage, then the meter shows the checks used this month, the share of the allowance and the allowance (for example 186,400 of 300,000 checks, 62%). | TC-TEN08-003-J01, TC-TEN08-003-E01 | `ST-TEN08-003-FE-03`, `ST-TEN08-003-FE-04` |
| TEN08-003.2 | AC-TEN-15-05 | Given the Platform Super Admin changed the allowance, when the page is next opened, then the meter shows the new allowance. | TC-TEN08-003-J02, TC-TEN08-003-E02 | `ST-TEN08-003-FE-03`, `ST-TEN08-003-FE-04`, `ST-TEN08-003-FE-05`, `ST-TEN08-003-FE-06` |
| TEN08-003.3 | AC-TEN-15-07 | {blue}Given the used checks reach the allowance, when the page is shown, then the meter is full and says so in words, not by colour alone; the page shows no statement about what happens to further checks (Appendix B point 7). | TC-TEN08-003-J03, TC-TEN08-003-E03 | `ST-TEN08-003-FE-04` |
| TEN08-003.4 | AC-SEC-TEN-15-11 | {blue}Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; this page adds no chart library, and one added later comes only from the approved registry. | TC-TEN08-003-S01 | `ST-TEN08-003-FE-04` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN08-004-FE-01` () | `ST-TEN08-003-FE-01`, `ST-TEN08-003-FE-03`, `ST-TEN08-003-FE-10` | `DailyUsageTable`: Day, Checks (billable), Photos received; month total row |
| `ST-TEN08-004-FE-02` () | `ST-TEN08-003-FE-01`, `ST-TEN08-003-FE-03`, `ST-TEN08-003-FE-10` | `NoUsageYetState`: No usage yet text and the allowance (uses shared `EmptyState` |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `ApiClient` | EPIC-LGN-01 | `FE-02` | Stand-in of LLD section 8 (fake in `tests/`) |
| `EmptyState` | EPIC-TEN-01 | `FE-01`, `FE-03`, `FE-10` | Stand-in of LLD section 8 (fake in `tests/`) |
| `TenantShell` | EPIC-TEN-01 | `FE-03` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-003-FE-03` | all: E01, E02, E03, J01, J02, J03, S01 (red) | `TenantUsagePage`: loads the usage, chooses the state (loading, ready, empty, refused, ... |
| 2 | `ST-TEN08-003-FE-01` | supporting test only | `page.tsx`: thin, renders `TenantUsagePage` (F1) |
| 3 | `ST-TEN08-003-FE-02` | supporting test only | `ROUTES.tenantUsage = '/monitoring/tenantusage'` (one entry; F18) |
| 4 | `ST-TEN08-003-FE-04` | E01, E02, E03, J01, J02, J03, S01 | `AllowanceMeter`: bar, `checks_used`, share, allowance, full-meter words, optional ... |
| 5 | `ST-TEN08-003-FE-05` | E02, J02 | `getTenantUsage(params)` (calls the shared HTTP client) |
| 6 | `ST-TEN08-003-FE-06` | E02, J02 | `useTenantUsage(period)` (TanStack Query), keys in `usage.keys.ts` |
| 7 | `ST-TEN08-003-FE-07` | supporting test only | `usageKeys` (query keys; shared with the platform report) |
| 8 | `ST-TEN08-003-FE-08` | supporting test only | `tenantUsageReplySchema`, `usagePeriodSchema` (zod) |
| 9 | `ST-TEN08-003-FE-09` | supporting test only | `TenantUsage`, `UsageDay`, `UsagePeriod` |
| 10 | `ST-TEN08-003-FE-10` | supporting test only | export `TenantUsagePage`, `AllowanceMeter` (public door, F7) |

## 5. The sub-tasks

### ST-TEN08-003-FE-01 page.tsx

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/app/(tenant)/monitoring/tenantusage/page.tsx` - New. `src/app` has only .gitkeep |
| Classes and methods | `page.tsx`: thin, renders `TenantUsagePage` (F1) |
| What to do | 1. Read the period from the picker (default: current month) and call the hook.<br>2. Parse the reply with the zod schema; a reply of the wrong shape is shown as the plain error.<br>3. `empty` true: show `NoUsageYetState` with the allowance; no table.<br>4. Otherwise: `AllowanceMeter` with the figures and `DailyUsageTable` newest first with the month total.<br>5. `limit_reached`: the meter is full and says so in words, not by colour alone; no statement about further checks (Appendix B point 7).<br>6. `warning_80` present: show the optional line (blue until ABC says where the warning is shown). |
| Depends on | `ST-TEN08-003-FE-04`; `ST-TEN08-004-FE-01`; `ST-TEN08-004-FE-02`; `ST-TEN08-003-FE-05`; `ST-TEN08-003-FE-06`; `ST-TEN08-003-FE-08`; Reuse EmptyState (EPIC-TEN-01) |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-003 and the card it supports. Closing card of the story: `ST-TEN08-003-FE-03` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), steps table `TenantUsagePage states` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (route file); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-02 ROUTES.tenantUsage = '/monitoring/tenantusage'

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` - New. `constants/` has only .gitkeep; the file is created by the first screen epic, this epic adds one entry |
| Classes and methods | `ROUTES.tenantUsage = '/monitoring/tenantusage'` (one entry; F18) |
| What to do | 1. Add the one route entry named in the class row to the address map; no other entry is changed (rule F18).<br>2. If the file does not exist yet, the first screen epic that needs it creates it. |
| Depends on | Reuse ApiClient (EPIC-LGN-01) |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-003 and the card it supports. Closing card of the story: `ST-TEN08-003-FE-03` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-02` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (address map entry); the screen it supports is proved by UX-TEN15-01 (main) |
| Decision register | DR-06: the address map is built first by EPIC-LGN-01 (LLD says the first screen epic creates it); this card adds one entry. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-03 TenantUsagePage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/TenantUsagePage/` - New. Folder `components/` has only .gitkeep (delete it) |
| Classes and methods | `TenantUsagePage`: loads the usage, chooses the state (loading, ready, empty, refused, error) |
| What to do | 1. Read the period from the picker (default: current month) and call the hook.<br>2. Parse the reply with the zod schema; a reply of the wrong shape is shown as the plain error.<br>3. `empty` true: show `NoUsageYetState` with the allowance; no table.<br>4. Otherwise: `AllowanceMeter` with the figures and `DailyUsageTable` newest first with the month total.<br>5. `limit_reached`: the meter is full and says so in words, not by colour alone; no statement about further checks (Appendix B point 7).<br>6. `warning_80` present: show the optional line (blue until ABC says where the warning is shown). |
| Depends on | `ST-TEN08-003-FE-04`; `ST-TEN08-004-FE-01`; `ST-TEN08-004-FE-02`; `ST-TEN08-003-FE-05`; `ST-TEN08-003-FE-06`; `ST-TEN08-003-FE-08`; Reuse EmptyState (EPIC-TEN-01); Reuse TenantShell (EPIC-TEN-01) |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, E03, J01, J02, J03, S01. J in Vitest `*.test.tsx` beside each component or hook. E in frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts (the file is written in ST-TEN08-004-FE-04). S in backend/tests/security/usage/test_tenant_usage_security.py (dependency audit, ST-TEN08-008-IN-01). C in `frontend/tests/contract/tenant-usage/meter.contract.spec.ts`. UX in `frontend/tests/ux/tenant-usage.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), steps table `TenantUsagePage states` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Page head (title Usage, text Checks against the monthly allowance); chooses which state is drawn; state: main, no usage yet; test ids: UX-TEN15-01 (main), UX-TEN15-02 (no usage yet) |
| Decision register | DR-06: `TenantShell` and `EmptyState` are built by EPIC-TEN-01 (LLD says shell work, open point D-3). |
| Done when | the tests E01, E02, J01, J02 of story 003 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-04 AllowanceMeter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/AllowanceMeter/` - New. Shared with EPIC-TEN-01 US-TEN01-016 (dashboard meter) |
| Classes and methods | `AllowanceMeter`: bar, `checks_used`, share, allowance, full-meter words, optional `warning_80` line |
| What to do | 1. Write the component named in the class row; show every value as a text node (no `dangerouslySetInnerHTML`).<br>2. Take styles from the ported classes of the HF page, no inline colours. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01, E02, E03 in frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts (the file is written in ST-TEN08-004-FE-04); J01, J02, J03 in Vitest `*.test.tsx` beside each component or hook; S01 in backend/tests/security/usage/test_tenant_usage_security.py (dependency audit, ST-TEN08-008-IN-01). Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-04` |
| OWASP | A06 · AC-SEC-TEN-15-11 · critical and high findings with a fix stop the build; this page adds no chart library, and one added later comes only from the approved registry (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Card Allowance this month: bar, 62%, 186,400 of 300,000 checks; state: main; test ids: UX-TEN15-01 (main) |
| Done when | the tests E01, E02, E03, J01, J02, J03, S01 of story 003 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-15-11 passes, and `@owasp A06 AC-SEC-TEN-15-11` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-05 getTenantUsage(params)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/services/tenantUsage.service.ts` - New. Named apart from PLT-03's `usage.service.ts` (same feature, F17) |
| Classes and methods | `getTenantUsage(params)` (calls the shared HTTP client) |
| What to do | 1. Write the service functions named in the class row; they call the shared HTTP client only (rule F8).<br>2. No component calls the client directly. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E02 in frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts (the file is written in ST-TEN08-004-FE-04); J02 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-05` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (service); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests E02, J02 of story 003 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-003-S01 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-003-FE-06 useTenantUsage(period)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/hooks/useTenantUsage.ts` - New |
| Classes and methods | `useTenantUsage(period)` (TanStack Query), keys in `usage.keys.ts` |
| What to do | 1. Write the hook named in the class row on top of the service; it holds loading, error and data state. |
| Depends on | `ST-TEN08-003-FE-05` |
| Test first | Write first: E02 in frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts (the file is written in ST-TEN08-004-FE-04); J02 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-06` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (hook); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests E02, J02 of story 003 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-07 usageKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/hooks/usage.keys.ts` - New. Shared with EPIC-PLT-03 |
| Classes and methods | `usageKeys` (query keys; shared with the platform report) |
| What to do | 1. Add the query key helpers named in the class row; the file is shared, so extend it and keep existing keys. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-003 and the card it supports. Closing card of the story: `ST-TEN08-003-FE-03` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-07` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (query keys); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-08 tenantUsageReplySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/schemas/tenantUsageSchema.ts` - New |
| Classes and methods | `tenantUsageReplySchema`, `usagePeriodSchema` (zod) |
| What to do | 1. Write the zod schema named in the class row; it is a comfort check for the user, the server decides. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-003 and the card it supports. Closing card of the story: `ST-TEN08-003-FE-03` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-08` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (zod schema); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-09 TenantUsage

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/types/tenantUsage.types.ts` - New |
| Classes and methods | `TenantUsage`, `UsageDay`, `UsagePeriod` |
| What to do | 1. Write the TypeScript types named in the class row from the contract field tables. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-003 and the card it supports. Closing card of the story: `ST-TEN08-003-FE-03` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-003-FE-09` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (types); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-003-FE-10 TenantUsagePage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/index.ts` - Extend (exists, skeleton) |
| Classes and methods | export `TenantUsagePage`, `AllowanceMeter` (public door, F7) |
| What to do | 1. Read the period from the picker (default: current month) and call the hook.<br>2. Parse the reply with the zod schema; a reply of the wrong shape is shown as the plain error.<br>3. `empty` true: show `NoUsageYetState` with the allowance; no table.<br>4. Otherwise: `AllowanceMeter` with the figures and `DailyUsageTable` newest first with the month total.<br>5. `limit_reached`: the meter is full and says so in words, not by colour alone; no statement about further checks (Appendix B point 7).<br>6. `warning_80` present: show the optional line (blue until ABC says where the warning is shown). |
| Depends on | `ST-TEN08-004-FE-01`; `ST-TEN08-004-FE-02`; `ST-TEN08-003-FE-05`; `ST-TEN08-003-FE-06`; `ST-TEN08-003-FE-08`; `ST-TEN08-003-FE-03`; `ST-TEN08-003-FE-04`; Reuse EmptyState (EPIC-TEN-01) |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN08-003 and the card it supports. Closing card of the story: `ST-TEN08-003-FE-03` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), steps table `TenantUsagePage states` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (folder door); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-003-FE-01` | (supporting) | - | `page.tsx` | 6.3 |
| `ST-TEN08-003-FE-02` | (supporting) | - | `addressMap.ts` | 6.3 |
| `ST-TEN08-003-FE-03` | TEN08-003.1, TEN08-003.2 | E01, E02, J01, J02 | `` | 6.3 |
| `ST-TEN08-003-FE-04` | TEN08-003.1, TEN08-003.2, TEN08-003.3, TEN08-003.4 | E01, E02, E03, J01, J02, J03, S01 | `` | 6.3 |
| `ST-TEN08-003-FE-05` | TEN08-003.2 | E02, J02 | `tenantUsage.service.ts` | 6.3 |
| `ST-TEN08-003-FE-06` | TEN08-003.2 | E02, J02 | `useTenantUsage.ts` | 6.3 |
| `ST-TEN08-003-FE-07` | (supporting) | - | `usage.keys.ts` | 6.3 |
| `ST-TEN08-003-FE-08` | (supporting) | - | `tenantUsageSchema.ts` | 6.3 |
| `ST-TEN08-003-FE-09` | (supporting) | - | `tenantUsage.types.ts` | 6.3 |
| `ST-TEN08-003-FE-10` | (supporting) | - | `index.ts` | 6.3 |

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
| 1 | `ST-TEN08-003-FE-02`: DR-06: the address map is built first by EPIC-LGN-01 (LLD says the first screen epic creates it); this card adds one entry. | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN08-003-FE-03`: DR-06: `TenantShell` and `EmptyState` are built by EPIC-TEN-01 (LLD says shell work, open point D-3). | The register applies; the LLD is corrected in v0.2 | Register |
| 3 | TBD-Future EPIC-PLT-02: the place of the 80 percent warning (Appendix B point 4) | {blue}Port `AllowanceWarningPort`, stand-in `NullAllowanceWarningService`; field `warning_80` omitted until the trigger.{/blue} | Open |
| 4 | Test file of this story: its E cases live in the spec written by `ST-TEN08-004-FE-04`; the LLD reserves no test card for story 003. | {blue}Keep: the closing card is `ST-TEN08-003-FE-03`; the spec file is shared with story 004.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
