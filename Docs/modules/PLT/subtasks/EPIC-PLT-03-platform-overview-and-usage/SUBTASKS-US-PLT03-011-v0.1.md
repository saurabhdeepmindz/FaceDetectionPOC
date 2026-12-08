# Sub-tasks US-PLT03-011 Platform administrator exports the usage table as a CSV file

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-011 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-011 Platform administrator exports the usage table as a CSV file (FE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want to press Export CSV and get the same figures as the table in a file for the finance team, so that invoicing outside the product starts from exact numbers. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-011; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT03-02 |
| Sub-tasks | 2 cards (011-FE-01, 011-FE-02) |
| Security criteria | 1 of 2 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-07-platform-usage-report.html` states main, no-data-for-period.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-011-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-011-01 | AC-PLT-07-07 | Given Export CSV, when the administrator presses it, then a CSV file that opens in Excel is downloaded with the same period, tenants and figures as the table, named for the period (decision P-D9). | `TC-PLT03-011-J01` | `TC-PLT03-011-E01` | - | `ST-PLT03-011-FE-01` |
| AC-US-PLT03-011-02 | AC-SEC-PLT-07-05 | Given repeated export requests, when the size or rate limit is passed, then the page shows the standard error and the administrator can try again later. | - | - | `TC-PLT03-011-S01` | `ST-PLT03-011-FE-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/export-csv-button-011.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-07.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT03-011-FE-01`): `UX-PLT-07-main`, `UX-PLT-07-no-data-for-period`.

## 3. What must exist first

No sub-task of another story is needed first.

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-011-FE-01` | every test case of this story as a placeholder: J01, E01, S01 | tests only (`frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.tsx` and the files of section 2) |
| 1 | `ST-PLT03-011-FE-02` | supporting test beside the file | useUsageExport.ts: useUsageExport |
| 2 | `ST-PLT03-011-FE-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-011-FE-01`. The card order below is the LLD order.

### ST-PLT03-011-FE-01 ExportCsvButton

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.tsx` - New (not in the skeleton) |
| Classes and methods | ExportCsvButton |
| What to do | 1. Build `ExportCsvButton` in `ExportCsvButton.tsx`. Calls useUsageExport; shows the server message on 429.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `ExportCsvButton.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-011-FE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-011-J01` in `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.test.tsx`; E: `TC-PLT03-011-E01` in `frontend/tests/e2e/export-csv-button-011.spec.ts`; S: `TC-PLT03-011-S01` in `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-07-main`, `UX-PLT-07-no-data-for-period` in `frontend/tests/ux/plt-07.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-011-FE-01); no separate steps table |
| OWASP | A04 · AC-SEC-PLT-07-05 · tested here (built in ST-PLT03-003-BE-05): Period over 24 months refused; repeated exports limited with 429 and Retry-After |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. Draws: Export CSV button (state main, no-data-for-period). UX test ids: `UX-PLT-07-main`, `UX-PLT-07-no-data-for-period` (spec owned by `ST-PLT03-011-FE-01`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, S01 pass; the security test `TC-PLT03-011-S01` of `AC-SEC-PLT-07-05` passes, and `@owasp A04 AC-SEC-PLT-07-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-011-FE-02 useUsageExport

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/usage/hooks/useUsageExport.ts` - New (not in the skeleton) |
| Classes and methods | useUsageExport |
| What to do | 1. Write `useUsageExport` in `useUsageExport.ts` on TanStack Query (rule F8). Makes the browser download; no address data.<br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/usage/hooks/useUsageExport.test.ts`; it carries story US-PLT03-011 and the criteria of the cards that use it. The card is covered by `ST-PLT03-011-FE-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-011-FE-02); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. This card draws no block itself (supporting file: hook); the states it serves are main, no-data-for-period. UX test ids: `UX-PLT-07-main`, `UX-PLT-07-no-data-for-period`, owned by `ST-PLT03-011-FE-01`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT03-011-S01`; Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-011-FE-01` | AC-US-PLT03-011-01, AC-US-PLT03-011-02 | J01, E01, S01 | `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |
| `ST-PLT03-011-FE-02` | - | supporting | `frontend/src/features/usage/hooks/useUsageExport.ts` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |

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
| 1 | TBD-PLT03-02: Invoicing system takes the exported totals (from ABC or Deepmindz finance). | {blue}Stand-in until it exists: No API; file only{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
