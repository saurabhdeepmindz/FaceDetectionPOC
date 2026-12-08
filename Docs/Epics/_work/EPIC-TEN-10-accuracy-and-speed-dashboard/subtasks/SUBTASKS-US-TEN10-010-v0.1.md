# Sub-tasks US-TEN10-010 Threshold curve and spoof-check curve

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-010. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-010 Threshold curve and spoof-check curve (FE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S9 (6.9); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 6 cards (ST-TEN10-010-FE-01 to ST-TEN10-010-FE-06) |
| Contracts | none owned; uses C-TEN10-02 |
| Test cases | 8 (1 security) |
| Test-pack card | ST-TEN10-010-FE-06 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-010.1 | AC-TEN-17-13 | {blue}Given a run, when the threshold curve is drawn, then FAR and FRR are drawn against the match threshold and the chosen threshold in force for the tenant is marked (0.42 in the page).{/blue} | TC-TEN10-010-J01, TC-TEN10-010-E01 | ST-TEN10-010-FE-01, ST-TEN10-010-FE-02, ST-TEN10-010-FE-03, ST-TEN10-010-FE-06 |
| TEN10-010.2 | AC-TEN-17-14 | {blue}Given a run, when the spoof curve is drawn, then APCER and BPCER are drawn against the live-person score.{/blue} | TC-TEN10-010-J02, TC-TEN10-010-E02 | ST-TEN10-010-FE-01, ST-TEN10-010-FE-02, ST-TEN10-010-FE-03, ST-TEN10-010-FE-06 |
| TEN10-010.3 | AC-TEN-17-18 | {blue}Given a curve panel, when it is read, then it says that its figure is measured and gives the run date and size.{/blue} | TC-TEN10-010-J03, TC-TEN10-010-E03 | ST-TEN10-010-FE-01, ST-TEN10-010-FE-03, ST-TEN10-010-FE-06 |
| TEN10-010.4 | AC-SEC-TEN-17-16 | Given the chart library added for the graphs (Recharts, MIT), when the build runs, then it comes only from the approved registry, is locked in the lock file, is in the bill of materials, and critical and high findings with a fix stop the build. | TC-TEN10-010-S01 | ST-TEN10-010-FE-06 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-02 | TC-TEN10-010-C02 | ST-TEN10-010-FE-03, ST-TEN10-010-FE-06 |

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
| 1 | ST-TEN10-010-FE-06 | TC-TEN10-010-E01, TC-TEN10-010-E02, TC-TEN10-010-E03, TC-TEN10-010-S01, TC-TEN10-010-C02 | the test file `frontend/tests/e2e/monitoring/accuracy-charts.spec.ts` itself (red) |
| 2 | ST-TEN10-010-FE-04 | smoke case | `frontend/package.json`: dependency recharts (MIT) from the approved registry |
| 3 | ST-TEN10-010-FE-05 | smoke case | `frontend/package-lock.json`: lock file entry for recharts and its tree (name of the lock file ... |
| 4 | ST-TEN10-010-FE-03 | TC-TEN10-010-J01, TC-TEN10-010-J02, TC-TEN10-010-J03, TC-TEN10-010-C02 | `frontend/src/features/monitoring/hooks/useKpiEvaluations.ts`: useKpiEvaluations(runId, gate) |
| 5 | ST-TEN10-010-FE-01 | TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02, TC-TEN10-010-J03, TC-TEN10-010-E03 | `frontend/src/features/monitoring/components/ThresholdCurveChart/`: ThresholdCurveChart: FAR and FRR against the match threshold, chosen ... |
| 6 | ST-TEN10-010-FE-02 | TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02 | `frontend/src/features/monitoring/components/SpoofCurveChart/`: SpoofCurveChart: APCER and BPCER against the live-person score |

## 5. The sub-tasks

### ST-TEN10-010-FE-01 ThresholdCurveChart: FAR and FRR against the match threshold, chosen ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/ThresholdCurveChart/` (New) |
| Classes and methods | `ThresholdCurveChart`: FAR and FRR against the match threshold, chosen threshold marked, measured-run label. Contract: C-TEN10-02 |
| What to do | 1. Create `frontend/src/features/monitoring/components/ThresholdCurveChart/`.<br>2. Build the component `ThresholdCurveChart`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S9, Charts (stories US-TEN10-010, 011), step 1: Read the evaluations reply: curve points and the chosen threshold; draw FAR and FRR against the match threshold with the chosen value marked.<br>4. LLD S9, Charts (stories US-TEN10-010, 011), step 5: Colours and chart scales are open (Appendix B point 9): text labels and a table view carry the meaning, not colour.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-010-FE-03 (`useKpiEvaluations`); ST-TEN10-010-FE-02 (`SpoofCurveChart`); ST-TEN10-010-FE-06 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-010-FE-06: TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02, TC-TEN10-010-J03, TC-TEN10-010-E03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), table `Steps: Charts (stories US-TEN10-010, 011)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main. UX test ids: UX-TEN17-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-010-FE-02 SpoofCurveChart: APCER and BPCER against the live-person score

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/SpoofCurveChart/` (New) |
| Classes and methods | `SpoofCurveChart`: APCER and BPCER against the live-person score. Contract: C-TEN10-02 |
| What to do | 1. Create `frontend/src/features/monitoring/components/SpoofCurveChart/`.<br>2. Build the component `SpoofCurveChart`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S9, Charts (stories US-TEN10-010, 011), step 2: Draw APCER and BPCER against the live-person score.<br>4. LLD S9, Charts (stories US-TEN10-010, 011), step 5: Colours and chart scales are open (Appendix B point 9): text labels and a table view carry the meaning, not colour.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-010-FE-01 (`ThresholdCurveChart`); ST-TEN10-010-FE-06 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-010-FE-06: TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), table `Steps: Charts (stories US-TEN10-010, 011)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main. UX test ids: UX-TEN17-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-010-FE-03 useKpiEvaluations

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useKpiEvaluations.ts` (New) |
| Classes and methods | `useKpiEvaluations(runId, gate)`. Contract: C-TEN10-02 |
| What to do | 1. Create `frontend/src/features/monitoring/hooks/useKpiEvaluations.ts`.<br>2. Add the hook `useKpiEvaluations` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S9, Charts (stories US-TEN10-010, 011), step 1: Read the evaluations reply: curve points and the chosen threshold; draw FAR and FRR against the match threshold with the chosen value marked.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-010-FE-06 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-010-FE-06: TC-TEN10-010-J01, TC-TEN10-010-J02, TC-TEN10-010-J03, TC-TEN10-010-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), table `Steps: Charts (stories US-TEN10-010, 011)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN10-010-E01, TC-TEN10-010-E02, TC-TEN10-010-E03, TC-TEN10-010-C02. |

### ST-TEN10-010-FE-04 dependency recharts from the approved registry

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/package.json` (New; No manifest in the repo yet (the front end scaffold has `src`, `tests`, `tokens` only)) |
| Classes and methods | dependency `recharts` (MIT) from the approved registry |
| What to do | 1. Create `frontend/package.json`.<br>2. Add the dependency entry the LLD names, from the approved registry only; commit the lock file and update the bill of materials.<br>3. The LLD gives no separate steps for this file: build what the file row says (dependency `recharts` (MIT) from the approved registry).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-010-FE-06 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-010-FE-06; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), file table row ST-TEN10-010-FE-04 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-010-FE-05 lock file entry for recharts and its tree

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/package-lock.json` (New; Not in the repo) |
| Classes and methods | lock file entry for `recharts` and its tree (name of the lock file follows the package manager chosen) |
| What to do | 1. Create `frontend/package-lock.json`.<br>2. Add the dependency entry the LLD names, from the approved registry only; commit the lock file and update the bill of materials.<br>3. The LLD gives no separate steps for this file: build what the file row says (lock file entry for `recharts` and its tree (name of the lock file follows the package manager chosen)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-010-FE-06 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-010-FE-06; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), file table row ST-TEN10-010-FE-05 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-010-FE-06 accuracy-charts.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/monitoring/accuracy-charts.spec.ts` (New) |
| Classes and methods | Playwright: both curves, chosen threshold marked, run label; speed by step with total; speed panel stays without a run. Contract: C-TEN10-02, C-TEN10-03 |
| What to do | 1. Create `frontend/tests/e2e/monitoring/accuracy-charts.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: both curves, chosen threshold marked, run label; speed by step with total; speed panel stays without a run.<br>3. Name each case with its id: TC-TEN10-010-E01, TC-TEN10-010-E02, TC-TEN10-010-E03, TC-TEN10-010-S01, TC-TEN10-010-C02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-010-E01, TC-TEN10-010-E02, TC-TEN10-010-E03, TC-TEN10-010-S01, TC-TEN10-010-C02. Pack card: ST-TEN10-010-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), file table row ST-TEN10-010-FE-06 |
| OWASP | A06 · AC-SEC-TEN-17-16 · proves the control built in ST-TEN10-008-IN-01: Recharts comes only from the approved registry, is in the lock file and the bill of materials; critical and high findings with a fix stop the build |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, table view (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-02. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02, TC-TEN10-010-J03, TC-TEN10-010-E03, TC-TEN10-010-S01, TC-TEN10-010-C02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-010-FE-01 | TEN10-010.1, TEN10-010.2, TEN10-010.3 | TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02, TC-TEN10-010-J03, TC-TEN10-010-E03 | `frontend/src/features/monitoring/components/ThresholdCurveChart/` | S9 (6.9) |
| ST-TEN10-010-FE-02 | TEN10-010.1, TEN10-010.2 | TC-TEN10-010-J01, TC-TEN10-010-E01, TC-TEN10-010-J02, TC-TEN10-010-E02 | `frontend/src/features/monitoring/components/SpoofCurveChart/` | S9 (6.9) |
| ST-TEN10-010-FE-03 | TEN10-010.1, TEN10-010.2, TEN10-010.3, C-TEN10-02 | TC-TEN10-010-J01, TC-TEN10-010-J02, TC-TEN10-010-J03, TC-TEN10-010-C02 | `frontend/src/features/monitoring/hooks/useKpiEvaluations.ts` | S9 (6.9) |
| ST-TEN10-010-FE-04 | - | - | `frontend/package.json` | S9 (6.9) |
| ST-TEN10-010-FE-05 | - | - | `frontend/package-lock.json` | S9 (6.9) |
| ST-TEN10-010-FE-06 | TEN10-010.1, TEN10-010.2, TEN10-010.3, TEN10-010.4, C-TEN10-02 | TC-TEN10-010-E01, TC-TEN10-010-E02, TC-TEN10-010-E03, TC-TEN10-010-S01, TC-TEN10-010-C02 | `frontend/tests/e2e/monitoring/accuracy-charts.spec.ts` | S9 (6.9) |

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
| 1 | Appendix B point 2: HF curve and table disagree at the chosen threshold | Point 2: The table value is the curve value at the chosen threshold; one source (`EvaluationService`) feeds both. | Open |
| 2 | Appendix B point 9: colours and chart scales are open | Point 9: Route added to the structure doc; colours and scales fixed with the design system; status carries text and shape. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-010 (6 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
