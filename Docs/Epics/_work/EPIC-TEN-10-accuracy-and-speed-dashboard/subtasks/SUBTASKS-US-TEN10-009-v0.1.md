# Sub-tasks US-TEN10-009 Source line and parameter table with status

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-009. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-009 Source line and parameter table with status (FE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S8 (6.8); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 14 cards (ST-TEN10-009-FE-01 to ST-TEN10-009-FE-14) |
| Contracts | none owned; uses C-TEN10-01 |
| Test cases | 19 (0 security) |
| Test-pack card | ST-TEN10-009-FE-13 |
| Register overrides on cards | 1 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-009.1 | AC-TEN-17-01 | {blue}Given at least one evaluation run, when the page opens, then the source line names the date of the latest run and the number of labelled pictures it used, and says that the speed figures are live.{/blue} | TC-TEN10-009-J01, TC-TEN10-009-E01 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-04, ST-TEN10-009-FE-13 |
| TEN10-009.2 | AC-TEN-17-03 | {blue}Given a run, when the parameter table is shown, then each of FAR, FRR, APCER, BPCER, response time, p95, throughput and server errors shows its value, its target and a status of Met, Close to the limit or Not met.{/blue} | TC-TEN10-009-J02, TC-TEN10-009-E02 | ST-TEN10-009-FE-03, ST-TEN10-009-FE-05, ST-TEN10-009-FE-06, ST-TEN10-009-FE-13 |
| TEN10-009.3 | AC-TEN-17-05 | Given the table, when it is read, then every measure is named as FAR, FRR, APCER, BPCER, latency (response time in ms), p95 and throughput, with the target and how it is measured as in the FR-043 table. | TC-TEN10-009-J03, TC-TEN10-009-E03 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-05, ST-TEN10-009-FE-13 |
| TEN10-009.4 | AC-TEN-17-06 | Given a run on ABC's pictures, when the recognition figures are shown, then FAR is compared with the target below 0.01 percent and FRR with the target below 1.5 percent, both at the chosen match threshold, and the status is the one the server returned. | TC-TEN10-009-J04, TC-TEN10-009-E04 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-05, ST-TEN10-009-FE-13 |
| TEN10-009.5 | AC-TEN-17-07 | Given a run that includes spoof attempts, when the spoof-check figures are shown, then APCER on the burst check is compared with the target below 2 to 5 percent and BPCER with the target below 2 percent. | TC-TEN10-009-J05, TC-TEN10-009-E05 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-04, ST-TEN10-009-FE-13 |
| TEN10-009.6 | AC-TEN-17-08 | Given the live check log, when latency is shown, then the average response time and the p95 are shown against the target of p95 under 250 ms, with the reference figures of about 32 ms, 61 ms and 104 ms (CPU); server errors under load are shown against none. | TC-TEN10-009-J06, TC-TEN10-009-E06 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-04, ST-TEN10-009-FE-13 |
| TEN10-009.7 | AC-TEN-17-09 | Given the busiest minute and the latest load-test run, when throughput is shown, then it is shown against the target of the server class in use (15 to 25 checks per second on an 8-core server, 40 to 60 on a T4 GPU server). | TC-TEN10-009-J07, TC-TEN10-009-E07 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-04, ST-TEN10-009-FE-13 |
| TEN10-009.8 | AC-TEN-17-11 | Given the targets have not been validated on ABC's pictures, when they are shown, then they are shown as targets, not as commitments. | TC-TEN10-009-J08, TC-TEN10-009-E08 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-03, ST-TEN10-009-FE-05, ST-TEN10-009-FE-13 |
| TEN10-009.9 | AC-TEN-17-18 | {blue}Given any panel, when it is read, then it says whether its figure is live or measured, and for a measured figure the run date and size.{/blue} | TC-TEN10-009-J09, TC-TEN10-009-E09 | ST-TEN10-009-FE-01, ST-TEN10-009-FE-13 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-01 | TC-TEN10-009-C01 | ST-TEN10-009-FE-07, ST-TEN10-009-FE-13 |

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
| 1 | ST-TEN10-009-FE-13 | TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06, TC-TEN10-009-E07, TC-TEN10-009-E08, TC-TEN10-009-E09, TC-TEN10-009-C01 | the test file `frontend/tests/e2e/monitoring/accuracy-parameters.spec.ts` itself (red) |
| 2 | ST-TEN10-009-FE-14 | supporting cases | the test file `frontend/tests/ux/accuracy-speed.ux.spec.ts` itself (red) |
| 3 | ST-TEN10-009-FE-11 | smoke case | `frontend/src/features/monitoring/types/accuracy.types.ts`: Parameter, ParameterStatus, SourceLine, EvaluationRun, CurvePoint |
| 4 | ST-TEN10-009-FE-10 | smoke case | `frontend/src/features/monitoring/schemas/accuracySchema.ts`: parametersReplySchema, evaluationsReplySchema (zod) |
| 5 | ST-TEN10-009-FE-07 | TC-TEN10-009-C01 | `frontend/src/features/monitoring/services/accuracy.service.ts`: getParameters, getEvaluations, exportPanelCsv |
| 6 | ST-TEN10-009-FE-08 | smoke case | `frontend/src/features/monitoring/hooks/useKpiParameters.ts`: useKpiParameters(period, gate) |
| 7 | ST-TEN10-009-FE-09 | smoke case | `frontend/src/features/monitoring/hooks/monitoring.keys.ts`: monitoringKeys (shared with EPIC-TEN-01) |
| 8 | ST-TEN10-009-FE-03 | TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08 | `frontend/src/features/monitoring/components/AccuracySpeedPage/`: AccuracySpeedPage: period and gate choice, Graph or Table state, ... |
| 9 | ST-TEN10-009-FE-04 | TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07 | `frontend/src/features/monitoring/components/SourceLine/`: SourceLine: run date, people and trials, speed is live |
| 10 | ST-TEN10-009-FE-05 | TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J08, TC-TEN10-009-E08 | `frontend/src/features/monitoring/components/ParameterStatusTable/`: ParameterStatusTable: Parameter, Value, Target, Status (also its ... |
| 11 | ST-TEN10-009-FE-06 | TC-TEN10-009-J02, TC-TEN10-009-E02 | `frontend/src/features/monitoring/components/StatusBadge/`: StatusBadge: text and shape for Met, Close to the limit, Not met, Not ... |
| 12 | ST-TEN10-009-FE-01 | TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08, TC-TEN10-009-J09, TC-TEN10-009-E09 | `frontend/src/app/(tenant)/monitoring/accuracy/page.tsx`: page.tsx: thin, renders AccuracySpeedPage |
| 13 | ST-TEN10-009-FE-02 | smoke case | `frontend/src/constants/addressMap.ts`: ROUTES.accuracySpeed = '/monitoring/accuracy' (one entry) |
| 14 | ST-TEN10-009-FE-12 | smoke case | `frontend/src/features/monitoring/index.ts`: export AccuracySpeedPage (public door, F7) |

## 5. The sub-tasks

### ST-TEN10-009-FE-01 page.tsx: thin, renders AccuracySpeedPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/app/(tenant)/monitoring/accuracy/page.tsx` (New; Route not in the project structure list (Appendix B point 9); `src/app` has only .gitkeep) |
| Classes and methods | `page.tsx`: thin, renders `AccuracySpeedPage`. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/app/(tenant)/monitoring/accuracy/page.tsx`.<br>2. Add the thin page file: it only renders the page component; no data call and no logic.<br>3. LLD S8, AccuracySpeedPage, step 1: Load the parameters; parse with the zod schema.<br>4. LLD S8, AccuracySpeedPage, step 2: Draw the source line: date of the latest run and the number of people and trials; the speed figures are live.<br>5. LLD S8, AccuracySpeedPage, step 3: Draw the eight rows with value and unit, the target text and the status from the server; the page computes no status.<br>6. LLD S8, AccuracySpeedPage, step 4: Targets are drawn as targets, not commitments, until a run on ABC's pictures exists.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-08 (`useKpiParameters`); ST-TEN10-009-FE-10 (`parametersReplySchema`); ST-TEN10-009-FE-04 (`SourceLine`); ST-TEN10-009-FE-05 (`ParameterStatusTable`); ST-TEN10-009-FE-06 (`StatusBadge`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-009-FE-13: TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08, TC-TEN10-009-J09, TC-TEN10-009-E09. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-02 ROUTES.accuracySpeed = '/monitoring/accuracy'

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` (Extend (created by EPIC-LGN-01; New if built first)). **Register DR-06:** The address map is part of the console base built first by EPIC-LGN-01. |
| Classes and methods | `ROUTES.accuracySpeed = '/monitoring/accuracy'` (one entry) |
| What to do | 1. Register DR-06: The address map is part of the console base built first by EPIC-LGN-01.<br>2. Extend `frontend/src/constants/addressMap.ts`.<br>3. Add the single route entry named in the LLD to the address map; no other entry changes.<br>4. The LLD gives no separate steps for this file: build what the file row says (`ROUTES.accuracySpeed = '/monitoring/accuracy'` (one entry)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-009-FE-13; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN10-009-FE-02 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-03 AccuracySpeedPage: period and gate choice, Graph or Table state, ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/AccuracySpeedPage/` (New; Folder `components/` has only .gitkeep (delete it)) |
| Classes and methods | `AccuracySpeedPage`: period and gate choice, Graph or Table state, which panels to draw. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/components/AccuracySpeedPage/`.<br>2. Build the component `AccuracySpeedPage`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S8, AccuracySpeedPage, step 1: Load the parameters; parse with the zod schema.<br>4. LLD S8, AccuracySpeedPage, step 2: Draw the source line: date of the latest run and the number of people and trials; the speed figures are live.<br>5. LLD S8, AccuracySpeedPage, step 3: Draw the eight rows with value and unit, the target text and the status from the server; the page computes no status.<br>6. LLD S8, AccuracySpeedPage, step 4: Targets are drawn as targets, not commitments, until a run on ABC's pictures exists.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-08 (`useKpiParameters`); ST-TEN10-009-FE-10 (`parametersReplySchema`); ST-TEN10-009-FE-04 (`SourceLine`); ST-TEN10-009-FE-05 (`ParameterStatusTable`); ST-TEN10-009-FE-06 (`StatusBadge`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-009-FE-13: TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-04 SourceLine: run date, people and trials, speed is live

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/SourceLine/` (New) |
| Classes and methods | `SourceLine`: run date, people and trials, speed is live. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/components/SourceLine/`.<br>2. Build the component `SourceLine`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S8, AccuracySpeedPage, step 2: Draw the source line: date of the latest run and the number of people and trials; the speed figures are live.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-11 (`SourceLine`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-009-FE-13: TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view, older run. UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-05 ParameterStatusTable: Parameter, Value, Target, Status

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/ParameterStatusTable/` (New) |
| Classes and methods | `ParameterStatusTable`: Parameter, Value, Target, Status (also its table view). Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/components/ParameterStatusTable/`.<br>2. Build the component `ParameterStatusTable`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S8, AccuracySpeedPage, step 3: Draw the eight rows with value and unit, the target text and the status from the server; the page computes no status.<br>4. LLD S8, AccuracySpeedPage, step 4: Targets are drawn as targets, not commitments, until a run on ABC's pictures exists.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-06 (`StatusBadge`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-009-FE-13: TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J08, TC-TEN10-009-E08. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view, older run. UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-06 StatusBadge: text and shape for Met, Close to the limit, Not met, Not ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/StatusBadge/` (New) |
| Classes and methods | `StatusBadge`: text and shape for Met, Close to the limit, Not met, Not available (not colour alone). Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/components/StatusBadge/`.<br>2. Build the component `StatusBadge`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S8, AccuracySpeedPage, step 3: Draw the eight rows with value and unit, the target text and the status from the server; the page computes no status.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-05 (`ParameterStatusTable`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-009-FE-13: TC-TEN10-009-J02, TC-TEN10-009-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view, older run. UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-07 getParameters, getEvaluations, exportPanelCsv

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/services/accuracy.service.ts` (New; Beside `telemetry.service.ts` of EPIC-TEN-01) |
| Classes and methods | `getParameters`, `getEvaluations`, `exportPanelCsv`. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/services/accuracy.service.ts`.<br>2. Add the service functions `getParameters`, `getEvaluations`, `exportPanelCsv`: one door to the API client; no component calls the API directly.<br>3. The LLD gives no separate steps for this file: build what the file row says (`getParameters`, `getEvaluations`, `exportPanelCsv`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-009-FE-13: TC-TEN10-009-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN10-009-FE-07 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 go to sign-in, 403 plain message, 429 wait time, 5xx and network plain message with request id, late call ignored; tests TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06. |

### ST-TEN10-009-FE-08 useKpiParameters

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useKpiParameters.ts` (New) |
| Classes and methods | `useKpiParameters(period, gate)`. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/hooks/useKpiParameters.ts`.<br>2. Add the hook `useKpiParameters` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S8, AccuracySpeedPage, step 1: Load the parameters; parse with the zod schema.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-10 (`parametersReplySchema`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-009-FE-13; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06. |

### ST-TEN10-009-FE-09 monitoringKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/monitoring.keys.ts` (New; Shared with EPIC-TEN-01) |
| Classes and methods | `monitoringKeys` (shared with EPIC-TEN-01) |
| What to do | 1. Create `frontend/src/features/monitoring/hooks/monitoring.keys.ts`.<br>2. Add the hook `monitoringKeys` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. The LLD gives no separate steps for this file: build what the file row says (`monitoringKeys` (shared with EPIC-TEN-01)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-009-FE-13; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN10-009-FE-09 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06. |

### ST-TEN10-009-FE-10 parametersReplySchema, evaluationsReplySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/schemas/accuracySchema.ts` (New) |
| Classes and methods | `parametersReplySchema`, `evaluationsReplySchema` (zod). Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/schemas/accuracySchema.ts`.<br>2. Add the zod schema `parametersReplySchema`, `evaluationsReplySchema`. It parses the server reply (or checks the form) and refuses what does not fit.<br>3. LLD S8, AccuracySpeedPage, step 1: Load the parameters; parse with the zod schema.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-009-FE-13; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-11 Parameter, ParameterStatus, SourceLine, EvaluationRun, CurvePoint

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/types/accuracy.types.ts` (New) |
| Classes and methods | `Parameter`, `ParameterStatus`, `SourceLine`, `EvaluationRun`, `CurvePoint`. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/src/features/monitoring/types/accuracy.types.ts`.<br>2. Add the types `Parameter`, `ParameterStatus`, `SourceLine`, `EvaluationRun`, `CurvePoint`. Types only, no logic.<br>3. LLD S8, AccuracySpeedPage, step 2: Draw the source line: date of the latest run and the number of people and trials; the speed figures are live.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-009-FE-13; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view, older run. UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-12 export AccuracySpeedPage

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/index.ts` (Extend (exists, skeleton)) |
| Classes and methods | export `AccuracySpeedPage` (public door, F7) |
| What to do | 1. Extend `frontend/src/features/monitoring/index.ts`.<br>2. Extend the feature door `index.ts`: export only what the LLD names (F7).<br>3. LLD S8, AccuracySpeedPage, step 1: Load the parameters; parse with the zod schema.<br>4. LLD S8, AccuracySpeedPage, step 2: Draw the source line: date of the latest run and the number of people and trials; the speed figures are live.<br>5. LLD S8, AccuracySpeedPage, step 3: Draw the eight rows with value and unit, the target text and the status from the server; the page computes no status.<br>6. LLD S8, AccuracySpeedPage, step 4: Targets are drawn as targets, not commitments, until a run on ABC's pictures exists.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-009-FE-08 (`useKpiParameters`); ST-TEN10-009-FE-10 (`parametersReplySchema`); ST-TEN10-009-FE-04 (`SourceLine`); ST-TEN10-009-FE-05 (`ParameterStatusTable`); ST-TEN10-009-FE-06 (`StatusBadge`); ST-TEN10-009-FE-13 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-009-FE-13; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), table `Steps: `AccuracySpeedPage` (story US-TEN10-009)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-13 accuracy-parameters.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/monitoring/accuracy-parameters.spec.ts` (New) |
| Classes and methods | Playwright: source line, eight rows, statuses from the server, targets as targets, live or measured labels. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/tests/e2e/monitoring/accuracy-parameters.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: source line, eight rows, statuses from the server, targets as targets, live or measured labels.<br>3. Name each case with its id: TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06, TC-TEN10-009-E07, TC-TEN10-009-E08, TC-TEN10-009-E09, TC-TEN10-009-C01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06, TC-TEN10-009-E07, TC-TEN10-009-E08, TC-TEN10-009-E09, TC-TEN10-009-C01. Pack card: ST-TEN10-009-FE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN10-009-FE-13 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08, TC-TEN10-009-J09, TC-TEN10-009-E09, TC-TEN10-009-C01); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-009-FE-14 accuracy-speed.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/accuracy-speed.ux.spec.ts` (New) |
| Classes and methods | Playwright and axe: one case per HF state (main, table view, no evaluation run yet, evaluation older than 90 days); status not by colour alone. Contract: C-TEN10-01 |
| What to do | 1. Create `frontend/tests/ux/accuracy-speed.ux.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: main, table view, no evaluation run yet, evaluation older than 90 days.<br>3. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>4. One case per HF state with axe (focus, keyboard, text carries the meaning, not colour). |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: supporting cases without their own test id (they carry the story and criterion). Pack card: ST-TEN10-009-FE-13. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN10-009-FE-14 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, all four states; this card owns the UX spec: UX-TEN17-01, UX-TEN17-02, UX-TEN17-03, UX-TEN17-04 (one case per state, with axe). |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests ST-TEN10-009-FE-13. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-009-FE-01 | TEN10-009.1, TEN10-009.3, TEN10-009.4, TEN10-009.5, TEN10-009.6, TEN10-009.7, TEN10-009.8, TEN10-009.9 | TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08, TC-TEN10-009-J09, TC-TEN10-009-E09 | `frontend/src/app/(tenant)/monitoring/accuracy/page.tsx` | S8 (6.8) |
| ST-TEN10-009-FE-02 | - | - | `frontend/src/constants/addressMap.ts` | S8 (6.8) |
| ST-TEN10-009-FE-03 | TEN10-009.1, TEN10-009.2, TEN10-009.3, TEN10-009.4, TEN10-009.5, TEN10-009.6, TEN10-009.7, TEN10-009.8 | TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07, TC-TEN10-009-J08, TC-TEN10-009-E08 | `frontend/src/features/monitoring/components/AccuracySpeedPage/` | S8 (6.8) |
| ST-TEN10-009-FE-04 | TEN10-009.1, TEN10-009.5, TEN10-009.6, TEN10-009.7 | TC-TEN10-009-J01, TC-TEN10-009-E01, TC-TEN10-009-J05, TC-TEN10-009-E05, TC-TEN10-009-J06, TC-TEN10-009-E06, TC-TEN10-009-J07, TC-TEN10-009-E07 | `frontend/src/features/monitoring/components/SourceLine/` | S8 (6.8) |
| ST-TEN10-009-FE-05 | TEN10-009.2, TEN10-009.3, TEN10-009.4, TEN10-009.8 | TC-TEN10-009-J02, TC-TEN10-009-E02, TC-TEN10-009-J03, TC-TEN10-009-E03, TC-TEN10-009-J04, TC-TEN10-009-E04, TC-TEN10-009-J08, TC-TEN10-009-E08 | `frontend/src/features/monitoring/components/ParameterStatusTable/` | S8 (6.8) |
| ST-TEN10-009-FE-06 | TEN10-009.2 | TC-TEN10-009-J02, TC-TEN10-009-E02 | `frontend/src/features/monitoring/components/StatusBadge/` | S8 (6.8) |
| ST-TEN10-009-FE-07 | C-TEN10-01 | TC-TEN10-009-C01 | `frontend/src/features/monitoring/services/accuracy.service.ts` | S8 (6.8) |
| ST-TEN10-009-FE-08 | - | - | `frontend/src/features/monitoring/hooks/useKpiParameters.ts` | S8 (6.8) |
| ST-TEN10-009-FE-09 | - | - | `frontend/src/features/monitoring/hooks/monitoring.keys.ts` | S8 (6.8) |
| ST-TEN10-009-FE-10 | - | - | `frontend/src/features/monitoring/schemas/accuracySchema.ts` | S8 (6.8) |
| ST-TEN10-009-FE-11 | - | - | `frontend/src/features/monitoring/types/accuracy.types.ts` | S8 (6.8) |
| ST-TEN10-009-FE-12 | - | - | `frontend/src/features/monitoring/index.ts` | S8 (6.8) |
| ST-TEN10-009-FE-13 | TEN10-009.1, TEN10-009.2, TEN10-009.3, TEN10-009.4, TEN10-009.5, TEN10-009.6, TEN10-009.7, TEN10-009.8, TEN10-009.9, C-TEN10-01 | TC-TEN10-009-E01, TC-TEN10-009-E02, TC-TEN10-009-E03, TC-TEN10-009-E04, TC-TEN10-009-E05, TC-TEN10-009-E06, TC-TEN10-009-E07, TC-TEN10-009-E08, TC-TEN10-009-E09, TC-TEN10-009-C01 | `frontend/tests/e2e/monitoring/accuracy-parameters.spec.ts` | S8 (6.8) |
| ST-TEN10-009-FE-14 | - | - | `frontend/tests/ux/accuracy-speed.ux.spec.ts` | S8 (6.8) |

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
| 1 | Appendix B point 1: the HF page shows weaker targets than FR-043 (the page prints the server's targets) | Point 1: The server prints the FR-043 targets; the HF numbers are illustrative; shown values would be Not met against them. | Open |
| 2 | Appendix B point 2: HF table value differs from the curve at the chosen threshold | Point 2: The table value is the curve value at the chosen threshold; one source (`EvaluationService`) feeds both. | Open |
| 3 | Appendix B point 3: source line worded as people and trials | Point 3: The source line is worded as number of people and trials from the run, not 200 pictures. | Open |
| 4 | Register DR-06 over the LLD: ST-TEN10-009-FE-02: LLD says 'New. File created by the first screen epic', the register gives 'Extend (created by EPIC-LGN-01; New if built first)' | {blue}The address map is part of the console base built first by EPIC-LGN-01.{/blue} | Decided by register DR-06 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-009 (14 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
