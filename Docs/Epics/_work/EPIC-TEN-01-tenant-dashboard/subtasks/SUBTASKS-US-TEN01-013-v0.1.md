# Sub-tasks US-TEN01-013 Tenant user exports a panel as a CSV file

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-013** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-013 - Tenant user exports a panel as a CSV file (FE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-05 |
| High-fidelity page | `HF-TEN-03-tenant-dashboard.html` states: main, table-view |
| Sub-tasks | 2 (closing the tests: ST-TEN01-013-FE-01) |
| Test cases | 3 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-013-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-013-01 | AC-TEN-03-09 | Given a panel in table view, when the user chooses Export CSV, then a CSV file of exactly that table is downloaded, with the same rows, period and gate. | TC-TEN01-013-J01, TC-TEN01-013-E01 | ST-TEN01-013-FE-01, ST-TEN01-013-FE-02 |
| AC-US-TEN01-013-02 | AC-SEC-TEN-03-07 | Given repeated export requests beyond the stated rate or a period beyond the stated limit, when the server limits them, then the page shows the standard error and the user can try again later. | TC-TEN01-013-S01 | ST-TEN01-013-FE-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-013-FE-01) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-008-FE-03 | `ROUTES` (types) | used by ST-TEN01-013-FE-01 |
| ST-TEN01-008-FE-13 | `getKpis` (service file) | used by ST-TEN01-013-FE-02 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-013-FE-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-013-FE-02 | TC-TEN01-013-{J01, E01} | useSeriesExport (hook) |
| 3 | ST-TEN01-013-FE-01 (code part) | the cases are red; make them green | ExportCsvButton; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-013-FE-01 ExportCsvButton (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/ExportCsvButton/ExportCsvButton.tsx` - New (per DR-20 v0.2; Story AC-US-TEN01-017-01 says a Viewer may export CSV) |
| Classes and methods | ExportCsvButton |
| What to do | Register (DR-20 v0.2): a Viewer may export what it can see. The Export CSV button is shown to a Tenant Admin and to a Viewer; platform roles are refused by the server (403).<br>Build the component `ExportCsvButton` (ExportCsvButton) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Shows the 429 message with the retry time. |
| Depends on | ST-TEN01-008-FE-03 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-013-{J01} in `frontend/src/features/monitoring/components/ExportCsvButton/ExportCsvButton.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-013-{E01} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); TC-TEN01-013-{S01} in `backend/tests/security/test_story_013_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN03-main, UX-TEN03-table-view in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-013-FE-01 (Slice G - Panels, switch, export and states) |
| OWASP | A04 · AC-SEC-TEN-03-07 · proved by the security test TC-TEN01-013-S01 of this story (the security pack) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Export CSV button (state main, table-view); UX test ids: UX-TEN03-main, UX-TEN03-table-view |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (3 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-03-07` passes, and `@owasp A04 AC-SEC-TEN-03-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN03-main, UX-TEN03-table-view) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-013-FE-02 useSeriesExport (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useSeriesExport.ts` - New |
| Classes and methods | useSeriesExport |
| What to do | Create the hook `useSeriesExport` (useSeriesExport) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component. |
| Depends on | ST-TEN01-008-FE-13, ST-TEN01-013-FE-01 (the tests of the story, written first) |
| Test first | TC-TEN01-013-{J01, E01} in `frontend/src/features/monitoring/hooks/useSeriesExport.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-013-FE-02 (Slice G - Panels, switch, export and states) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main, UX-TEN03-table-view (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-013-FE-01 | AC-US-TEN01-013-01, AC-US-TEN01-013-02 | TC-TEN01-013-{J01, E01, S01} | `frontend/src/features/monitoring/components/ExportCsvButton/ExportCsvButton.tsx` | 6.7 Slice G - Panels, switch, export and states |
| ST-TEN01-013-FE-02 | AC-US-TEN01-013-01 | TC-TEN01-013-{J01, E01} | `frontend/src/features/monitoring/hooks/useSeriesExport.ts` | 6.7 Slice G - Panels, switch, export and states |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (when pass 2 exists, the card gains its file path). Until then build from the steps in the card.
- Test first: write the failing test of the card from the test-pack card, then the code.
- Update the LLD with the code in the same pull request; if code and LLD differ, the LLD is corrected first.
- Status values in the class block: `pseudo`, `elaborated`, `built`. A class with a security row is `built` only when its S test passes.
- Platform classes are reused, never copied (EPIC-SEC-01, EPIC-PLT-03, EPIC-LGN-01 as named in Depends on).
- No secret, name, image, template or token in any log line or test output.
- Where the LLD and the decision register differ, the register wins (it is named in the card).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-TEN01-013-FE-01: Story AC-US-TEN01-017-01 and the LLD say a Viewer may export CSV; DR-20 v0.2 agrees | {blue}Follow the register{/blue} | Register applies |
| 2 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |
| 3 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-07 (on ST-TEN01-013-FE-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 4 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 5 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
