# Sub-tasks US-TEN04-012 Test pack: role rules and tenant separation of sites and groups (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-012 Test pack: role rules and tenant separation of sites and groups (INT) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.11); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 2 |
| Criteria | 6 (2 functional, 4 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-012-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair P (API) and E (journey); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-012-A1 | AC-TEN-11-09 | Given two tenants, when each lists sites and groups, then each sees only its own entries. | TC-TEN04-012-P01, TC-TEN04-012-E01 | ST-TEN04-012-IN-01, ST-TEN04-012-IN-02 |
| TEN04-012-A2 | AC-TEN-11-11 | Given a Viewer, when add, rename and deactivate are called directly, then each is refused. | TC-TEN04-012-P02, TC-TEN04-012-E02 | ST-TEN04-012-IN-01, ST-TEN04-012-IN-02 |
| TEN04-012-A3 | AC-SEC-TEN-11-01 | Given a Viewer, when add, rename and deactivate are called directly, then each is refused with a security-log entry. | TC-TEN04-012-S01 | ST-TEN04-012-IN-01 |
| TEN04-012-A4 | AC-SEC-TEN-11-02 | Given a user of tenant A, when identifiers of tenant B are sent in rename and deactivate, then nothing of tenant B changes or is returned. | TC-TEN04-012-S02 | ST-TEN04-012-IN-01 |
| TEN04-012-A5 | AC-SEC-TEN-11-04 | Given a call with no valid sign-in, when it lists or changes sites and groups, then it is refused and returns nothing. | TC-TEN04-012-S03 | ST-TEN04-012-IN-01 |
| TEN04-012-A6 | AC-SEC-TEN-11-10 | {blue}Given a platform user, when they call the tenant's sites and groups, then it is refused.{/blue} | TC-TEN04-012-S04 | ST-TEN04-012-IN-01 |

Test files. J: ST-TEN04-012-IN-01, ST-TEN04-012-IN-02 (file named on the card).
The test files are the cards of this story (section 5).

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-012-IN-01 | P01, P02, S01, S02, S03, S04 | Write these tests first; they close the story |
| 2 | ST-TEN04-012-IN-02 | E01, E02 | Write these tests first; they close the story |

## 5. The sub-tasks

### ST-TEN04-012-IN-01 SitesAccessMatrixTests: role x tenant matrix over C-TEN04-01 to C-TEN04-04 (S)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_sites_role_and_tenant.py` (New) |
| Classes and methods | SitesAccessMatrixTests: role x tenant matrix over C-TEN04-01 to C-TEN04-04 (S) |
| What to do | Write the tests of the story from the criteria in section 2: SitesAccessMatrixTests: role x tenant matrix over C-TEN04-01 to C-TEN04-04 (S). Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: the role x tenant matrix over the four console contracts, including no sign-in and a platform user; every refusal leaves a security-log entry. |
| Depends on | Nothing in this story |
| Test first | This card holds: P01, P02, S01, S02, S03, S04. Full ids `TC-TEN04-012-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 |
| OWASP | A01 · AC-SEC-TEN-11-01 · Given a Viewer, when add, rename and deactivate are called directly, then each is refused with a security-log entry. The control class is built in ST-TEN04-002-BE-03, ST-TEN04-003-BE-01; this card keeps it true on this story's route or screen.<br>A01 · AC-SEC-TEN-11-02 · Given a user of tenant A, when identifiers of tenant B are sent in rename and deactivate, then nothing of tenant B changes or is returned. The control class is built in ST-TEN04-001-BE-14; this card keeps it true on this story's route or screen.<br>A01, A07 · AC-SEC-TEN-11-04 · Given a call with no valid sign-in, when it lists or changes sites and groups, then it is refused and returns nothing. The control class is built in ST-TEN04-001-BE-08; this card keeps it true on this story's route or screen.<br>A01 · AC-SEC-TEN-11-10 · Given a platform user, when they call the tenant's sites and groups, then it is refused. The control class is built in ST-TEN04-001-BE-06; this card keeps it true on this story's route or screen. |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; the security test S01, S02, S03, S04 of AC-SEC-TEN-11-01, AC-SEC-TEN-11-02, AC-SEC-TEN-11-04, AC-SEC-TEN-11-10 passes, and `@owasp A01 AC-SEC-TEN-11-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-012-IN-02 SitesViewerSpec: Viewer sees no change action; direct change refused

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/sites/viewer-read-only.spec.ts` (New) |
| Classes and methods | SitesViewerSpec: Viewer sees no change action; direct change refused |
| What to do | Write the tests of the story from the criteria in section 2: SitesViewerSpec: Viewer sees no change action; direct change refused. Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: the role x tenant matrix over the four console contracts, including no sign-in and a platform user; every refusal leaves a security-log entry. |
| Depends on | Nothing in this story |
| Test first | This card holds: E01, E02. Full ids `TC-TEN04-012-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-012-IN-01 | TEN04-012-A1, TEN04-012-A2, TEN04-012-A3, TEN04-012-A4, TEN04-012-A5, TEN04-012-A6 | P01, P02, S01, S02, S03, S04 | backend/tests/security/test_sites_role_and_tenant.py | 6.11 |
| ST-TEN04-012-IN-02 | TEN04-012-A1, TEN04-012-A2 | E01, E02 | frontend/tests/e2e/sites/viewer-read-only.spec.ts | 6.11 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-02 | Group status and delete: HLD groups has no status; Annex D offers DELETE; FR-007.1 has no delete | {blue}Status on the one entry table; no DELETE{/blue} | Not yet; the owner decides |
| B-03 | Activate again is promised by the dialog but not drawn or required | {blue}Add Activate to FR-007.4 and the page{/blue} | Not yet; the owner decides |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
