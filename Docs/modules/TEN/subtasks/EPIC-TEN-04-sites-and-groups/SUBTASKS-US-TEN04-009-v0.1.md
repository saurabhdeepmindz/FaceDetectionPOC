# Sub-tasks US-TEN04-009 Tenant Admin deactivates and activates a group (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-009 Tenant Admin deactivates and activates a group (FE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.9); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 4 |
| Criteria | 3 (2 functional, 1 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-009-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-009-A1 | AC-TEN-11-05 | {blue}Given an active group, when the admin chooses Deactivate, then the dialog 'Deactivate <name>?' says 'Checks against this group stop. Its <n> employees are kept, and you can activate the group again.'; Cancel leaves it active; Deactivate group makes it Deactivated.{/blue} | TC-TEN04-009-J01, TC-TEN04-009-E01 | ST-TEN04-009-FE-01, ST-TEN04-009-FE-03 |
| TEN04-009-A2 | AC-TEN-11-12 | {blue}Given a deactivated group, when the admin wants to use it again, then an Activate action brings it back with its employees.{/blue} | TC-TEN04-009-J02, TC-TEN04-009-E02 | ST-TEN04-009-FE-01, ST-TEN04-009-FE-03 |
| TEN04-009-A3 | AC-SEC-TEN-11-06 | Given a group in any state, when the page offers an action, then only the allowed one is offered (Deactivate for Active, Activate for Deactivated), and a refused change leaves the state shown unchanged. | TC-TEN04-009-S01 | ST-TEN04-009-FE-01 |

Test files. J: ST-TEN04-009-FE-04 (file named on the card).
E: {blue}`frontend/tests/e2e/sites/us-ten04-009.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/sites/us-ten04-009-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten11-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN04-04 | EPIC-TEN-04 back-end stories | The screen calls them | Mock service with the contract examples |
| ST-TEN04-006-FE-05 | this epic | ST-TEN04-009-FE-03 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-009-FE-04 | all: J01, E01, J02, E02, S01 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-009-FE-02 | none of its own | useSetGroupState: one call per click; shows the state the server returned |
| 3 | ST-TEN04-009-FE-01 | J01, E01, J02, E02, S01 | DeactivateGroupDialog: 'Deactivate <name>?', employee count, last-active-group warning (suggested), Cancel, Deactivate group |
| 4 | ST-TEN04-009-FE-03 | J01, E01, J02, E02 | GroupTable: row actions Rename, Deactivate or Activate (only the allowed one) |

## 5. The sub-tasks

### ST-TEN04-009-FE-01 DeactivateGroupDialog: 'Deactivate <name>?', employee count, last-active-group w

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/DeactivateGroupDialog/DeactivateGroupDialog.tsx` (New) |
| Classes and methods | DeactivateGroupDialog: 'Deactivate <name>?', employee count, last-active-group warning (suggested), Cancel, Deactivate group |
| What to do | Build the component: DeactivateGroupDialog: 'Deactivate <name>?', employee count, last-active-group warning (suggested), Cancel, Deactivate group. Use the ported HF classes of the LLD 6.9 HF table; draw every state of the story.<br>Behaviour: as the LLD 6.9 class row says. |
| Depends on | ST-TEN04-009-FE-04 (tests first); ST-TEN04-009-FE-02; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN04-009-J01, TC-TEN04-009-E01, TC-TEN04-009-J02, TC-TEN04-009-E02, TC-TEN04-009-S01. Written first in ST-TEN04-009-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| OWASP | A04 · AC-SEC-TEN-11-06 · Given a group in any state, when the page offers an action, then only the allowed one is offered (Deactivate for Active, Activate for Deactivated), and a refused change leaves the state shown unchanged. The control class is built in ST-TEN04-004-BE-03; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main (Deactivate group dialog open) · This card draws them with the HF classes of the LLD 6.9 HF table · UX-TEN11-04, UX-TEN11-07. |
| Done when | tests J01, E01, J02, E02 pass; the security test S01 of AC-SEC-TEN-11-06 passes, and `@owasp A04 AC-SEC-TEN-11-06` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries no password, code or e-mail address (ids, names, files only)<br>Not applicable: branch table, rollback test, date rule, identifiers in the path, late call. |

### ST-TEN04-009-FE-02 useSetGroupState: one call per click; shows the state the server returned

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/hooks/useSetGroupState.ts` (New) |
| Classes and methods | useSetGroupState: one call per click; shows the state the server returned |
| What to do | Write the hook: useSetGroupState: one call per click; shows the state the server returned.<br>Behaviour: as the LLD 6.9 class row says. |
| Depends on | ST-TEN04-009-FE-04 (tests first); Reuse ApiClient (EPIC-LGN-01) |
| Test first | No test id of its own. Written first in ST-TEN04-009-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main (Deactivate group dialog open) · This card draws nothing itself; the screen states UX-TEN11-04, UX-TEN11-07 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Late call: a reply that arrives after sign-out or after the page is left is dropped<br>Not applicable: rollback test, date rule, identifiers in the path, credential question. |

### ST-TEN04-009-FE-03 GroupTable: row actions Rename, Deactivate or Activate (only the allowed one)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/GroupTable/GroupTable.tsx` (Extend) (the file is created first by ST-TEN04-006-FE-05) |
| Classes and methods | GroupTable: row actions Rename, Deactivate or Activate (only the allowed one) |
| What to do | Build the component: GroupTable: row actions Rename, Deactivate or Activate (only the allowed one). Use the ported HF classes of the LLD 6.9 HF table; draw every state of the story.<br>Behaviour: as the LLD 6.9 class row says. |
| Depends on | ST-TEN04-009-FE-04 (tests first); ST-TEN04-009-FE-02; ST-TEN04-006-FE-05 (same file, built first); Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN04-009-J01, TC-TEN04-009-E01, TC-TEN04-009-J02, TC-TEN04-009-E02. Written first in ST-TEN04-009-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main (Deactivate group dialog open) · This card draws them with the HF classes of the LLD 6.9 HF table · UX-TEN11-04, UX-TEN11-07. |
| Done when | tests J01, E01, J02, E02 pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-009-FE-04 DeactivateGroupDialogTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/DeactivateGroupDialog/DeactivateGroupDialog.test.tsx` (New) |
| Classes and methods | DeactivateGroupDialogTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: DeactivateGroupDialogTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the E file `frontend/tests/e2e/sites/us-ten04-009.spec.ts`, the S file `frontend/tests/e2e/sites/us-ten04-009-security.spec.ts` and the UX specs in `frontend/tests/ux/` (suggested names) for section 2 and the UX ids UX-TEN11-04, UX-TEN11-07. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, E01, J02, E02, S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main (Deactivate group dialog open) · This card owns the UX spec: one check per state (UX-TEN11-04, UX-TEN11-07) in `frontend/tests/ux/` (Suggested path). |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-009-FE-01 | TEN04-009-A1, TEN04-009-A2, TEN04-009-A3 | J01, E01, J02, E02, S01 | frontend/src/features/sites/components/DeactivateGroupDialog/DeactivateGroupDialog.tsx (+ index.ts) | 6.9 |
| ST-TEN04-009-FE-02 | - | - | frontend/src/features/sites/hooks/useSetGroupState.ts | 6.9 |
| ST-TEN04-009-FE-03 | TEN04-009-A1, TEN04-009-A2 | J01, E01, J02, E02 | frontend/src/features/sites/components/GroupTable/GroupTable.tsx | 6.9 |
| ST-TEN04-009-FE-04 | - | - | frontend/src/features/sites/components/DeactivateGroupDialog/DeactivateGroupDialog.test.tsx | 6.9 |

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
| B-09 | How fast a deactivation reaches the device API | {blue}At once: no cache in Phase 1; invalidate on change if a cache is added{/blue} | Not yet; the owner decides |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
