# Sub-tasks US-TEN04-004 Tenant Admin deactivates or activates a group (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-004 Tenant Admin deactivates or activates a group (server) (BE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.4); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 8 |
| Criteria | 6 (2 functional, 4 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-004-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-004-A1 | AC-TEN-11-12 | {blue}Given a deactivated group, when the admin sends Activate, then it comes back active with its employees.{/blue} | TC-TEN04-004-J01, TC-TEN04-004-P01 | ST-TEN04-004-BE-02, ST-TEN04-004-BE-01 |
| TEN04-004-A2 | AC-TEN-11-05 | {blue}Given an active group, when the admin sends Deactivate, then the group becomes deactivated at once, checks against it stop and its employees are kept. The state change and its audit entry are written together or not at all.{/blue} | TC-TEN04-004-J02, TC-TEN04-004-P02 | ST-TEN04-004-BE-02, ST-TEN04-004-BE-01 |
| TEN04-004-A3 | AC-SEC-TEN-11-01 | Given a Viewer (20002), when they call deactivate directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN04-004-S01 | ST-TEN04-004-BE-02 |
| TEN04-004-A4 | AC-SEC-TEN-11-02 | Given a signed-in user of tenant A, when they send the identifier of a site or group of tenant B in a deactivate call, then nothing of tenant B changes or is returned, and the answer is the standard refusal. | TC-TEN04-004-S02 | ST-TEN04-004-BE-02 |
| TEN04-004-A5 | AC-SEC-TEN-11-06 | Given a group in any state, when a change that is not an allowed transition is requested (deactivate an already deactivated group), then it is refused and the state is unchanged. | TC-TEN04-004-S03 | ST-TEN04-004-BE-03 |
| TEN04-004-A6 | AC-SEC-TEN-11-08 | Given a deactivation or activation, when it happens (also when refused), then an entry with who, what and when is written to the audit log. | TC-TEN04-004-S04 | ST-TEN04-004-BE-02 |

Test files. J: ST-TEN04-004-BE-08 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten04_004.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten04_004.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse RolePermissionPolicy.is_allowed | EPIC-SEC-01 | ST-TEN04-001-BE-06; call it, do not rebuild it | Fake in the unit tests |
| Reuse AuditService.record | EPIC-SEC-01 | Add, rename, state change; call it, do not rebuild it | Fake in the unit tests |
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| ST-TEN04-001-BE-14 | this epic | ST-TEN04-004-BE-07 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-004-BE-08 | all: J01, P01, J02, P02, S01, S02, S03, S04 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-004-BE-05 | none of its own | GroupStateCachePort: get, put, invalidate |
| 3 | ST-TEN04-004-BE-07 | none of its own | DatabaseSiteRepository: set_state |
| 4 | ST-TEN04-004-BE-04 | none of its own | InvalidSiteTransitionException (INVALID_TRANSITION, 409) |
| 5 | ST-TEN04-004-BE-03 | S03 | SiteStatePolicy: allowed (active to deactivated and back only) |
| 6 | ST-TEN04-004-BE-06 | none of its own | NoGroupStateCacheService: get (always a miss), put (nothing), invalidate (nothing) |
| 7 | ST-TEN04-004-BE-01 | J01, P01, J02, P02 | SiteStateRequest: state (active or deactivated), forbid unknown fields |
| 8 | ST-TEN04-004-BE-02 | J01, P01, J02, P02, S01, S02, S04 | SiteStateService: set_state (check transition, one transaction, clear the cached state) |

## 5. The sub-tasks

### ST-TEN04-004-BE-01 SiteStateRequest: state (active or deactivated), forbid unknown fields

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/site_state_schema.py` (New) |
| Classes and methods | SiteStateRequest: state (active or deactivated), forbid unknown fields |
| What to do | Write the request or response model: SiteStateRequest: state (active or deactivated), forbid unknown fields. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.4 class row says. |
| Depends on | ST-TEN04-004-BE-08 (tests first) |
| Test first | TC-TEN04-004-J01, TC-TEN04-004-P01, TC-TEN04-004-J02, TC-TEN04-004-P02. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | tests J01, P01, J02, P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-02 SiteStateService: set_state (check transition, one transaction, clear the cached

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/site_state_service.py` (New) |
| Classes and methods | SiteStateService: set_state (check transition, one transaction, clear the cached state) |
| What to do | Write the service: SiteStateService: set_state (check transition, one transaction, clear the cached state). Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard as in 6.3 step 1; validate site_id and the wanted state (active or deactivated) (RolePermissionPolicy.is_allowed; SiteStateRequest).<br>2. Read the entry inside the tenant scope (DatabaseSiteRepository.get).<br>3. Check the transition: only active to deactivated and back; anything else is refused and the state stays (SiteStatePolicy.allowed; InvalidSiteTransitionException).<br>4. One unit of work: set the status, write the audit entry (deactivated or activated); commit (UnitOfWork.begin; DatabaseSiteRepository.set_state; AuditService.record).<br>5. After the commit clear the cached state of this group so checks stop or resume at once (GroupStateCachePort.invalidate).<br>6. Reply the entry with its employee count (unchanged) (SitePresenter.present_item).<br>Call the platform class; do not rebuild it: Reuse AuditService (EPIC-SEC-01). |
| Depends on | ST-TEN04-004-BE-08 (tests first); ST-TEN04-004-BE-03; ST-TEN04-004-BE-04; ST-TEN04-004-BE-05; ST-TEN04-004-BE-06; Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Port GroupStateCachePort; stand-in: NoGroupStateCacheService (no cache) |
| Test first | TC-TEN04-004-J01, TC-TEN04-004-P01, TC-TEN04-004-J02, TC-TEN04-004-P02, TC-TEN04-004-S01, TC-TEN04-004-S02, TC-TEN04-004-S04. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| OWASP | A09 · AC-SEC-TEN-11-08 · Deactivate and activate write who, what and when<br>A01 · AC-SEC-TEN-11-01 · Given a Viewer (20002), when they call deactivate directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. The control class is built in ST-TEN04-002-BE-03, ST-TEN04-003-BE-01; this card keeps it true on this story's route or screen.<br>A01 · AC-SEC-TEN-11-02 · Given a signed-in user of tenant A, when they send the identifier of a site or group of tenant B in a deactivate call, then nothing of tenant B changes or is returned, and the answer is the standard refusal. The control class is built in ST-TEN04-001-BE-14; this card keeps it true on this story's route or screen. |
| Done when | tests J01, P01, J02, P02 pass; the security test S01, S02, S04 of AC-SEC-TEN-11-01, AC-SEC-TEN-11-02, AC-SEC-TEN-11-08 passes, and `@owasp A01 AC-SEC-TEN-11-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests J02)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-03 SiteStatePolicy: allowed (active to deactivated and back only)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/policies/site_state_policy.py` (New) |
| Classes and methods | SiteStatePolicy: allowed (active to deactivated and back only) |
| What to do | Write the policy class: SiteStatePolicy: allowed (active to deactivated and back only). Pure rules, no database call.<br>Steps, in order:<br>1. Check the transition: only active to deactivated and back; anything else is refused and the state stays (SiteStatePolicy.allowed; InvalidSiteTransitionException).<br>Call the platform class; do not rebuild it: Reuse status-transition rule idea of EPIC-SEC-01. |
| Depends on | ST-TEN04-004-BE-08 (tests first); Reuse status-transition rule idea of EPIC-SEC-01 |
| Test first | TC-TEN04-004-S03. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| OWASP | A04 · AC-SEC-TEN-11-06 · A change that is not an allowed transition (deactivate a deactivated entry) is refused and the state stays |
| Done when | the unit tests that touch this file pass; the security test S03 of AC-SEC-TEN-11-06 passes, and `@owasp A04 AC-SEC-TEN-11-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-04 InvalidSiteTransitionException (INVALID_TRANSITION, 409)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/errors/invalid_site_transition_exception.py` (New) |
| Classes and methods | InvalidSiteTransitionException (INVALID_TRANSITION, 409) |
| What to do | Write the exception class(es): InvalidSiteTransitionException (INVALID_TRANSITION, 409). The body carries a code and a hint only, never user data.<br>Behaviour: as the LLD 6.4 class row says. |
| Depends on | ST-TEN04-004-BE-08 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-05 GroupStateCachePort: get, put, invalidate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/ports/group_state_cache_port.py` (New) |
| Classes and methods | GroupStateCachePort: get, put, invalidate |
| What to do | Declare the port: GroupStateCachePort: get, put, invalidate. The adapter and the stand-in implement it.<br>Steps, in order:<br>1. After the commit clear the cached state of this group so checks stop or resume at once (GroupStateCachePort.invalidate). |
| Depends on | ST-TEN04-004-BE-08 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-06 NoGroupStateCacheService: get (always a miss), put (nothing), invalidate (nothin

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/no_group_state_cache_service.py` (New) |
| Classes and methods | NoGroupStateCacheService: get (always a miss), put (nothing), invalidate (nothing) |
| What to do | Write the adapter: NoGroupStateCacheService: get (always a miss), put (nothing), invalidate (nothing). It implements the port named in the LLD and is the only place that touches the other library.<br>Behaviour: as the LLD 6.4 class row says. |
| Depends on | ST-TEN04-004-BE-08 (tests first); ST-TEN04-004-BE-05 |
| Test first | No test id of its own. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-07 DatabaseSiteRepository: set_state

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/repositories/site/database.py` (Extend) (the file is created first by ST-TEN04-001-BE-14) |
| Classes and methods | DatabaseSiteRepository: set_state |
| What to do | Write the database repository: DatabaseSiteRepository: set_state. Bound parameters only, and the tenant filter on every method.<br>Steps, in order:<br>1. One unit of work: set the status, write the audit entry (deactivated or activated); commit (UnitOfWork.begin; DatabaseSiteRepository.set_state; AuditService.record). |
| Depends on | ST-TEN04-004-BE-08 (tests first); ST-TEN04-001-BE-14 (same file, built first); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | No test id of its own. Written first in ST-TEN04-004-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-004-BE-08 SiteStateTests: transitions, both directions, rollback (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/test_site_state.py` (New) |
| Classes and methods | SiteStateTests: transitions, both directions, rollback (J) |
| What to do | Write the tests of the story from the criteria in section 2: SiteStateTests: transitions, both directions, rollback (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten04_004.py` and the S file `backend/tests/security/test_us_ten04_004.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, S01, S02, S03, S04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-004-BE-01 | TEN04-004-A1, TEN04-004-A2 | J01, P01, J02, P02 | backend/apps/admin_api/schemas/workspace/site_state_schema.py | 6.4 |
| ST-TEN04-004-BE-02 | TEN04-004-A1, TEN04-004-A2, TEN04-004-A3, TEN04-004-A4, TEN04-004-A6 | J01, P01, J02, P02, S01, S02, S04 | backend/libs/sites/services/site_state_service.py | 6.4 |
| ST-TEN04-004-BE-03 | TEN04-004-A5 | S03 | backend/libs/sites/policies/site_state_policy.py | 6.4 |
| ST-TEN04-004-BE-04 | - | - | backend/libs/sites/errors/invalid_site_transition_exception.py | 6.4 |
| ST-TEN04-004-BE-05 | - | - | backend/libs/sites/ports/group_state_cache_port.py | 6.4 |
| ST-TEN04-004-BE-06 | - | - | backend/libs/sites/services/no_group_state_cache_service.py | 6.4 |
| ST-TEN04-004-BE-07 | - | - | backend/libs/sites/repositories/site/database.py | 6.4 |
| ST-TEN04-004-BE-08 | - | - | backend/libs/sites/services/test_site_state.py | 6.4 |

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
| B-08 | Limits, name rules and deactivating while a bulk upload runs | {blue}Maximum 100, name 3 to 60; rows already queued continue, new rows are refused{/blue} | Not yet; the owner decides |
| B-09 | How fast a deactivation reaches the device API | {blue}At once: no cache in Phase 1; invalidate on change if a cache is added{/blue} | Not yet; the owner decides |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
