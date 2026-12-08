# Sub-tasks US-TEN05-007 API Keys page: key table and empty list

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Admin I see every key of my tenant and when it was last used, so I know which terminals are connected. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-007 API Keys page: key table and empty list |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | FE (front end), size Medium |
| Actor and trigger | Tenant Admin. The admin opens Sites and Keys > API Keys. |
| Built from | `stories.json` (US-TEN05-007); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-01 |
| FRD | FR-008.2, FR-008.1 |
| Sub-tasks | 11 (FE-01 to FE-11) |
| Acceptance criteria | 5 (4 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-007-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-007-AC01 | AC-TEN-12-01 | Given a Tenant Admin opens API Keys, when the page loads, then the table (columns Key prefix, Name, Limit, State, Last used, Actions) lists the tenant's keys, for example fdk_8f2a, Pune gate 1 terminal, 120 / min, Active, Today, 09:41; the full secret is never shown. | TC-TEN05-007-J01, TC-TEN05-007-E01 | FE-04, FE-06, FE-08, FE-09 |
| TEN05-007-AC02 | AC-TEN-12-06 | Given a key was created, when the table is read later, then it shows only the key prefix. | TC-TEN05-007-J02, TC-TEN05-007-E02 | FE-03, FE-08 |
| TEN05-007-AC03 | AC-TEN-12-10 | Given a terminal made an accepted call, when the page is read, then Last used shows that time, for example Today, 09:41, or a date such as 28-Nov-2026 for an older one. | TC-TEN05-007-J03, TC-TEN05-007-E03 | FE-07, FE-08 |
| TEN05-007-AC04 | AC-TEN-12-14 | Given the tenant has no key yet, when the page opens, then it shows 'No API keys yet', 'Create the first key to connect a terminal. The full secret is shown once.' and a Create key button. | TC-TEN05-007-J04, TC-TEN05-007-E04 | FE-08, FE-09 |
| TEN05-007-AC05 | AC-SEC-TEN-12-10 | Given a key name that holds markup or script, when it is shown in the table, then it appears as plain text and does not run. | TC-TEN05-007-S01 (security) | FE-08 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-007-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-007-FE-11. LLD counts for this story: J 4, P 0, E 4, C 1, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Modal, Pill, Toast, `components/console/EmptyState`, `lib/api-client.ts`, session store | Shell and sign-in epics (first to need them) | Vitest renders components with a test wrapper |
| Ported stylesheet: HF `hf-tokens.css` and `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from `HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets` |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-007-FE-11: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-007-FE-11 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-007-FE-01 | supporting test beside the file | `frontend/src/app/`: page |
| 3 | ST-TEN05-007-FE-02 | supporting test beside the file | `frontend/src/constants/addressMap.ts`: ROUTES |
| 4 | ST-TEN05-007-FE-03 | TC-TEN05-007-E02, TC-TEN05-007-J02 | `frontend/src/features/api-keys/types/api-keys.types.ts`: ApiKey, ApiKeyList, CreateKeyInput, CreatedKeyReply |
| 5 | ST-TEN05-007-FE-04 | TC-TEN05-007-E01, TC-TEN05-007-J01 | `frontend/src/features/api-keys/services/api-keys.service.ts`: api-keys.service |
| 6 | ST-TEN05-007-FE-05 | supporting test beside the file | `frontend/src/features/api-keys/hooks/api-keys.keys.ts`: apiKeysKeys |
| 7 | ST-TEN05-007-FE-06 | TC-TEN05-007-E01, TC-TEN05-007-J01 | `frontend/src/features/api-keys/hooks/useApiKeys.ts`: useApiKeys |
| 8 | ST-TEN05-007-FE-07 | TC-TEN05-007-E03, TC-TEN05-007-J03 | `frontend/src/lib/time.ts`: formatIst |
| 9 | ST-TEN05-007-FE-08 | TC-TEN05-007-E01, TC-TEN05-007-E02, TC-TEN05-007-E03, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J02, TC-TEN05-007-J03, TC-TEN05-007-J04, TC-TEN05-007-S01 | `frontend/src/features/api-keys/components/KeyTable/KeyTable.tsx`: KeyTable |
| 10 | ST-TEN05-007-FE-09 | TC-TEN05-007-E01, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J04 | `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx`: ApiKeysPage |
| 11 | ST-TEN05-007-FE-10 | supporting test beside the file | `frontend/src/features/api-keys/index.ts`: public door |
| 12 | ST-TEN05-007-FE-11 | supporting test beside the file | `frontend/tests/e2e/api-keys.spec.ts`: Playwright specs |

## 5. The sub-tasks

### ST-TEN05-007-FE-01 page

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/` (New) |
| Classes and methods | page (thin): default export |
| What to do | Create the file named above. Renders `ApiKeysPage` (rules F1, F7 exception). `src/app/` holds only `.gitkeep` today.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-02 ROUTES

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` (Extend) |
| Classes and methods | ROUTES: `apiKeys` |
| What to do | Extend the file named above. Shared file, rule F18: `/sitesandkeys/apikeys`. The first epic that needs it creates it; this epic adds one entry. Per DR-06 EPIC-LGN-01 builds the console base (address map, ApiClient) first, so this card adds one entry.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | no case of its own (file `frontend/src/constants/addressMap.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-03 ApiKey, ApiKeyList, CreateKeyInput, CreatedKeyReply

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/types/api-keys.types.ts` (New) |
| Classes and methods | ApiKey, ApiKeyList, CreateKeyInput, CreatedKeyReply |
| What to do | Create the file named above. Shapes of C-TEN05-01 and 02 as the screen reads them.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | TC-TEN05-007-E02, TC-TEN05-007-J02 (file `frontend/src/features/api-keys/types/api-keys.types.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; draws: Page head "API Keys", sub-line and breadcrumb; Create key button (`adm-only`); proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-007-E02, TC-TEN05-007-J02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-04 api-keys.service

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/services/api-keys.service.ts` (New) |
| Classes and methods | api-keys.service: `listKeys` |
| What to do | Create the file named above. Calls `lib/api-client.ts`; the page never imports the client (rule F8). `createKey` and `revokeKey` are added in slices B and C.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | TC-TEN05-007-E01, TC-TEN05-007-J01 (file `frontend/src/features/api-keys/services/api-keys.service.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-007-E01, TC-TEN05-007-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-05 apiKeysKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/hooks/api-keys.keys.ts` (New) |
| Classes and methods | apiKeysKeys (query keys) |
| What to do | Create the file named above. One place for the TanStack Query keys.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | no case of its own (file `frontend/src/features/api-keys/hooks/api-keys.keys.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-06 useApiKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/hooks/useApiKeys.ts` (New) |
| Classes and methods | useApiKeys |
| What to do | Create the file named above. TanStack Query hook over `listKeys`; returns loading, list, empty and error states.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | TC-TEN05-007-E01, TC-TEN05-007-J01 (file `frontend/src/features/api-keys/hooks/useApiKeys.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-007-E01, TC-TEN05-007-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-07 formatIst

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/time.ts` (New or reuse) |
| Classes and methods | formatIst: `formatLastUsed` |
| What to do | Create the file named above. Last used is stored in UTC and shown in IST (story 001 rule). Shared helper; reuse if another epic made it first.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | TC-TEN05-007-E03, TC-TEN05-007-J03 (file `frontend/src/lib/time.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | Date rule: formatLastUsed uses the shared day helper (UTC stored, IST shown); test with the clock at 23:00 local time. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-007-E03, TC-TEN05-007-J03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-08 KeyTable

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/components/KeyTable/KeyTable.tsx` (New) |
| Classes and methods | KeyTable: `render`, `renderRow` |
| What to do | Create the file named above. Draws the HF table card and the empty-list block. Names are text children only, never `dangerouslySetInnerHTML` (AC-SEC-TEN-12-10). Folder has `index.ts` (rule F2).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | TC-TEN05-007-E01, TC-TEN05-007-E02, TC-TEN05-007-E03, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J02, TC-TEN05-007-J03, TC-TEN05-007-J04, TC-TEN05-007-S01 (file `frontend/src/features/api-keys/components/KeyTable/KeyTable.test.tsx`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| OWASP | A03 · AC-SEC-TEN-12-10 · Key names are shown as plain text, never as markup |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; draws: Table card: Key prefix (mono), Name, Limit "120 / min", State badge (green Active, red Revoked), Last used, Actions; Revoke text button per active row (`adm-only`, danger colour); "-" on a revoked row; Empty list ("No API keys yet", Create key); Failure of the list call (message and Retry); proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | Date rule: the Last used cell calls `formatLastUsed` only, never its own date code; the clock test of ST-TEN05-007-FE-07 covers it. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-007-E01, TC-TEN05-007-E02, TC-TEN05-007-E03, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J02, TC-TEN05-007-J03, TC-TEN05-007-J04, TC-TEN05-007-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-10` passes, and `@owasp A03 AC-SEC-TEN-12-10` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-09 ApiKeysPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx` (New) |
| Classes and methods | ApiKeysPage: `render`, `handleOpenCreate`, `handleOpenRevoke` |
| What to do | Create the file named above. The screen: page head, Create key button, `KeyTable`, three dialogs. Holds only which dialog is open; never a copy of the list (rule F9). Per DR-06 the page uses `ViewerNote` (EPIC-TEN-01) and `EmptyState` (EPIC-TEN-01) from the console base; it builds neither.<br>Method steps (from the LLD, plain words):<br>1. Loading: Skeleton rows in the table card<br>2. List: `KeyTable` rows; Create key and Revoke shown only when `useCanManageKeys` is true<br>3. Empty: "No API keys yet" block with Create key (Tenant Admin) or the text only (Viewer)<br>4. Error: Message and Retry (`SERVICE_UNAVAILABLE`)<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | TC-TEN05-007-E01, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J04 (file `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.test.tsx`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `ApiKeysPage.render` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; draws: Page head "API Keys", sub-line and breadcrumb; Create key button (`adm-only`); proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-007-E01, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-10 public door

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/index.ts` (Extend) |
| Classes and methods | (public door): export `ApiKeysPage` |
| What to do | Extend the file named above. Skeleton is `export {}` (rule F7).<br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-007-FE-11 |
| Test first | no case of its own (file `frontend/src/features/api-keys/index.test.ts`); supporting tests without their own id carry story US-TEN05-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `main`, `empty-list`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-01 (main), UX-TEN12-02 (empty-list) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-007-FE-11 Playwright specs

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/e2e/api-keys.spec.ts` (New) |
| Classes and methods | Playwright specs: main, empty list, create, secret, revoke, viewer |
| What to do | Create the file named above. One spec file for stories 007 to 011 (the E cases); the UX cases are in `tests/ux` and `tests/visual` (section 10).<br>Write the test code only; it adds no production class.<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | none |
| Test first | All cases: TC-TEN05-007-J01, TC-TEN05-007-E01, TC-TEN05-007-J02, TC-TEN05-007-E02, TC-TEN05-007-J03, TC-TEN05-007-E03, TC-TEN05-007-J04, TC-TEN05-007-E04, TC-TEN05-007-S01; contract checks TC-TEN05-007-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`; this Playwright card owns the UX spec of every state: UX-TEN12-01 (main), UX-TEN12-02 (empty-list), UX-TEN12-03 (create-key), UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation), UX-TEN12-06 (revoke-confirmation), UX-TEN12-07 (viewer) (`tests/ux`, `tests/visual`) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-007-FE-01 | - | - | `frontend/src/app/` | 6.1 Slice A |
| ST-TEN05-007-FE-02 | - | - | `frontend/src/constants/addressMap.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-03 | TEN05-007-AC02 | TC-TEN05-007-E02, TC-TEN05-007-J02 | `frontend/src/features/api-keys/types/api-keys.types.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-04 | TEN05-007-AC01 | TC-TEN05-007-E01, TC-TEN05-007-J01 | `frontend/src/features/api-keys/services/api-keys.service.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-05 | - | - | `frontend/src/features/api-keys/hooks/api-keys.keys.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-06 | TEN05-007-AC01 | TC-TEN05-007-E01, TC-TEN05-007-J01 | `frontend/src/features/api-keys/hooks/useApiKeys.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-07 | TEN05-007-AC03 | TC-TEN05-007-E03, TC-TEN05-007-J03 | `frontend/src/lib/time.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-08 | TEN05-007-AC01, TEN05-007-AC02, TEN05-007-AC03, TEN05-007-AC04, TEN05-007-AC05 | TC-TEN05-007-E01, TC-TEN05-007-E02, TC-TEN05-007-E03, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J02, TC-TEN05-007-J03, TC-TEN05-007-J04, TC-TEN05-007-S01 | `frontend/src/features/api-keys/components/KeyTable/KeyTable.tsx` | 6.1 Slice A |
| ST-TEN05-007-FE-09 | TEN05-007-AC01, TEN05-007-AC04 | TC-TEN05-007-E01, TC-TEN05-007-E04, TC-TEN05-007-J01, TC-TEN05-007-J04 | `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx` | 6.1 Slice A |
| ST-TEN05-007-FE-10 | - | - | `frontend/src/features/api-keys/index.ts` | 6.1 Slice A |
| ST-TEN05-007-FE-11 | - | - | `frontend/tests/e2e/api-keys.spec.ts` | 6.1 Slice A |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| DR-06 | ST-TEN05-007-FE-02: the LLD says New or extend | Written as the register says (DR-06): Extend: EPIC-LGN-01 builds the address map first. | Decided: the register applies (5 Dec 2026) |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
