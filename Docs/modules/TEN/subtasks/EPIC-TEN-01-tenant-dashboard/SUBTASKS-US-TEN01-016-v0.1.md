# Sub-tasks US-TEN01-016 Tenant user reads the allowance meter

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-016** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-016 - Tenant user reads the allowance meter (FE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-06 |
| High-fidelity page | `HF-TEN-03-tenant-dashboard.html` states: main |
| Sub-tasks | 2 (closing the tests: ST-TEN01-016-FE-02) |
| Test cases | 2 named in section 2 (0 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-016-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-016-01 | AC-TEN-03-12 | Given the allowance meter, when the dashboard loads, then it shows checks so far against the monthly allowance using the usage figure of EPIC-TEN-08 (FR-010.1); the dashboard does not calculate usage itself. | TC-TEN01-016-J01, TC-TEN01-016-E01 | ST-TEN01-016-FE-02 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-016-FE-02) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-008-FE-03 | `ROUTES` (types) | used by ST-TEN01-016-FE-01, ST-TEN01-016-FE-02 |

Platform classes used, not rebuilt: Reuse MeterBar (EPIC-PLT-03).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-016-FE-02 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-016-FE-01 | none (behaviour tested by the callers) | MeterBar (component) |
| 3 | ST-TEN01-016-FE-02 (code part) | the cases are red; make them green | AllowanceMeter; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-016-FE-01 MeterBar (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/ui/MeterBar/MeterBar.tsx` - Reuse (built by EPIC-PLT-03; new if absent) |
| Classes and methods | MeterBar |
| What to do | Do not rebuild `MeterBar`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN01-008-FE-03, Reuse MeterBar (EPIC-PLT-03), ST-TEN01-016-FE-02 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.0 file table row ST-TEN01-016-FE-01 |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: part of the screen state(s) of this story; UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-016-FE-02 AllowanceMeter (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/components/AllowanceMeter/AllowanceMeter.tsx` - New (shared with EPIC-TEN-08) |
| Classes and methods | AllowanceMeter |
| What to do | Build the component `AllowanceMeter` (AllowanceMeter) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>LLD note: Used of allowance, unit shown (checks); the 80% warning is a suggestion. |
| Depends on | ST-TEN01-008-FE-03 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-016-{J01} in `frontend/src/features/usage/components/AllowanceMeter/AllowanceMeter.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN01-016-{E01} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); UX: UX-TEN03-main in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN01-016-FE-02 (Slice G - Panels, switch, export and states) |
| HF reference | `HF-TEN-03-tenant-dashboard.html`, screen TEN-03; block: Allowance card with meter and 80% note (state main); UX test ids: UX-TEN03-main |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (2 cases); the UX test of its states passes (UX-TEN03-main) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-016-FE-01 | supports the story | none of its own | `frontend/src/components/ui/MeterBar/MeterBar.tsx` | 6.0 Foundation (shared, thin) |
| ST-TEN01-016-FE-02 | AC-US-TEN01-016-01 | TC-TEN01-016-{J01, E01} | `frontend/src/features/usage/components/AllowanceMeter/AllowanceMeter.tsx` | 6.7 Slice G - Panels, switch, export and states |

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
| 1 | Unit of the allowance (checks or photos, Q-001) | {blue}Show the unit on the meter; the figure comes only from EPIC-TEN-08.{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
