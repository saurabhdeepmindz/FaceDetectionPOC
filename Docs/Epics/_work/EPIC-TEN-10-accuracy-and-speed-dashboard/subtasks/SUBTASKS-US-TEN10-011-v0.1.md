# Sub-tasks US-TEN10-011 Speed by step and live figures panel

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-011. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-011 Speed by step and live figures panel (FE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S9 (6.9); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 2 cards (ST-TEN10-011-FE-01 to ST-TEN10-011-FE-02) |
| Contracts | none owned; uses C-TEN10-03 |
| Test cases | 7 (0 security) |
| Test-pack card | ST-TEN10-011-FE-01 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-011.1 | AC-TEN-17-17 | {blue}Given the speed-by-step panel, when it is shown, then it gives the average time of decode, detect, live-person check, embed, search and record from the live check log, and their total (for example Total 186 ms on average).{/blue} | TC-TEN10-011-J01, TC-TEN10-011-E01 | ST-TEN10-011-FE-01, ST-TEN10-011-FE-02, ST-TEN10-010-FE-06 |
| TEN10-011.2 | AC-TEN-17-18 | {blue}Given the speed panel, when it is read, then it says that its figures are live.{/blue} | TC-TEN10-011-J02, TC-TEN10-011-E02 | ST-TEN10-011-FE-01, ST-TEN10-010-FE-06 |
| TEN10-011.3 | AC-TEN-17-08 | Given the live check log, when latency is shown on the panel, then the average and the p95 are written with their targets and the reference figures. | TC-TEN10-011-J03, TC-TEN10-011-E03 | ST-TEN10-011-FE-01, ST-TEN10-010-FE-06 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-03 | TC-TEN10-011-C03 | ST-TEN10-010-FE-06, ST-TEN10-011-FE-02 |

Tests of this story that live in a file of another card of the same slice: ST-TEN10-010-FE-06.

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
| 1 | ST-TEN10-011-FE-02 | TC-TEN10-011-J01, TC-TEN10-011-C03 | `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts`: useTelemetrySeries(metric, period, step, gate) (EPIC-TEN-01; reused ... |
| 2 | ST-TEN10-011-FE-01 | TC-TEN10-011-J01, TC-TEN10-011-E01, TC-TEN10-011-J02, TC-TEN10-011-E02, TC-TEN10-011-J03, TC-TEN10-011-E03 | `frontend/src/features/monitoring/components/StepTimeBar/`: StepTimeBar: six stage averages and the total, live label |

## 5. The sub-tasks

### ST-TEN10-011-FE-01 StepTimeBar: six stage averages and the total, live label

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/StepTimeBar/` (New; Shared with EPIC-TEN-01 and the audit log detail panel (all in `features/monitoring`)) |
| Classes and methods | `StepTimeBar`: six stage averages and the total, live label. Contract: C-TEN10-03 |
| What to do | 1. Create `frontend/src/features/monitoring/components/StepTimeBar/`.<br>2. Build the component `StepTimeBar`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S9, Charts (stories US-TEN10-010, 011), step 4: Read the `step_time` series: six averages and the total as the server sends them; the page adds nothing up.<br>4. This is the test-pack card of the story. The Playwright file is `frontend/tests/e2e/monitoring/accuracy-charts.spec.ts` of ST-TEN10-010-FE-06 (same slice); this card adds the cases of US-TEN10-011 to it.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-011-FE-02 (`useTelemetrySeries`); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-011-FE-01: TC-TEN10-011-J01, TC-TEN10-011-E01, TC-TEN10-011-J02, TC-TEN10-011-E02, TC-TEN10-011-J03, TC-TEN10-011-E03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), table `Steps: Charts (stories US-TEN10-010, 011)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, no run. UX test ids: UX-TEN17-01. |
| Done when | the tests named in Test first pass; every id of section 2 passes (TC-TEN10-011-J01, TC-TEN10-011-E01, TC-TEN10-011-J02, TC-TEN10-011-E02, TC-TEN10-011-J03, TC-TEN10-011-E03, TC-TEN10-011-C03); the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-011-FE-02 useTelemetrySeries

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts` (Reuse (EPIC-TEN-01), not in repo. Created by EPIC-TEN-01 US-TEN01-008; not in the repo) |
| Classes and methods | `useTelemetrySeries(metric, period, step, gate)` (EPIC-TEN-01; reused for `step_time`). Contract: C-TEN10-03 |
| What to do | 1. Do not rebuild `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>2. What this story needs from it: `useTelemetrySeries(metric, period, step, gate)` (EPIC-TEN-01; reused for `step_time`).<br>3. LLD S9, Charts (stories US-TEN10-010, 011), step 4: Read the `step_time` series: six averages and the total as the server sends them; the page adds nothing up.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-011-FE-01 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-011-FE-01: TC-TEN10-011-J01, TC-TEN10-011-C03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), table `Steps: Charts (stories US-TEN10-010, 011)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main, no evaluation run yet (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01, UX-TEN17-03. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN10-011-E01, TC-TEN10-011-E02, TC-TEN10-011-E03, TC-TEN10-011-C03. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-011-FE-01 | TEN10-011.1, TEN10-011.2, TEN10-011.3 | TC-TEN10-011-J01, TC-TEN10-011-E01, TC-TEN10-011-J02, TC-TEN10-011-E02, TC-TEN10-011-J03, TC-TEN10-011-E03 | `frontend/src/features/monitoring/components/StepTimeBar/` | S9 (6.9) |
| ST-TEN10-011-FE-02 | TEN10-011.1, C-TEN10-03 | TC-TEN10-011-J01, TC-TEN10-011-C03 | `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts` | S9 (6.9) |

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
| 1 | Appendix B point 9: chart scales and colours | Point 9: Route added to the structure doc; colours and scales fixed with the design system; status carries text and shape. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-011 (2 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
