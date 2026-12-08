# Sub-tasks US-TEN10-013 No evaluation run yet and evaluation older than 90 days

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-013. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-013 No evaluation run yet and evaluation older than 90 days (FE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S11 (6.11); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 3 cards (ST-TEN10-013-FE-01 to ST-TEN10-013-FE-03) |
| Contracts | none owned; uses C-TEN10-01, C-TEN10-02 |
| Test cases | 6 (0 security) |
| Test-pack card | ST-TEN10-013-FE-03 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-013.1 | AC-TEN-17-10 | Given no evaluation run has been stored for the tenant, when the page opens, then it shows No evaluation run yet, shows no accuracy figure and no status for FAR, FRR, APCER or BPCER, says ABC supplies the pictures before go-live, and still shows the live speed panel. | TC-TEN10-013-J01, TC-TEN10-013-E01 | ST-TEN10-013-FE-01, ST-TEN10-013-FE-03 |
| TEN10-013.2 | AC-TEN-17-12 | Given the latest run is older than 90 days, when the page opens, then a banner states the run date and asks for a new measurement every quarter and after any model change, and the figures of that run stay visible. | TC-TEN10-013-J02, TC-TEN10-013-E02 | ST-TEN10-013-FE-02, ST-TEN10-013-FE-03 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-01 | TC-TEN10-013-C01 | ST-TEN10-013-FE-03 |
| C-TEN10-02 | TC-TEN10-013-C02 | ST-TEN10-013-FE-03 |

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
| 1 | ST-TEN10-013-FE-03 | TC-TEN10-013-E01, TC-TEN10-013-E02, TC-TEN10-013-C01, TC-TEN10-013-C02 | the test file `frontend/tests/e2e/monitoring/accuracy-states.spec.ts` itself (red) |
| 2 | ST-TEN10-013-FE-01 | TC-TEN10-013-J01, TC-TEN10-013-E01 | `frontend/src/features/monitoring/components/NoEvaluationState/`: NoEvaluationState: No evaluation run yet; no accuracy figure and no ... |
| 3 | ST-TEN10-013-FE-02 | TC-TEN10-013-J02, TC-TEN10-013-E02 | `frontend/src/features/monitoring/components/EvaluationAgeBanner/`: EvaluationAgeBanner: run date, new measurement every quarter and ... |

## 5. The sub-tasks

### ST-TEN10-013-FE-01 NoEvaluationState: No evaluation run yet; no accuracy figure and no ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/NoEvaluationState/` (New) |
| Classes and methods | `NoEvaluationState`: No evaluation run yet; no accuracy figure and no status; speed panel stays. Contract: C-TEN10-01, C-TEN10-02 |
| What to do | 1. Create `frontend/src/features/monitoring/components/NoEvaluationState/`.<br>2. Build the component `NoEvaluationState`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S11, AccuracySpeedPage, step 1: No run for the tenant: show `NoEvaluationState` (no accuracy figure, no status for FAR, FRR, APCER, BPCER, ABC supplies the pictures before go-live); keep the live speed panel.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-011-FE-01 (`StepTimeBar`); ST-TEN10-013-FE-03 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-013-FE-03: TC-TEN10-013-J01, TC-TEN10-013-E01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: States of `AccuracySpeedPage` (stories US-TEN10-013, 014)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): no evaluation run yet. UX test ids: UX-TEN17-03. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-013-FE-02 EvaluationAgeBanner: run date, new measurement every quarter and ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/EvaluationAgeBanner/` (New) |
| Classes and methods | `EvaluationAgeBanner`: run date, new measurement every quarter and after any model change (no button; the team runs it). Contract: C-TEN10-01, C-TEN10-02 |
| What to do | 1. Create `frontend/src/features/monitoring/components/EvaluationAgeBanner/`.<br>2. Build the component `EvaluationAgeBanner`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S11, AccuracySpeedPage, step 2: Run older than 90 days: show the banner with the run date; the figures of that run stay.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-013-FE-03 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-013-FE-03: TC-TEN10-013-J02, TC-TEN10-013-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: States of `AccuracySpeedPage` (stories US-TEN10-013, 014)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): evaluation older than 90 days. UX test ids: UX-TEN17-04. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN10-013-J02, TC-TEN10-013-E02. |

### ST-TEN10-013-FE-03 accuracy-states.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/monitoring/accuracy-states.spec.ts` (New) |
| Classes and methods | Playwright: no run, old run, Viewer notice and no change control, refusals, session end. Contract: C-TEN10-01, C-TEN10-02 |
| What to do | 1. Create `frontend/tests/e2e/monitoring/accuracy-states.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: no run, old run, Viewer notice and no change control, refusals, session end.<br>3. Name each case with its id: TC-TEN10-013-E01, TC-TEN10-013-E02, TC-TEN10-013-C01, TC-TEN10-013-C02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-013-E01, TC-TEN10-013-E02, TC-TEN10-013-C01, TC-TEN10-013-C02. Pack card: ST-TEN10-013-FE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), file table row ST-TEN10-013-FE-03 |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): no evaluation run yet, evaluation older than 90 days (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-03, UX-TEN17-04. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-013-J01, TC-TEN10-013-E01, TC-TEN10-013-J02, TC-TEN10-013-E02, TC-TEN10-013-C01, TC-TEN10-013-C02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-013-FE-01 | TEN10-013.1 | TC-TEN10-013-J01, TC-TEN10-013-E01 | `frontend/src/features/monitoring/components/NoEvaluationState/` | S11 (6.11) |
| ST-TEN10-013-FE-02 | TEN10-013.2 | TC-TEN10-013-J02, TC-TEN10-013-E02 | `frontend/src/features/monitoring/components/EvaluationAgeBanner/` | S11 (6.11) |
| ST-TEN10-013-FE-03 | TEN10-013.1, TEN10-013.2, C-TEN10-01, C-TEN10-02 | TC-TEN10-013-E01, TC-TEN10-013-E02, TC-TEN10-013-C01, TC-TEN10-013-C02 | `frontend/tests/e2e/monitoring/accuracy-states.spec.ts` | S11 (6.11) |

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
| 1 | Appendix B point 4: no console control to start a measurement; the team runs it (the HF banner says Run a new measurement) | Point 4: No console control to start a run; `EvaluationAgeBanner` says the team runs it each quarter and after a model change. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-013 (3 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
