# Sub-tasks US-TEN10-012 Graph or table switch and Export CSV for every panel

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-012. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-012 Graph or table switch and Export CSV for every panel (FE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S10 (6.10); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 5 cards (ST-TEN10-012-FE-01 to ST-TEN10-012-FE-05) |
| Contracts | none owned; uses C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04 |
| Test cases | 10 (2 security) |
| Test-pack card | ST-TEN10-012-FE-05 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-012.1 | AC-TEN-17-15 | {blue}Given the page, when the reader presses Table, then every panel (parameters, both curves, speed by step) shows the same numbers as a table; pressing Graph returns to the charts.{/blue} | TC-TEN10-012-J01, TC-TEN10-012-E01 | ST-TEN10-012-FE-01, ST-TEN10-012-FE-02, ST-TEN10-012-FE-03, ST-TEN10-012-FE-05 |
| TEN10-012.2 | AC-TEN-17-16 | {blue}Given a table view, when the reader presses Export CSV, then a CSV of the table behind the graph is downloaded and its values equal those on the page.{/blue} | TC-TEN10-012-J02, TC-TEN10-012-E02 | ST-TEN10-012-FE-01, ST-TEN10-012-FE-02, ST-TEN10-012-FE-03, ST-TEN10-012-FE-05 |
| TEN10-012.3 | AC-SEC-TEN-17-09 | Given repeated Export CSV presses above the rate limit, when the server limits them, then the page shows the standard message with the wait time. | TC-TEN10-012-S01 | ST-TEN10-012-FE-05 |
| TEN10-012.4 | AC-SEC-TEN-17-14 | Given the downloaded file, when the reader opens it, then it is the file the server sent, with no copy kept by the page. | TC-TEN10-012-S02 | ST-TEN10-012-FE-05 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-01 | TC-TEN10-012-C01 | ST-TEN10-012-FE-04, ST-TEN10-012-FE-05 |
| C-TEN10-02 | TC-TEN10-012-C02 | ST-TEN10-012-FE-04, ST-TEN10-012-FE-05 |
| C-TEN10-03 | TC-TEN10-012-C03 | ST-TEN10-012-FE-04, ST-TEN10-012-FE-05 |
| C-TEN10-04 | TC-TEN10-012-C04 | ST-TEN10-012-FE-04, ST-TEN10-012-FE-05 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Foundation (LLD 6.0): Ported stylesheet `hf-tokens.css`, `hf-ui.css` (`.page-head`, `.card`, `.tbl`, `.alert`, `.btn`, `.pill`, chart colours) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target `frontend/tokens/` and Tailwind classes (F11) | `tokens/`, `styles/` exist, empty |
| Foundation (LLD 6.0): `TenantShell`, `SideMenu` (Administrator and Viewer see Accuracy and speed), `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/`, `app/(tenant)/layout.tsx` | Not in the repo |
| Foundation (LLD 6.0): `Button`, `Card`, `Table`, `Alert`, `Pill`, `PageHeader` | `frontend/src/components/ui/` | Not in the repo |
| Foundation (LLD 6.0): `EmptyState` | `frontend/src/components/console/` | Not in the repo |
| Foundation (LLD 6.0): `api-client.ts`, `errors.ts`; session store (role) | `frontend/src/lib/`, `frontend/src/store/` | Not in the repo |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-012-FE-05 | TC-TEN10-012-E01, TC-TEN10-012-E02, TC-TEN10-012-S01, TC-TEN10-012-S02, TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04 | the test file `frontend/tests/e2e/monitoring/accuracy-switch-export.spec.ts` itself (red) |
| 2 | ST-TEN10-012-FE-04 | TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04 | `frontend/src/features/monitoring/hooks/useKpiExport.ts`: useKpiExport(panel) (mutation; retryAfter) |
| 3 | ST-TEN10-012-FE-01 | TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02 | `frontend/src/features/monitoring/components/GraphTableSwitch/`: GraphTableSwitch: Graph and Table buttons, state kept by the page |
| 4 | ST-TEN10-012-FE-02 | TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02 | `frontend/src/features/monitoring/components/ExportCsvButton/`: ExportCsvButton: onExport, wait after 429; button off while a call ... |
| 5 | ST-TEN10-012-FE-03 | TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02 | `frontend/src/features/monitoring/components/PanelTable/`: PanelTable: table view of a curve or the step times (Threshold, FAR ... |

## 5. The sub-tasks

### ST-TEN10-012-FE-01 GraphTableSwitch: Graph and Table buttons, state kept by the page

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/GraphTableSwitch/` (New; Shared with EPIC-TEN-01 US-TEN01-012; the epic's name `GraphTableSwitch` is the same) |
| Classes and methods | `GraphTableSwitch`: Graph and Table buttons, state kept by the page. Contract: C-TEN10-01, C-TEN10-02, C-TEN10-03 |
| What to do | 1. Create `frontend/src/features/monitoring/components/GraphTableSwitch/`.<br>2. Build the component `GraphTableSwitch`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S10, GraphTableSwitch, step 1: Table: every panel (parameters, both curves, speed by step) shows the same numbers as a table; Graph returns to the charts.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-012-FE-03 (`PanelTable`); ST-TEN10-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-012-FE-05: TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `GraphTableSwitch` and `ExportCsvButton.onExport`` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view, older run. UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-012-FE-02 ExportCsvButton: onExport, wait after 429; button off while a call ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/ExportCsvButton/` (New; Shared with EPIC-TEN-01 US-TEN01-013; the epic 9c calls it `CsvExportButton`) |
| Classes and methods | `ExportCsvButton`: `onExport`, wait after 429; button off while a call runs. Contract: C-TEN10-04 |
| What to do | 1. Create `frontend/src/features/monitoring/components/ExportCsvButton/`.<br>2. Build the component `ExportCsvButton`, `onExport`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S10, GraphTableSwitch, step 1: Table: every panel (parameters, both curves, speed by step) shows the same numbers as a table; Graph returns to the charts.<br>4. LLD S10, GraphTableSwitch, step 2: Export CSV: one call for the panel in view; save the file the server sent; the page keeps no copy.<br>5. LLD S10, GraphTableSwitch, step 3: 429: the standard message with the wait time; the button stays off until it ends.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-012-FE-01 (`GraphTableSwitch`); ST-TEN10-012-FE-03 (`PanelTable`); ST-TEN10-012-FE-04 (`useKpiExport`); ST-TEN10-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-012-FE-05: TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `GraphTableSwitch` and `ExportCsvButton.onExport`` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view, older run. UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-012-FE-03 PanelTable: table view of a curve or the step times

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/PanelTable/` (New) |
| Classes and methods | `PanelTable`: table view of a curve or the step times (Threshold, FAR %, FRR %; APCER, BPCER; Step, Average ms). Contract: C-TEN10-02, C-TEN10-03 |
| What to do | 1. Create `frontend/src/features/monitoring/components/PanelTable/`.<br>2. Build the component `PanelTable`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S10, GraphTableSwitch, step 1: Table: every panel (parameters, both curves, speed by step) shows the same numbers as a table; Graph returns to the charts.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-012-FE-01 (`GraphTableSwitch`); ST-TEN10-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-012-FE-05: TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `GraphTableSwitch` and `ExportCsvButton.onExport`` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): table view. UX test ids: UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-012-FE-04 useKpiExport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useKpiExport.ts` (New) |
| Classes and methods | `useKpiExport(panel)` (mutation; `retryAfter`). Contract: C-TEN10-04 |
| What to do | 1. Create `frontend/src/features/monitoring/hooks/useKpiExport.ts`.<br>2. Add the hook `useKpiExport`, `retryAfter` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S10, GraphTableSwitch, step 2: Export CSV: one call for the panel in view; save the file the server sent; the page keeps no copy.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-012-FE-05: TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `GraphTableSwitch` and `ExportCsvButton.onExport`` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN10-012-E01, TC-TEN10-012-E02, TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04. |

### ST-TEN10-012-FE-05 accuracy-switch-export.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/monitoring/accuracy-switch-export.spec.ts` (New) |
| Classes and methods | Playwright: Table shows the same numbers, Graph returns, Export CSV equals the table, limit message with the wait. Contract: C-TEN10-04 |
| What to do | 1. Create `frontend/tests/e2e/monitoring/accuracy-switch-export.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: Table shows the same numbers, Graph returns, Export CSV equals the table, limit message with the wait.<br>3. Name each case with its id: TC-TEN10-012-E01, TC-TEN10-012-E02, TC-TEN10-012-S01, TC-TEN10-012-S02, TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-012-E01, TC-TEN10-012-E02, TC-TEN10-012-S01, TC-TEN10-012-S02, TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04. Pack card: ST-TEN10-012-FE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN10-012-FE-05 |
| OWASP | A04 · AC-SEC-TEN-17-09 · proves the control built in ST-TEN10-004-BE-04: Repeated exports above the rate are limited with the wait time; exports above the row cap are refused; A02 · AC-SEC-TEN-17-14 · proves the control built in ST-TEN10-004-BE-05: A CSV download tells browsers and proxies not to store it |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02, TC-TEN10-012-S01, TC-TEN10-012-S02, TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-012-FE-01 | TEN10-012.1, TEN10-012.2 | TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02 | `frontend/src/features/monitoring/components/GraphTableSwitch/` | S10 (6.10) |
| ST-TEN10-012-FE-02 | TEN10-012.1, TEN10-012.2 | TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02 | `frontend/src/features/monitoring/components/ExportCsvButton/` | S10 (6.10) |
| ST-TEN10-012-FE-03 | TEN10-012.1, TEN10-012.2 | TC-TEN10-012-J01, TC-TEN10-012-E01, TC-TEN10-012-J02, TC-TEN10-012-E02 | `frontend/src/features/monitoring/components/PanelTable/` | S10 (6.10) |
| ST-TEN10-012-FE-04 | C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04 | TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04 | `frontend/src/features/monitoring/hooks/useKpiExport.ts` | S10 (6.10) |
| ST-TEN10-012-FE-05 | TEN10-012.1, TEN10-012.2, TEN10-012.3, TEN10-012.4, C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04 | TC-TEN10-012-E01, TC-TEN10-012-E02, TC-TEN10-012-S01, TC-TEN10-012-S02, TC-TEN10-012-C01, TC-TEN10-012-C02, TC-TEN10-012-C03, TC-TEN10-012-C04 | `frontend/tests/e2e/monitoring/accuracy-switch-export.spec.ts` | S10 (6.10) |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists; until then build from the LLD steps named on the card, and copy the pseudo-code into the file when it arrives.
- Test first: write the cases of the test-pack card as red tests, then build.
- Update the LLD with the code in the same change; `@status` goes pseudo -> elaborated -> built.
- Where the decision register differs from the LLD, the register wins; the card says which DR.
- No password, hash, token, link or secret in any log or reply; the secure coding baseline applies to every card.
- Reuse the platform class named on the card; never rebuild it.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Appendix B point 10: same switch and CSV rules as EPIC-TEN-01 (shared components) | Point 10: Switch and CSV are built once and tested on both screens (S7). | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-012 (5 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
