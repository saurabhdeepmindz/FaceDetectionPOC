# Sub-tasks US-TEN04-011 Recognition searches only the named active group; forms offer only active groups (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-011 Recognition searches only the named active group; forms offer only active groups (INT) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.11); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 3 |
| Criteria | 5 (3 functional, 2 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-011-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair P (API) and E (journey); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-011-A1 | AC-TEN-11-06 | {blue}Given a deactivated group, when a terminal sends a check naming that group, then the check is refused and no employee of the group is matched; employees and face data are not deleted and the employee count does not change.{/blue} | TC-TEN04-011-P01, TC-TEN04-011-E01 | ST-TEN04-011-IN-01, ST-TEN04-011-IN-02 |
| TEN04-011-A2 | AC-TEN-11-07 | Given an employee belongs to group A, when a 1:N identification names group B, then the employee is not found; only the group named in the request is searched. | TC-TEN04-011-P02, TC-TEN04-011-E02 | ST-TEN04-011-IN-01, ST-TEN04-011-IN-02 |
| TEN04-011-A3 | AC-TEN-11-08 | {blue}Given an employee, when the admin enrols (EPIC-TEN-03) or edits (EPIC-TEN-02) the employee, then the group choice offers only active groups of the tenant.{/blue} | TC-TEN04-011-P03, TC-TEN04-011-E03 | ST-TEN04-011-IN-01, ST-TEN04-011-IN-02 |
| TEN04-011-A4 | AC-SEC-TEN-11-03 | Given a terminal key of tenant A, when it names a group of tenant B in a check, then the check is refused and nothing of tenant B is searched. | TC-TEN04-011-S01 | ST-TEN04-011-IN-01 |
| TEN04-011-A5 | AC-SEC-TEN-11-09 | {blue}Given the group state cannot be read, when a check names that group, then the check is refused and never allowed.{/blue} | TC-TEN04-011-S02 | ST-TEN04-011-IN-01 |

Test files. J: ST-TEN04-011-IN-01, ST-TEN04-011-IN-02 (file named on the card).
The test files are the cards of this story (section 5).

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-011-IN-01 | P01, P02, P03, S01, S02 | Write these tests first; they close the story |
| 2 | ST-TEN04-011-IN-02 | E01, E02, E03 | Write these tests first; they close the story |
| 3 | ST-TEN04-011-IN-03 | none of its own | seed_test_data: two tenants, groups A and B and a foreign group |

## 5. The sub-tasks

### ST-TEN04-011-IN-01 GroupStateJourney: identify in group A and B, deactivate A, foreign group, unrea

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_group_state_in_checks.py` (New) |
| Classes and methods | GroupStateJourney: identify in group A and B, deactivate A, foreign group, unreadable state (FakeRecognitionChecker until EPIC-API-02) |
| What to do | Write the tests of the story from the criteria in section 2: GroupStateJourney: identify in group A and B, deactivate A, foreign group, unreadable state (FakeRecognitionChecker until EPIC-API-02). Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: groups A and B in tenant 1 and a group in tenant 2; an employee in A; identify with A finds, with B does not; deactivate A and the same check is refused while the count stays; tenant 2's group with tenant 1's key is refused; an unreadable state is refused; the enrol form and the Edit dialog offer active groups only. |
| Depends on | Nothing in this story |
| Test first | This card holds: P01, P02, P03, S01, S02. Full ids `TC-TEN04-011-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 |
| OWASP | A01 · AC-SEC-TEN-11-03 · Given a terminal key of tenant A, when it names a group of tenant B in a check, then the check is refused and nothing of tenant B is searched. The control class is built in ST-TEN04-005-BE-01; this card keeps it true on this story's route or screen.<br>A04 · AC-SEC-TEN-11-09 · Given the group state cannot be read, when a check names that group, then the check is refused and never allowed. The control class is built in ST-TEN04-005-BE-01; this card keeps it true on this story's route or screen. |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; the security test S01, S02 of AC-SEC-TEN-11-03, AC-SEC-TEN-11-09 passes, and `@owasp A01 AC-SEC-TEN-11-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-011-IN-02 GroupChoicesSpec: enrol form and Edit dialog offer active groups only

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/sites/group-choices-active-only.spec.ts` (New) |
| Classes and methods | GroupChoicesSpec: enrol form and Edit dialog offer active groups only |
| What to do | Write the tests of the story from the criteria in section 2: GroupChoicesSpec: enrol form and Edit dialog offer active groups only. Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: groups A and B in tenant 1 and a group in tenant 2; an employee in A; identify with A finds, with B does not; deactivate A and the same check is refused while the count stays; tenant 2's group with tenant 1's key is refused; an unreadable state is refused; the enrol form and the Edit dialog offer active groups only. |
| Depends on | Nothing in this story |
| Test first | This card holds: E01, E02, E03. Full ids `TC-TEN04-011-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-011-IN-03 seed_test_data: two tenants, groups A and B and a foreign group

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/data/seed_test_data.py` (Extend) |
| Classes and methods | seed_test_data: two tenants, groups A and B and a foreign group |
| What to do | Extend the test seed: seed_test_data: two tenants, groups A and B and a foreign group.<br>Behaviour: as the LLD 6.11 class row says. |
| Depends on | ST-TEN04-011-IN-01 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-011-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 |
| Done when | the stand-in answers every case the tests name and the production profile refuses it; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-011-IN-01 | TEN04-011-A1, TEN04-011-A2, TEN04-011-A3, TEN04-011-A4, TEN04-011-A5 | P01, P02, P03, S01, S02 | backend/tests/api/test_group_state_in_checks.py | 6.11 |
| ST-TEN04-011-IN-02 | TEN04-011-A1, TEN04-011-A2, TEN04-011-A3 | E01, E02, E03 | frontend/tests/e2e/sites/group-choices-active-only.spec.ts | 6.11 |
| ST-TEN04-011-IN-03 | - | - | backend/tests/data/seed_test_data.py | 6.11 |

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
| B-04 | Reason code for a check on a deactivated group is not in Annex D.5 | {blue}Add GROUP_INACTIVE{/blue} | Decided by the register: DR-16 |
| B-09 | How fast a deactivation reaches the device API | {blue}At once: no cache in Phase 1; invalidate on change if a cache is added{/blue} | Not yet; the owner decides |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
