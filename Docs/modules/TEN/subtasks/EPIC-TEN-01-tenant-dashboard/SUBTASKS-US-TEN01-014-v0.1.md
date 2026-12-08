# Sub-tasks US-TEN01-014 Tenant user sees 'No checks yet' with a link to API Keys

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-014** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-014 - Tenant user sees 'No checks yet' with a link to API Keys (FE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-03 |
| High-fidelity page | `HF-TEN-03-tenant-dashboard.html` states: no-data-yet |
| Sub-tasks | 2 (closing the tests: ST-TEN01-014-FE-02) |
| Test cases | 2 named in section 2 (0 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-014-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-014-01 | AC-TEN-03-10 | Given the tenant has made no check yet, when the dashboard opens, then it shows 'No checks yet' with a button to API Keys instead of empty graphs. | TC-TEN01-014-J01, TC-TEN01-014-E01 | ST-TEN01-014-FE-01, ST-TEN01-014-FE-02 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-014-FE-02) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-008-FE-03 | `ROUTES` (types) | used by ST-TEN01-014-FE-01, ST-TEN01-014-FE-02 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-014-FE-02 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-014-FE-01 | TC-TEN01-014-{J01, E01} | EmptyState (component) |
| 3 | ST-TEN01-014-FE-02 (code part) | the cases are red; make them green | NoDataYetPanel; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-014-FE-01 EmptyState (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/EmptyState/EmptyState.tsx` - New (built here, DR-06) (per DR-06; LLD says Reuse (built by EPIC-PLT-03; new if absent)) |
| Classes and methods | EmptyState |
| What to do | Register (DR-06): DR-06: EPIC-TEN-01 builds EmptyState (title, text, action slot). EPIC-PLT-03 and EPIC-TEN-02 reuse it.<br>Build the component `EmptyState` (EmptyState) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-014-FE-02 (the tests of the story, written first) |
| Test first | TC-TEN01-014-{J01, E01} in `frontend/src/components/console/EmptyState/EmptyState.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-014-FE-01 (Foundation (shared, thin)) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: part of the screen state(s) of this story; UX test ids: UX-TEN03-no-data-yet |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-no-data-yet) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-014-FE-02 NoDataYetPanel (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/NoDataYetPanel/NoDataYetPanel.tsx` - New |
| Classes and methods | NoDataYetPanel |
| What to do | Note: The Go to API Keys button goes to ROUTES.apiKeys. Until EPIC-TEN-05 exists that address shows the shared Coming soon placeholder; EPIC-TEN-05's card says it replaces the Coming soon page of API Keys.<br>Build the component `NoDataYetPanel` (NoDataYetPanel) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Uses EmptyState; Go to API Keys (EPIC-TEN-05). |
| Depends on | ST-TEN01-014-FE-01, ST-TEN01-008-FE-03 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-014-{J01} in `frontend/src/features/monitoring/components/NoDataYetPanel/NoDataYetPanel.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-014-{E01} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); UX: UX-TEN03-no-data-yet in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-014-FE-02 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: No checks yet and Go to API Keys (state no-data-yet); UX test ids: UX-TEN03-no-data-yet |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (2 cases); the UX test of its states passes (UX-TEN03-no-data-yet) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-014-FE-01 | AC-US-TEN01-014-01 | TC-TEN01-014-{J01, E01} | `frontend/src/components/console/EmptyState/EmptyState.tsx` | 6.0 Foundation (shared, thin) |
| ST-TEN01-014-FE-02 | AC-US-TEN01-014-01 | TC-TEN01-014-{J01, E01} | `frontend/src/features/monitoring/components/NoDataYetPanel/NoDataYetPanel.tsx` | 6.7 Slice G - Panels, switch, export and states |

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
| 1 | ST-TEN01-014-FE-01: LLD says Reuse (built by EPIC-PLT-03; new if absent); the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | The Go to API Keys link points to a page built later (EPIC-TEN-05); the skill asks for a Coming soon card but ids are fixed | {blue}Link to the shared Coming soon placeholder inside the NoDataYetPanel card; EPIC-TEN-05's card says 'replaces the Coming soon page of API Keys'.{/blue} | Open |
| 3 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 4 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
