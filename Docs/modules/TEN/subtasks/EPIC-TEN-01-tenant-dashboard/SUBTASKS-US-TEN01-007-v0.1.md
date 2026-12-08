# Sub-tasks US-TEN01-007 Allowance figure of the month comes from the tenant usage view

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-007** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-007 - Allowance figure of the month comes from the tenant usage view (INT) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-06 |
| High-fidelity page | not a screen story |
| Sub-tasks | 1 (closing the tests: ST-TEN01-007-IN-01) |
| Test cases | 2 named in section 2 (0 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-007-<letter><nn>`. Letters for this INT story: P (API, pytest) and E (journey); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-007-01 | AC-TEN-03-12 | Given the allowance meter, when the dashboard loads, then it shows checks so far against the monthly allowance using the usage figure of EPIC-TEN-08 (FR-010.1); the dashboard does not calculate usage itself. | TC-TEN01-007-P01, TC-TEN01-007-E01 | ST-TEN01-007-IN-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-007-IN-01) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-008-FE-13 | `getKpis` (service file) | used by ST-TEN01-007-IN-01 |

Stand-ins named in the LLD for this story: ST-TEN01-007-IN-01 (Reuse (owned by EPIC-TEN-08); stand-in returns no data if the route is missing).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-007-IN-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-007-IN-01 (code part) | the cases are red; make them green | useTenantUsage; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-007-IN-01 useTenantUsage (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/usage/hooks/useTenantUsage.ts` - Reuse (owned by EPIC-TEN-08); stand-in returns no data if the route is missing (per DR-02) |
| Classes and methods | useTenantUsage |
| What to do | Register (DR-02): DR-02: `GET /admin/v1/usage` is one route with two scopes by role; this hook calls the tenant scope owned by EPIC-TEN-08.<br>Do not rebuild `useTenantUsage`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit.<br>LLD note: Reference-only contract; the meter hides until the call works. |
| Depends on | ST-TEN01-008-FE-13 |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.5 file table row ST-TEN01-007-IN-01 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-007-IN-01 | AC-US-TEN01-007-01 | TC-TEN01-007-{P01, E01} | `frontend/src/features/usage/hooks/useTenantUsage.ts` | 6.5 Slice E - Allowance figure |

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
| 1 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 2 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
