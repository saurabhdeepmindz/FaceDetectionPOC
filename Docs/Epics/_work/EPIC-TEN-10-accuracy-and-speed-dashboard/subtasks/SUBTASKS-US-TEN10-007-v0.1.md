# Sub-tasks US-TEN10-007 Same graph/table switch and CSV rules as the Tenant Dashboard

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-007. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-007 Same graph/table switch and CSV rules as the Tenant Dashboard (INT) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S7 (6.7); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 1 cards (ST-TEN10-007-IN-01 to ST-TEN10-007-IN-01) |
| Contracts | none owned; uses none |
| Test cases | 4 (0 security) |
| Test-pack card | ST-TEN10-007-IN-01 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-007.1 | AC-TEN-17-15 | {blue}Given the Tenant Dashboard (EPIC-TEN-01) and this dashboard (TEN-17), when the reader presses Table and then Graph on each, then the same switch behaves the same and every panel shows the same numbers as a table.{/blue} | TC-TEN10-007-P01, TC-TEN10-007-E01 | ST-TEN10-007-IN-01 |
| TEN10-007.2 | AC-TEN-17-16 | {blue}Given a table view on both dashboards, when the reader presses Export CSV, then the file rules (columns, headers, neutralised cells) are the same and its values equal those on the page.{/blue} | TC-TEN10-007-P02, TC-TEN10-007-E02 | ST-TEN10-007-IN-01 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| none beyond the story's own cards | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-007-IN-01 | TC-TEN10-007-P01, TC-TEN10-007-E01, TC-TEN10-007-P02, TC-TEN10-007-E02 | the test file `frontend/tests/e2e/monitoring/switch-and-csv-both-dashboards.spec.ts` itself (red) |

## 5. The sub-tasks

### ST-TEN10-007-IN-01 switch-and-csv-both-dashboards.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/monitoring/switch-and-csv-both-dashboards.spec.ts` (New) |
| Classes and methods | Playwright: Table, Graph, Export CSV on TEN-01 and TEN-17 give the same behaviour and file rules. Contract: C-TEN10-04 |
| What to do | 1. Create `frontend/tests/e2e/monitoring/switch-and-csv-both-dashboards.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: Table, Graph, Export CSV on TEN-01 and TEN-17 give the same behaviour and file rules.<br>3. Name each case with its id: TC-TEN10-007-P01, TC-TEN10-007-E01, TC-TEN10-007-P02, TC-TEN10-007-E02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/, docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-007-P01, TC-TEN10-007-E01, TC-TEN10-007-P02, TC-TEN10-007-E02. Pack card: ST-TEN10-007-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), file table row ST-TEN10-007-IN-01 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-007-P01, TC-TEN10-007-E01, TC-TEN10-007-P02, TC-TEN10-007-E02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-007-IN-01 | TEN10-007.1, TEN10-007.2 | TC-TEN10-007-P01, TC-TEN10-007-E01, TC-TEN10-007-P02, TC-TEN10-007-E02 | `frontend/tests/e2e/monitoring/switch-and-csv-both-dashboards.spec.ts` | S7 (6.7) |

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
| 1 | EPIC-TEN-01 owns FR-024.5 and the shared components (Appendix B point 10); the Tenant Dashboard story ids are TBD-Future until that story set is final | Point 10: Switch and CSV are built once and tested on both screens (S7). Shared files with EPIC-TEN-01 (S4, S10); story ids of TEN-01 are filled in when its story set is final. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-007 (1 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
