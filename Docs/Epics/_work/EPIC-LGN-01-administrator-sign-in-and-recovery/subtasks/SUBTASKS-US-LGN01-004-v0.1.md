# Sub-tasks US-LGN01-004 Session is refreshed, ended after idle time and ended at sign-out (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-004 Session is refreshed, ended after idle time and ended at sign-out (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S3), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 4 |
| Criteria | 2 (1 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-004-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-004-01 | AC-LGN-01-10 | Given a signed-in administrator who does nothing for the idle limit, when they next act, then the server refuses the request as an ended session and states the idle time, so that the page shows 'Your session ended' and signing in again returns them to the page they were on (decision L-D5). | TC-LGN01-004-J01 (J); TC-LGN01-004-P01 (P) | J: unit tests of `auth_router`, `SessionAuthenticationService`; P: `test_idle_401_with_minutes`, `test_locked_meanwhile_401`, `test_offboarded_tenant_403` in `backend/tests/api/test_refresh_logout_api.py` | `ST-LGN01-004-BE-01`, `ST-LGN01-004-BE-03`, `ST-LGN01-004-BE-04` (test pack) |
| AC-US-LGN01-004-02 | AC-SEC-LGN-01-09 | Given an idle session or a signed-out session, when a request arrives after the idle limit or after sign-out, then it is refused on the server; refresh values are replaced on every use. | TC-LGN01-004-S01 (S) | `test_ac_sec_lgn_01_09` in `backend/tests/security/test_sign_in_controls.py`; also: `test_old_refresh_value_ends_session`, `test_logout_ends_server_side`, `test_call_after_logout_refused`, `test_store_down_refused` | `ST-LGN01-004-BE-01`, `ST-LGN01-004-BE-02`, `ST-LGN01-004-BE-03`, `ST-LGN01-004-BE-04` (test pack) |

The test-pack card of this story is `ST-LGN01-004-BE-04`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `SessionAuthenticationService` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Cards of story US-LGN01-002: `ST-LGN01-002-BE-09`, `ST-LGN01-002-BE-13` | This epic | Build that story's cards first, or fake the class in tests |
| Cards of story US-LGN01-006: `ST-LGN01-006-BE-01` | This epic | Build that story's cards first, or fake the class in tests |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-004-BE-04` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-004-BE-02` | Unit test of the card; TC-LGN01-004-S01 | SessionLifecycleService.refresh ... |
| 2 | `ST-LGN01-004-BE-03` | Unit test of the card; TC-LGN01-004-J01, TC-LGN01-004-S01 | SessionAuthenticationService.authenticate |
| 3 | `ST-LGN01-004-BE-01` | Unit test of the card; TC-LGN01-004-J01, TC-LGN01-004-S01 | auth_router.refresh_session ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-004-BE-01 auth_router.refresh_session ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/auth/auth_router.py` : Extend (same file) |
| Classes and methods | auth_router: refresh_session, logout |
| What to do | Add the route function(s) named in 'Classes and methods'. Keep each one thin: the guard or rate limit, the request schema, one service call, the presenter. No business rule, no repository call and no database tool in the router. |
| Depends on | ST-LGN01-004-BE-02 (SessionLifecycleService); ST-LGN01-004-BE-03 (Reuse SessionAuthenticationService (EPIC-SEC-01)) |
| Test first | Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_auth_router.py` (G7); test cases it helps pass: TC-LGN01-004-J01, TC-LGN01-004-P01, TC-LGN01-004-S01; the API or journey cases are in the test-pack card ST-LGN01-004-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, file table row ST-LGN01-004-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Late call: a refresh that is still on its way after sign-out gets 401 and sets no new cookie (test_call_after_logout_refused). Not applicable: rollback, path identifier, form. |

### ST-LGN01-004-BE-02 SessionLifecycleService.refresh ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/session_lifecycle_service.py` : New |
| Classes and methods | SessionLifecycleService: refresh, sign_out, check_idle, check_account_valid (idle limit from AuthSettingsService; idle answer carries `idle_minutes`) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Steps (LLD S3, 'Steps: SessionLifecycleService.refresh (US-LGN01-004)'), all of them:<br>1. Read the refresh value from the cookie and find the session; unknown or ended is 401.<br>2. Compare now with the last action time; past the idle limit the session ends and the answer carries the idle time (control step for AC-SEC-LGN-01-09).<br>3. Check the account is active, not locked, the user not removed and the tenant not offboarded; a locked account ends the session with the generic 401 (DR-15: no 423, no locked text).<br>4. Issue new access and refresh values and mark the old refresh value used; a second use of an old value ends the session.<br>5. Sign-out: mark the session ended, clear the cookies, write the audit entry.<br>Rules from the LLD: idle limit from AuthSettingsService; idle answer carries `idle_minutes`. |
| Depends on | ST-LGN01-002-BE-09 (AdminSessionRepository); ST-LGN01-004-BE-03 (Reuse SessionAuthenticationService (EPIC-SEC-01)); ST-LGN01-002-BE-13 (AuthCookieUtil); ST-LGN01-006-BE-01 (AuthAuditService); platform: Reuse SessionAuthenticationService (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_session_lifecycle_service.py` (G7); test cases it helps pass: TC-LGN01-004-S01; the API or journey cases are in the test-pack card ST-LGN01-004-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: SessionLifecycleService.refresh (US-LGN01-004)' |
| OWASP | A07 · AC-SEC-LGN-01-09 · An idle or signed-out session is refused on the server; the refresh value is replaced on every use |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-004-S01 of `AC-SEC-LGN-01-09` passes, and `@owasp A07 AC-SEC-LGN-01-09` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: idle limit uses the shared clock helper; a test with the clock at 23:00 local time and an idle gap that crosses midnight. Late call: sign_out ends the session first, a call in flight is refused (test_call_after_logout_refused). Not applicable: path identifier, form. |

### ST-LGN01-004-BE-03 SessionAuthenticationService.authenticate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/services/session_authentication_service.py` : Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | SessionAuthenticationService: authenticate (where the last action time is written is point D14) |
| What to do | Do not rebuild `SessionAuthenticationService`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S3, 'Steps: SessionLifecycleService.refresh (US-LGN01-004)'):<br>1. Read the refresh value from the cookie and find the session; unknown or ended is 401.<br>Rules from the LLD: where the last action time is written is point D14. |
| Depends on | No other card of this epic; Reuse SessionAuthenticationService (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `backend/libs/access/services/test_session_authentication_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-004-J01, TC-LGN01-004-P01, TC-LGN01-004-S01; the API or journey cases are in the test-pack card ST-LGN01-004-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: SessionLifecycleService.refresh (US-LGN01-004)' |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-004-BE-04 test_refresh_logout_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_refresh_logout_api.py` : New |
| Classes and methods | test_refresh_replaces_value, test_old_refresh_value_ends_session, test_idle_401_with_minutes, test_logout_ends_server_side, test_call_after_logout_refused, test_locked_meanwhile_401, test_offboarded_tenant_403, test_store_down_refused |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_refresh_replaces_value`; `test_old_refresh_value_ends_session`; `test_idle_401_with_minutes`; `test_logout_ends_server_side`; `test_call_after_logout_refused`; `test_locked_meanwhile_401` (the case checks that a refresh for an account locked meanwhile ends the session with the same generic 401 as any ended session, no 423); `test_offboarded_tenant_403`; `test_store_down_refused`.<br>Security tests: S01 (`test_ac_sec_lgn_01_09`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_refresh_logout_api.py`: TC-LGN01-004-J01, TC-LGN01-004-P01, TC-LGN01-004-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, file table row ST-LGN01-004-BE-04 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-004-BE-01` | AC-LGN-01-10, AC-SEC-LGN-01-09 | TC-LGN01-004-J01, TC-LGN01-004-S01 | `backend/apps/admin_api/routers/auth/auth_router.py` | LLD S3 |
| `ST-LGN01-004-BE-02` | AC-SEC-LGN-01-09 | TC-LGN01-004-S01 | `backend/libs/accounts/services/session_lifecycle_service.py` | LLD S3 |
| `ST-LGN01-004-BE-03` | AC-LGN-01-10, AC-SEC-LGN-01-09 | TC-LGN01-004-J01, TC-LGN01-004-S01 | `backend/libs/access/services/session_authentication_service.py` | LLD S3 |
| `ST-LGN01-004-BE-04` | all | all | `backend/tests/api/test_refresh_logout_api.py` | LLD S3 |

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
| 1 | TBD-LGN01-19: One session per user | {blue}A new session ends the earlier one{/blue} | Open |
| 2 | DR-15: sessions are opaque and server-side; no signed token. The cookie value is looked up, never decoded. | {blue}As the register states{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
