# Sub-tasks US-TEN01-011 Tenant user reads the other panels of the FRD list

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-011** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-011 - Tenant user reads the other panels of the FRD list (FE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-04 |
| High-fidelity page | `HF-TEN-03-tenant-dashboard.html` states: main (panels not drawn) |
| Sub-tasks | 4 (closing the tests: ST-TEN01-011-FE-04) |
| Test cases | 2 named in section 2 (0 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-011-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}AC-US-TEN01-011-01{/blue} | AC-TEN-03-07 | {blue}Given FR-024.3 also names checks over time, spoofs stopped by reason, busiest minute (throughput) and server errors, when the dashboard is reviewed, then each is shown as a panel with a graph and a table view.{/blue} | TC-TEN01-011-J01, TC-TEN01-011-E01 | ST-TEN01-011-FE-01, ST-TEN01-011-FE-02, ST-TEN01-011-FE-03, ST-TEN01-011-FE-04 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-011-FE-04) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-008-FE-03 | `ROUTES` (types) | used by ST-TEN01-011-FE-01, ST-TEN01-011-FE-02, ST-TEN01-011-FE-03 and more |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-011-FE-04 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-011-FE-01 | TC-TEN01-011-{J01, E01} | ChecksOverTimePanel (component) |
| 3 | ST-TEN01-011-FE-02 | TC-TEN01-011-{J01, E01} | SpoofsByReasonPanel (component) |
| 4 | ST-TEN01-011-FE-03 | TC-TEN01-011-{J01, E01} | BusiestMinutePanel (component) |
| 5 | ST-TEN01-011-FE-04 (code part) | the cases are red; make them green | ServerErrorsPanel; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-011-FE-01 ChecksOverTimePanel (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/ChecksOverTimePanel/ChecksOverTimePanel.tsx` - New (panel not drawn in HF) |
| Classes and methods | ChecksOverTimePanel |
| What to do | Build the component `ChecksOverTimePanel` (ChecksOverTimePanel) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-011-FE-04 (the tests of the story, written first) |
| Test first | TC-TEN01-011-{J01, E01} in `frontend/src/features/monitoring/components/ChecksOverTimePanel/ChecksOverTimePanel.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-011-FE-01 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: part of the screen state(s) of this story; UX test ids: UX-TEN03-main-panels-not-drawn |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main-panels-not-drawn) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-011-FE-02 SpoofsByReasonPanel (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/SpoofsByReasonPanel/SpoofsByReasonPanel.tsx` - New (panel not drawn in HF) |
| Classes and methods | SpoofsByReasonPanel |
| What to do | Build the component `SpoofsByReasonPanel` (SpoofsByReasonPanel) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: metric reason filtered to spoof reasons. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-011-FE-04 (the tests of the story, written first) |
| Test first | TC-TEN01-011-{J01, E01} in `frontend/src/features/monitoring/components/SpoofsByReasonPanel/SpoofsByReasonPanel.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-011-FE-02 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: part of the screen state(s) of this story; UX test ids: UX-TEN03-main-panels-not-drawn |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main-panels-not-drawn) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-011-FE-03 BusiestMinutePanel (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/BusiestMinutePanel/BusiestMinutePanel.tsx` - New (panel not drawn in HF) |
| Classes and methods | BusiestMinutePanel |
| What to do | Build the component `BusiestMinutePanel` (BusiestMinutePanel) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: metric throughput. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-011-FE-04 (the tests of the story, written first) |
| Test first | TC-TEN01-011-{J01, E01} in `frontend/src/features/monitoring/components/BusiestMinutePanel/BusiestMinutePanel.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-011-FE-03 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: part of the screen state(s) of this story; UX test ids: UX-TEN03-main-panels-not-drawn |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main-panels-not-drawn) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-011-FE-04 ServerErrorsPanel (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/ServerErrorsPanel/ServerErrorsPanel.tsx` - New (panel not drawn in HF) |
| Classes and methods | ServerErrorsPanel |
| What to do | Build the component `ServerErrorsPanel` (ServerErrorsPanel) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: metric errors. |
| Depends on | ST-TEN01-008-FE-03 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-011-{J01} in `frontend/src/features/monitoring/components/ServerErrorsPanel/ServerErrorsPanel.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-011-{E01} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); UX: UX-TEN03-main-panels-not-drawn in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-011-FE-04 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: part of the screen state(s) of this story; UX test ids: UX-TEN03-main-panels-not-drawn |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (2 cases); the UX test of its states passes (UX-TEN03-main-panels-not-drawn) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-011-FE-01 | AC-US-TEN01-011-01 | TC-TEN01-011-{J01, E01} | `frontend/src/features/monitoring/components/ChecksOverTimePanel/ChecksOverTimePanel.tsx` | 6.7 Slice G - Panels, switch, export and states |
| ST-TEN01-011-FE-02 | AC-US-TEN01-011-01 | TC-TEN01-011-{J01, E01} | `frontend/src/features/monitoring/components/SpoofsByReasonPanel/SpoofsByReasonPanel.tsx` | 6.7 Slice G - Panels, switch, export and states |
| ST-TEN01-011-FE-03 | AC-US-TEN01-011-01 | TC-TEN01-011-{J01, E01} | `frontend/src/features/monitoring/components/BusiestMinutePanel/BusiestMinutePanel.tsx` | 6.7 Slice G - Panels, switch, export and states |
| ST-TEN01-011-FE-04 | AC-US-TEN01-011-01 | TC-TEN01-011-{J01, E01} | `frontend/src/features/monitoring/components/ServerErrorsPanel/ServerErrorsPanel.tsx` | 6.7 Slice G - Panels, switch, export and states |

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
| 1 | The four panels are not drawn in the HF page (B-02) | {blue}Build them in the same PanelCard; UX case `UX-TEN03-main-panels-not-drawn` is checked against the drawn design after review.{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
