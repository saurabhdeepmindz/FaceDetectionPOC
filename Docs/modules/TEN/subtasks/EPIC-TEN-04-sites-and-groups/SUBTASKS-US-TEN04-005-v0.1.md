# Sub-tasks US-TEN04-005 A check names only an active group of the caller's tenant (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-005 A check names only an active group of the caller's tenant (server) (BE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.5); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 3 |
| Criteria | 4 (2 functional, 2 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-005-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-005-A1 | AC-TEN-11-06 | {blue}Given a deactivated group, when a terminal sends a check naming that group, then the check is refused and no employee of the group is matched; the employees and their face data are not deleted and the employee count in the table does not change.{/blue} | TC-TEN04-005-J01, TC-TEN04-005-P01 | ST-TEN04-005-BE-01, ST-TEN04-005-BE-02 |
| TEN04-005-A2 | AC-TEN-11-07 | Given an employee belongs to group A, when a 1:N identification names group B, then the employee is not found; only the group named in the request is searched. | TC-TEN04-005-J02, TC-TEN04-005-P02 | ST-TEN04-005-BE-01, ST-TEN04-005-BE-02 |
| TEN04-005-A3 | AC-SEC-TEN-11-03 | Given a terminal key of tenant A, when it names a group of tenant B in a check, then the check is refused and nothing of tenant B is searched. | TC-TEN04-005-S01 | ST-TEN04-005-BE-01 |
| TEN04-005-A4 | AC-SEC-TEN-11-09 | {blue}Given the check that reads the state of a group fails or cannot be read, when a check names that group, then the check is refused with the standard error and is never allowed.{/blue} | TC-TEN04-005-S02 | ST-TEN04-005-BE-01 |

Test files. J: ST-TEN04-005-BE-03 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten04_005.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten04_005.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-005-BE-03 | all: J01, P01, J02, P02, S01, S02 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-005-BE-02 | J01, P01, J02, P02 | GroupInactiveException (GROUP_INACTIVE, suggested code, B-04); raised by the caller, not by the port |
| 3 | ST-TEN04-005-BE-01 | J01, P01, J02, P02, S01, S02 | GroupStateService: get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown |

## 5. The sub-tasks

### ST-TEN04-005-BE-01 GroupStateService: get_group_state(tenant_id, group_id) returns GroupState; any 

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/group_state_service.py` (New) |
| Classes and methods | GroupStateService: get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown |
| What to do | Write the service: GroupStateService: get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown. Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Try the cache (stand-in: always a miss) (GroupStateCachePort.get).<br>2. Read the entry for (tenant_id, group_id) by primary key with the tenant filter (DatabaseSiteRepository.get).<br>3. Map the status to GroupState: active, deactivated; not found gives unknown (GroupStateService.get_group_state).<br>4. On any error (database, cache, bad id) return `unknown` and never raise into an allow (GroupStateService.get_group_state).<br>5. The caller treats everything but `active` as refuse and answers the terminal with the reason code (suggested GROUP_INACTIVE, B-04); the same answer for deactivated, unknown and foreign groups, so no hint that a foreign group exists ((EPIC-API-02) check pipeline; GroupInactiveException).<br>Call the platform class; do not rebuild it: Reuse TenantScopeService (EPIC-SEC-01); Reuse fail-closed rule (EPIC-SEC-01). |
| Depends on | ST-TEN04-005-BE-03 (tests first); ST-TEN04-005-BE-02; Reuse TenantScopeService (EPIC-SEC-01); Reuse fail-closed rule (EPIC-SEC-01); Port GroupStateCachePort; stand-in: NoGroupStateCacheService (no cache) |
| Test first | TC-TEN04-005-J01, TC-TEN04-005-P01, TC-TEN04-005-J02, TC-TEN04-005-P02, TC-TEN04-005-S01, TC-TEN04-005-S02. Written first in ST-TEN04-005-BE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table |
| OWASP | A01 · AC-SEC-TEN-11-03 · A terminal key of tenant A that names a group of tenant B is refused; nothing of tenant B is searched<br>A04 · AC-SEC-TEN-11-09 · If the state of a group cannot be read the check is refused, never allowed |
| Done when | tests J01, P01, J02, P02 pass; the security test S01, S02 of AC-SEC-TEN-11-03, AC-SEC-TEN-11-09 passes, and `@owasp A01 AC-SEC-TEN-11-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-005-BE-02 GroupInactiveException (GROUP_INACTIVE, suggested code, B-04); raised by the cal

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/errors/group_inactive_exception.py` (New) |
| Classes and methods | GroupInactiveException (GROUP_INACTIVE, suggested code, B-04); raised by the caller, not by the port |
| What to do | Write the exception class(es): GroupInactiveException (GROUP_INACTIVE, suggested code, B-04); raised by the caller, not by the port. The body carries a code and a hint only, never user data.<br>DR-16: GROUP_INACTIVE is added to Annex D.5 by the register (LLD says suggested).<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN04-005-BE-03 (tests first) |
| Test first | TC-TEN04-005-J01, TC-TEN04-005-P01, TC-TEN04-005-J02, TC-TEN04-005-P02. Written first in ST-TEN04-005-BE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| Done when | tests J01, P01, J02, P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-005-BE-03 GroupStateServiceTests: active, deactivated, unknown, foreign tenant, read error

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/test_group_state_service.py` (New) |
| Classes and methods | GroupStateServiceTests: active, deactivated, unknown, foreign tenant, read error (J) |
| What to do | Write the tests of the story from the criteria in section 2: GroupStateServiceTests: active, deactivated, unknown, foreign tenant, read error (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten04_005.py` and the S file `backend/tests/security/test_us_ten04_005.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, S01, S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-005-BE-01 | TEN04-005-A1, TEN04-005-A2, TEN04-005-A3, TEN04-005-A4 | J01, P01, J02, P02, S01, S02 | backend/libs/sites/services/group_state_service.py | 6.5 |
| ST-TEN04-005-BE-02 | TEN04-005-A1, TEN04-005-A2 | J01, P01, J02, P02 | backend/libs/sites/errors/group_inactive_exception.py | 6.5 |
| ST-TEN04-005-BE-03 | - | - | backend/libs/sites/services/test_group_state_service.py | 6.5 |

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
| B-04 | Reason code for a check on a deactivated group is not in Annex D.5 | {blue}Add GROUP_INACTIVE{/blue} | Decided by the register: DR-16 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
