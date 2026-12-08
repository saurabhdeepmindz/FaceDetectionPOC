# Sub-tasks US-TEN01-009 Tenant user reads the outcome mix and the refusals by reason

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-009** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-009 - Tenant user reads the outcome mix and the refusals by reason (FE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-04 |
| High-fidelity page | `HF-TEN-03-tenant-dashboard.html` states: main |
| Sub-tasks | 3 (closing the tests: ST-TEN01-009-FE-02) |
| Test cases | 3 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-009-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-009-01 | AC-TEN-03-05 | Given checks exist in the period, when the panels load, then the outcome mix shows the shares verified, spoof blocked, passers-by filtered and no match adding up to 100%, and refusals by reason show the share per reason code. | TC-TEN01-009-J01, TC-TEN01-009-E01 | ST-TEN01-009-FE-01, ST-TEN01-009-FE-02, ST-TEN01-009-FE-03 |
| {blue}AC-US-TEN01-009-02{/blue} | AC-SEC-TEN-03-05 | {blue}Given a reason text that contains markup, quotes or a leading = + - @, when it is shown on the dashboard, then it is shown as plain text.{/blue} | TC-TEN01-009-S01 | ST-TEN01-009-FE-02 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-009-FE-02) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-008-FE-03 | `ROUTES` (types) | used by ST-TEN01-009-FE-01, ST-TEN01-009-FE-02 |
| ST-TEN01-008-FE-13 | `getKpis` (service file) | used by ST-TEN01-009-FE-03 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-009-FE-02 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-009-FE-03 | TC-TEN01-009-{J01, E01} | useTelemetrySeries (hook) |
| 3 | ST-TEN01-009-FE-01 | TC-TEN01-009-{J01, E01} | OutcomeMixDonut (component) |
| 4 | ST-TEN01-009-FE-02 (code part) | the cases are red; make them green | RefusalsByReasonList; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-009-FE-01 OutcomeMixDonut (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/OutcomeMixDonut/OutcomeMixDonut.tsx` - New |
| Classes and methods | OutcomeMixDonut |
| What to do | Build the component `OutcomeMixDonut` (OutcomeMixDonut) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Verified, passers-by filtered, no match, spoof blocked; contrast AA, light and dark. |
| Depends on | ST-TEN01-008-FE-03, ST-TEN01-009-FE-02 (the tests of the story, written first) |
| Test first | TC-TEN01-009-{J01, E01} in `frontend/src/features/monitoring/components/OutcomeMixDonut/OutcomeMixDonut.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-009-FE-01 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Outcome mix donut (state main); UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-009-FE-02 RefusalsByReasonList (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/RefusalsByReasonList/RefusalsByReasonList.tsx` - New |
| Classes and methods | RefusalsByReasonList |
| What to do | Build the component `RefusalsByReasonList` (RefusalsByReasonList) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Reason code as plain text. |
| Depends on | ST-TEN01-008-FE-03 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-009-{J01} in `frontend/src/features/monitoring/components/RefusalsByReasonList/RefusalsByReasonList.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-009-{E01} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); TC-TEN01-009-{S01} in `backend/tests/security/test_story_009_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN03-main in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-009-FE-02 (Slice G - Panels, switch, export and states) |
| OWASP | A03 · AC-SEC-TEN-03-05 · proved by the security test TC-TEN01-009-S01 of this story (the security pack) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Refusals by reason bars (state main); UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (3 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-03-05` passes, and `@owasp A03 AC-SEC-TEN-03-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-009-FE-03 useTelemetrySeries (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts` - New |
| Classes and methods | useTelemetrySeries |
| What to do | Create the hook `useTelemetrySeries` (useTelemetrySeries) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component.<br>LLD note: One call per metric; graph and table share the reply. |
| Depends on | ST-TEN01-008-FE-13, ST-TEN01-009-FE-02 (the tests of the story, written first) |
| Test first | TC-TEN01-009-{J01, E01} in `frontend/src/features/monitoring/hooks/useTelemetrySeries.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-009-FE-03 (Slice G - Panels, switch, export and states) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN03-main (`HF-TEN-03-tenant-dashboard.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-009-FE-01 | AC-US-TEN01-009-01 | TC-TEN01-009-{J01, E01} | `frontend/src/features/monitoring/components/OutcomeMixDonut/OutcomeMixDonut.tsx` | 6.7 Slice G - Panels, switch, export and states |
| ST-TEN01-009-FE-02 | AC-US-TEN01-009-01, AC-US-TEN01-009-02 | TC-TEN01-009-{J01, E01, S01} | `frontend/src/features/monitoring/components/RefusalsByReasonList/RefusalsByReasonList.tsx` | 6.7 Slice G - Panels, switch, export and states |
| ST-TEN01-009-FE-03 | AC-US-TEN01-009-01 | TC-TEN01-009-{J01, E01} | `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts` | 6.7 Slice G - Panels, switch, export and states |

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
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-05 (on ST-TEN01-009-FE-02). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
