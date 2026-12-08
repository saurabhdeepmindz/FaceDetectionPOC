# Sub-tasks US-TEN08-005 Export CSV button

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-005 Export CSV button (front end) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.4); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 4 (`ST-TEN08-005-FE-01` to `ST-TEN08-005-FE-04`) |
| Acceptance criteria | 4 (2 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-005-FE-04` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-005-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-005.1 | AC-TEN-15-09 | {blue}Given a chosen period, when the administrator presses Export CSV, then a CSV with day, checks and photos for that period is downloaded. | TC-TEN08-005-J01, TC-TEN08-005-E01 | `ST-TEN08-005-FE-01`, `ST-TEN08-005-FE-02`, `ST-TEN08-005-FE-03`, `ST-TEN08-005-FE-04` |
| TEN08-005.2 | AC-TEN-15-10 | {blue}Given the export, when it is opened, then its totals equal the totals on the page for the same period. | TC-TEN08-005-J02, TC-TEN08-005-E02 | `ST-TEN08-005-FE-01`, `ST-TEN08-005-FE-02`, `ST-TEN08-005-FE-04` |
| TEN08-005.3 | AC-SEC-TEN-15-05 | Given the export is refused because the period is invalid, when the page receives the error, then it shows the message naming the field and downloads nothing. | TC-TEN08-005-S01 | `ST-TEN08-005-FE-01` |
| TEN08-005.4 | AC-SEC-TEN-15-07 | Given repeated Export CSV presses above the rate, when the server limits them, then the page shows the standard message with the wait time and the button stays off until the wait ends. | TC-TEN08-005-S02 | `ST-TEN08-005-FE-03` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN08-006-FE-02` () | `ST-TEN08-005-FE-01` | `RequestErrorNotice`: plain message and request id only |

**Platform and other-epic pieces (reuse, never rebuilt here)**

None named in this story's cards.

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-005-FE-04` | all: E01, E02, J01, J02, S01, S02 (red) | Playwright: file downloads, totals equal the page, invalid period message, limit message ... |
| 2 | `ST-TEN08-005-FE-01` | E01, E02, J01, J02, S01 | `UsageExportButton`: `onExport`, wait timer after 429, message for an invalid period |
| 3 | `ST-TEN08-005-FE-02` | E01, E02, J01, J02 | `downloadUsageCsv(period)` (adds a method; same file as S3) |
| 4 | `ST-TEN08-005-FE-03` | E01, J01, S02 | `useUsageExport` (mutation; button off while it runs; `retryAfter` from the error) |

## 5. The sub-tasks

### ST-TEN08-005-FE-01 UsageExportButton

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/UsageExportButton/` - New |
| Classes and methods | `UsageExportButton`: `onExport`, wait timer after 429, message for an invalid period |
| What to do | 1. Press: the button goes off at once (one call only).<br>2. Call the export with `from`, `to`, `format=csv`; save the file the server sent; the page keeps no copy.<br>3. 400: show the message naming the field; download nothing.<br>4. 429: show the standard message with the wait time; the button stays off until the wait ends. |
| Depends on | `ST-TEN08-005-FE-02`; `ST-TEN08-005-FE-03`; `ST-TEN08-006-FE-02` |
| Test first | Write first: E01, E02 in `frontend/tests/e2e/tenant-usage/export.spec.ts`; J01, J02 in Vitest `*.test.tsx` beside each component or hook; S01 in `frontend/tests/e2e/tenant-usage/export.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (S4 Export CSV button), steps table `UsageExportButton.onExport` |
| OWASP | A03 · AC-SEC-TEN-15-05 · it shows the message naming the field and downloads nothing (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Button Export CSV beside the heading; state: main; test ids: UX-TEN15-01 (main) |
| Decision register | DR-20 v0.2: the Export CSV button is shown to a Viewer too (as LLD). |
| Done when | the tests E01, E02, J01, J02, S01 of story 005 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-15-05 passes, and `@owasp A03 AC-SEC-TEN-15-05` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-005-FE-02 downloadUsageCsv(period)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/services/tenantUsage.service.ts` - New. Same file as the S3 service |
| Classes and methods | `downloadUsageCsv(period)` (adds a method; same file as S3) |
| What to do | 1. Write the service functions named in the class row; they call the shared HTTP client only (rule F8).<br>2. No component calls the client directly. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01, E02 in `frontend/tests/e2e/tenant-usage/export.spec.ts`; J01, J02 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (S4 Export CSV button), file table row of `ST-TEN08-005-FE-02` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (service method); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests E01, E02, J01, J02 of story 005 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN08-005-S01 to S02 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN08-005-FE-03 useUsageExport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/hooks/useUsageExport.ts` - New |
| Classes and methods | `useUsageExport` (mutation; button off while it runs; `retryAfter` from the error) |
| What to do | 1. Write the hook named in the class row on top of the service; it holds loading, error and data state. |
| Depends on | `ST-TEN08-005-FE-02` |
| Test first | Write first: E01 in `frontend/tests/e2e/tenant-usage/export.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook; S02 in `frontend/tests/e2e/tenant-usage/export.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (S4 Export CSV button), file table row of `ST-TEN08-005-FE-03` |
| OWASP | A04 · AC-SEC-TEN-15-07 · the page shows the standard message with the wait time and the button stays off until the wait ends (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (hook); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests E01, J01, S02 of story 005 pass; the security test S02 of AC-SEC-TEN-15-07 passes, and `@owasp A04 AC-SEC-TEN-15-07` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Late call: an export that is on its way when the session ends is dropped and no file is saved. Branch table: 400 (message naming the field), 429 (wait time), 401 each have one test (E and S ids of section 2) |

### ST-TEN08-005-FE-04 export.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-usage/export.spec.ts` - New |
| Classes and methods | Playwright: file downloads, totals equal the page, invalid period message, limit message with the wait |
| What to do | 1. Write the Playwright spec named in the class row; one test per test-case id of the story.<br>2. Use the mock reply of the contract until the real route exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, J01, J02, S01, S02. Case E01 also covers: a Viewer exports what it can see; the DR-18 limits (31 days, 100,000 rows) still apply; a platform role is refused. J in Vitest `*.test.tsx` beside each component or hook. E in `frontend/tests/e2e/tenant-usage/export.spec.ts`. S in `frontend/tests/e2e/tenant-usage/export.spec.ts`. C in `frontend/tests/contract/tenant-usage/export.contract.spec.ts`. UX in `frontend/tests/ux/tenant-usage.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (S4 Export CSV button), file table row of `ST-TEN08-005-FE-04` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (Playwright spec of the export); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests E01, E02, J01, J02 of story 005 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-005-FE-01` | TEN08-005.1, TEN08-005.2, TEN08-005.3 | E01, E02, J01, J02, S01 | `` | 6.4 |
| `ST-TEN08-005-FE-02` | TEN08-005.1, TEN08-005.2 | E01, E02, J01, J02 | `tenantUsage.service.ts` | 6.4 |
| `ST-TEN08-005-FE-03` | TEN08-005.1, TEN08-005.4 | E01, J01, S02 | `useUsageExport.ts` | 6.4 |
| `ST-TEN08-005-FE-04` | TEN08-005.1, TEN08-005.2 | E01, E02, J01, J02 | `export.spec.ts` | 6.4 |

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
| 1 | `ST-TEN08-005-FE-01`: DR-20 v0.2: the Export CSV button is shown to a Viewer too (as LLD). | Register agrees with the LLD | Register |
| 2 | Appendix B points 2 and 3: no period control on the HF page; `format=csv` not in Annex D.4 | {blue}Period default is this month; export path as above.{/blue} | Open |
| 3 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}Button shown to a Viewer{/blue} | Decided |
| 4 | The period control is not on the HF page (Appendix B point 2). | {blue}Default is this month; the picker of story 004 is Suggested.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
