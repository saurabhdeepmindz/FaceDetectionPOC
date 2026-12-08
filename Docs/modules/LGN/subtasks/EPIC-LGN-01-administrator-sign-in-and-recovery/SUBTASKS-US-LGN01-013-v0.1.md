# Sub-tasks US-LGN01-013 Server refuses every protected request without a session, and any check that fails (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-013 Server refuses every protected request without a session, and any check that fails (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S3), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 4 |
| Criteria | 2 (2 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-013-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-013-01 | AC-SEC-LGN-01-04 | Given a person who has passed step 1 only, when they call any protected page or route, then it is refused: a session is issued only after the correct code, for both administrator roles, at every sign-in. | TC-LGN01-013-S01 (S) | `test_ac_sec_lgn_01_04` in `backend/tests/security/test_route_inventory_admin_api.py`; also: `test_step_one_only_refused` | `ST-LGN01-013-BE-01`, `ST-LGN01-013-BE-03`, `ST-LGN01-013-BE-04` (test pack) |
| AC-US-LGN01-013-02 | AC-SEC-LGN-01-19 | Given an error inside a security check (for example the session store is down), when a request is handled, then it is refused with the standard error, never allowed. | TC-LGN01-013-S02 (S) | `test_ac_sec_lgn_01_19` in `backend/tests/security/test_route_inventory_admin_api.py`; also: `test_session_store_down_refused`, `test_permission_error_refused` | `ST-LGN01-013-BE-01`, `ST-LGN01-013-BE-03`, `ST-LGN01-013-BE-04` (test pack) |

This story has no non-security criterion, so there are no J, P or E cases; the S case of each criterion is the test.

The test-pack card of this story is `ST-LGN01-013-BE-04`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `SessionAuthenticationService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-004: `ST-LGN01-004-BE-03` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-013-BE-04` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-013-BE-01` | Unit test of the card; TC-LGN01-013-S01, TC-LGN01-013-S02 | session_dependency.require_session |
| 2 | `ST-LGN01-013-BE-02` | Unit test of the card (supporting, no case id) | PublicRouteList.paths ... |
| 3 | `ST-LGN01-013-BE-03` | Unit test of the card; TC-LGN01-013-S01, TC-LGN01-013-S02 | main.create_app |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-013-BE-01 session_dependency.require_session

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/session_dependency.py` : New (reuses libs/access)<br>**Register DR-10:** The refusal body is built by ErrorBodyService and ErrorPresenter (EPIC-SEC-01). LLD says ExceptionHandler. |
| Classes and methods | session_dependency: require_session (thin: calls SessionAuthenticationService.authenticate; any error is a refusal) |
| What to do | Write the guard or list named. It stays thin and calls the platform class.<br>Steps (LLD S3, 'Steps: session_dependency.require_session (US-LGN01-013)'), all of them:<br>1. A route on the written list passes without a session; every other route needs one.<br>2. Read the session from the cookies; a person with step 1 only has none and is refused (control step for AC-SEC-LGN-01-04).<br>3. Any error in the session store or a permission lookup is a refusal with the standard body, never an allow (control step for AC-SEC-LGN-01-19).<br>Rules from the LLD: thin: calls SessionAuthenticationService.authenticate; any error is a refusal. |
| Depends on | ST-LGN01-013-BE-02 (PublicRouteList); ST-LGN01-004-BE-03 (Reuse SessionAuthenticationService (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/dependencies/test_session_dependency.py` (G7); test cases it helps pass: TC-LGN01-013-S01, TC-LGN01-013-S02; the API or journey cases are in the test-pack card ST-LGN01-013-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: session_dependency.require_session (US-LGN01-013)' |
| OWASP | A01 · AC-SEC-LGN-01-04 · A person who passed step 1 only is refused on every protected route; the session exists only after the right code; A04 · AC-SEC-LGN-01-19 · A failure in any security check (for example the session store is down) refuses the request, never allows it |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-013-S01 of `AC-SEC-LGN-01-04` passes, and `@owasp A01 AC-SEC-LGN-01-04` is in the class block of the pseudo-code; the security test TC-LGN01-013-S02 of `AC-SEC-LGN-01-19` passes, and `@owasp A04 AC-SEC-LGN-01-19` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: no session 401, step 1 only 401, ended session 401, locked account (generic 401, same as an ended session; DR-15, no 423), offboarded tenant 403, store or permission error refused and never allowed (fail closed), late call after sign-out 401. Tests: test_step_one_only_refused, test_session_store_down_refused, test_permission_error_refused (TC-LGN01-013-S01, S02). Not applicable: rollback, date rule, path identifier, form. |

### ST-LGN01-013-BE-02 PublicRouteList.paths ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/public_routes.py` : New<br>**Register DR-04:** The public redeem route is added to the public route list of EPIC-SEC-01 (now six routes); the written list here must equal that list (open point). LLD lists eight paths. |
| Classes and methods | PublicRouteList: paths, is_public (the written list: login, mfa, links/check, set-password, mfa/setup, mfa/register, reset-requests, health) |
| What to do | Write the guard or list named. It stays thin and calls the platform class.<br>Your part of the steps (LLD S3, 'Steps: session_dependency.require_session (US-LGN01-013)'):<br>1. A route on the written list passes without a session; every other route needs one.<br>Rules from the LLD: the written list: login, mfa, links/check, set-password, mfa/setup, mfa/register, reset-requests, health. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/dependencies/test_public_routes.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-013-01). The full cases are in the test-pack card ST-LGN01-013-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: session_dependency.require_session (US-LGN01-013)' |
| OWASP | A01 · AC-SEC-LGN-01-18 · Every route is on the written public list or needs a session; a route added without a guard fails the build |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test of `AC-SEC-LGN-01-18` (test_ac_sec_lgn_01_18) passes, and `@owasp A01 AC-SEC-LGN-01-18` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-013-BE-03 main.create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` : Extend (skeleton)<br>**Register DR-10:** The standard handler in create_app is ErrorBodyService with ErrorPresenter (EPIC-SEC-01). LLD says ExceptionHandler. |
| Classes and methods | main: create_app (include auth and accounts routers under /admin/v1, session guard as default, standard exception handler) (PLT-01 adds the tenants router to the same function) |
| What to do | Extend create_app / the entry point as named: register routers or commands under /admin/v1 and set the default guard and the standard handler. Add only what is named; other epics add theirs to the same function.<br>Rules from the LLD: include auth and accounts routers under /admin/v1, session guard as default, standard exception handler; PLT-01 adds the tenants router to the same function. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/test_main.py` (G7); test cases it helps pass: TC-LGN01-013-S01, TC-LGN01-013-S02; the API or journey cases are in the test-pack card ST-LGN01-013-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, file table row ST-LGN01-013-BE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-013-BE-04 test_route_inventory_admin_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_route_inventory_admin_api.py` : New |
| Classes and methods | test_every_route_guarded_or_listed, test_unlisted_route_fails_build, test_step_one_only_refused, test_session_store_down_refused, test_permission_error_refused |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_every_route_guarded_or_listed`; `test_unlisted_route_fails_build`; `test_step_one_only_refused`; `test_session_store_down_refused`; `test_permission_error_refused`.<br>Security tests: S01 (`test_ac_sec_lgn_01_04`), S02 (`test_ac_sec_lgn_01_19`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/security/test_route_inventory_admin_api.py`: TC-LGN01-013-S01, TC-LGN01-013-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, file table row ST-LGN01-013-BE-04 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-013-BE-01` | AC-SEC-LGN-01-04, AC-SEC-LGN-01-19 | TC-LGN01-013-S01, TC-LGN01-013-S02 | `backend/apps/admin_api/dependencies/session_dependency.py` | LLD S3 |
| `ST-LGN01-013-BE-02` | supports AC-SEC-LGN-01-04 | supporting | `backend/apps/admin_api/dependencies/public_routes.py` | LLD S3 |
| `ST-LGN01-013-BE-03` | AC-SEC-LGN-01-04, AC-SEC-LGN-01-19 | TC-LGN01-013-S01, TC-LGN01-013-S02 | `backend/apps/admin_api/main.py` | LLD S3 |
| `ST-LGN01-013-BE-04` | all | all | `backend/tests/security/test_route_inventory_admin_api.py` | LLD S3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | DR-04: the public list of EPIC-SEC-01 is now six routes; the LLD list has eight paths. | {blue}Reconcile the two lists before build; the test compares them{/blue} | Open |
| 2 | DR-10: error body from ErrorBodyService and ErrorPresenter. | {blue}As the register states{/blue} | Open |
| 3 | `ST-LGN01-013-BE-01`: register DR-10 applied; says ExceptionHandler. | {blue}Card follows the register{/blue} | Decided by register |
| 4 | `ST-LGN01-013-BE-02`: register DR-04 applied; lists eight paths. | {blue}Card follows the register{/blue} | Decided by register |
| 5 | `ST-LGN01-013-BE-03`: register DR-10 applied; says ExceptionHandler. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
