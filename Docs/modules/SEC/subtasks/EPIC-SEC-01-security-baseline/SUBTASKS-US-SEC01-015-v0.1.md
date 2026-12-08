# Sub-tasks US-SEC01-015 Session and credentials: session life, refresh rotation and cookies - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-015 Session and credentials: session life, refresh rotation and cookies (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 7 (015-BE-01, 015-BE-02, 015-BE-03, 015-BE-04, 015-BE-05, 015-BE-06, 015-FE-01) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want a session to end after 15 minutes idle, an access token to last 15 minutes with an 8-hour rotating refresh, sign-out to end the session on the server, and the session cookie to be protected, so that a stolen or left-open session has limited use.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-015-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-015-01 | AC-SEC-PLT-38 (security) | Given an idle session (15 minutes, T-D2) or an access token older than 15 minutes with no valid 8-hour refresh, when a request arrives, then it is refused; sign-out ends the session on the server; each refresh value is replaced by a new one. | TC-SEC01-015-S01 | `TC-SEC01-015-S01`: `backend/tests/security/test_sessions.py`, `backend/tests/security/test_cookies.py` (ST-SEC01-015-BE-06): `test_idle_and_old_token_refused`, `test_refresh_rotates_and_signout_ends_session`, `test_new_session_value_at_sign_in` | ST-SEC01-015-BE-03, ST-SEC01-015-BE-06 |
| AC-SEC01-015-02 | AC-SEC-PLT-40 (security) | {blue}Given a cookie that holds a session value, when it is set, then it is not readable by page scripts, is sent only over secure transport and is not sent on cross-site requests; and given a successful sign-in, then a new session value is issued and the old one no longer works.{/blue} | TC-SEC01-015-S02 | `TC-SEC01-015-S02`: `backend/tests/security/test_sessions.py`, `backend/tests/security/test_cookies.py` (ST-SEC01-015-BE-06): `test_new_session_value_at_sign_in` | ST-SEC01-015-BE-04, ST-SEC01-015-BE-06 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-013-BE-01 | US-SEC01-013 - SecureTokenService | ST-SEC01-015-BE-03 |
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-015-BE-04 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-015-BE-06 |
| ST-SEC01-021-BE-03 | US-SEC01-021 - OriginAllowListMiddleware | ST-SEC01-015-FE-01 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-015-BE-06: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-015-BE-06 | TC-SEC01-015-S01, TC-SEC01-015-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_sessions.py` |
| 2 | ST-SEC01-015-BE-01 | unit file `test_session_time_policy.py` | SessionTimePolicy |
| 3 | ST-SEC01-015-BE-02 | supporting test only | AdminSessionModel, SessionRepository |
| 4 | ST-SEC01-015-BE-03 | TC-SEC01-015-S01; unit file `test_session_service.py` | SessionService |
| 5 | ST-SEC01-015-BE-04 | TC-SEC01-015-S02; unit file `test_session_cookie_service.py` | SessionCookieService |
| 6 | ST-SEC01-015-BE-05 | unit file `test_session_cookie_presenter.py` | SessionCookiePresenter |
| 7 | ST-SEC01-015-FE-01 | supporting test only | ApiClient |

## 5. The sub-tasks

### ST-SEC01-015-BE-01 - SessionTimePolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/session_time_policy.py` - New<br>`backend/libs/accounts/policies/test_session_time_policy.py` - New (unit test beside the class) |
| Classes and methods | **SessionTimePolicy**: `is_idle_expired(now, last_seen)` 15 min, `is_access_expired(now, issued)` 15 min, `is_refresh_expired(now, started)` 8 h |
| What to do | 1. Write the unit test file `backend/libs/accounts/policies/test_session_time_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/policies/session_time_policy.py`.<br>3. Build what the LLD names: SessionTimePolicy: `is_idle_expired(now, last_seen)` 15 min, `is_access_expired(now, issued)` 15 min, `is_refresh_expired(now, started)` 8 h.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/accounts/policies/test_session_time_policy.py` (supporting, no TC id; carries US-SEC01-015 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-015-BE-02 - AdminSessionModel, SessionRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/admin_session_model.py` - New<br>`backend/libs/accounts/repositories/session/contract.py` - New<br>`backend/libs/accounts/repositories/session/database.py` - New<br>`backend/libs/accounts/repositories/session/__init__.py` - New |
| Classes and methods | **AdminSessionModel**, **SessionRepository**: table `admin_sessions` (token hashes only); `get_by_access_hash`, `get_by_refresh_hash`, `insert`, `rotate`, `revoke`, `touch` |
| What to do | 1. Create `backend/libs/accounts/models/admin_session_model.py`; Create `backend/libs/accounts/repositories/session/contract.py`; Create `backend/libs/accounts/repositories/session/database.py`; Create `backend/libs/accounts/repositories/session/__init__.py`.<br>2. Build what the LLD names: AdminSessionModel, SessionRepository: table `admin_sessions` (token hashes only); `get_by_access_hash`, `get_by_refresh_hash`, `insert`, `rotate`, `revoke`, `touch`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-015; the story's cases are closed in ST-SEC01-015-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-015-BE-03 - SessionService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/session_service.py` - New<br>`backend/libs/accounts/services/test_session_service.py` - New (unit test beside the class) |
| Classes and methods | **SessionService**: `create(user, client)`, `validate(access_token)`, `rotate(refresh_token)`, `revoke(session_id)` |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_session_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/session_service.py`.<br>3. Build what the LLD names: SessionService: `create(user, client)`, `validate(access_token)`, `rotate(refresh_token)`, `revoke(session_id)`.<br>4. Steps of `SessionService.create` (LLD 6.3): 1. Two new random values (access, refresh); store hashes and the three expiry times<br>5. Steps of `SessionService.validate` (LLD 6.3): 1. **control:** Apply idle (15 minutes) and token age (15 minutes); update `last_seen`<br>6. Steps of `SessionService.rotate` (LLD 6.3): 1. **control:** Refuse when the refresh value is older than 8 hours since sign-in 2. **control:** Replace the refresh value with a new one; keep the old hash as `previous_refresh_hash` 3. **control:** If the previous value is used again, end the whole session<br>7. Steps of `SessionService.revoke` (LLD 6.3): 1. Sign-out ends the session on the server; later calls are refused<br>8. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-013-BE-01 (SecureTokenService) - story 013<br>ST-SEC01-015-BE-01 (SessionTimePolicy)<br>ST-SEC01-015-BE-02 (SessionRepository) |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_session_service.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).<br>`TC-SEC01-015-S01` (AC-SEC-PLT-38) in `backend/tests/security/test_sessions.py`, `backend/tests/security/test_cookies.py` (card ST-SEC01-015-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`SessionService.create`, `SessionService.revoke`, `SessionService.rotate`, `SessionService.validate`) |
| OWASP | A07 · AC-SEC-PLT-38 · Idle 15 minutes, token 15 minutes, refresh 8 hours rotating, server-side sign-out (SessionService.validate) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-38` passes, and `@owasp A07 AC-SEC-PLT-38` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one)<br>Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue}<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-015-BE-04 - SessionCookieService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/services/session_cookie_service.py` - New<br>`backend/libs/accounts/services/test_session_cookie_service.py` - New (unit test beside the class) |
| Classes and methods | **SessionCookieService**: `attributes(kind)` returns HttpOnly, Secure, SameSite=Strict, path, max age for the access and refresh cookies |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_session_cookie_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/session_cookie_service.py`.<br>3. Build what the LLD names: SessionCookieService: `attributes(kind)` returns HttpOnly, Secure, SameSite=Strict, path, max age for the access and refresh cookies.<br>4. Steps of `SessionCookieService.attributes` (LLD 6.3): 1. **control:** HttpOnly, Secure, SameSite=Strict; `__Secure-` prefix; access cookie path `/admin/v1`, refresh cookie path `/admin/v1/auth/refresh`<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) - story 020 |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_session_cookie_service.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).<br>`TC-SEC01-015-S02` (AC-SEC-PLT-40) in `backend/tests/security/test_sessions.py`, `backend/tests/security/test_cookies.py` (card ST-SEC01-015-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`SessionCookieService.attributes`) |
| OWASP | {blue}A07 · AC-SEC-PLT-40 · Cookie HttpOnly, Secure, SameSite; new session value at sign-in (SessionCookieService.attributes){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-40` passes, and `@owasp A07 AC-SEC-PLT-40` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-015-BE-05 - SessionCookiePresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/session_cookie_presenter.py` - New<br>`backend/apps/admin_api/presenters/test_session_cookie_presenter.py` - New (unit test beside the class) |
| Classes and methods | **SessionCookiePresenter**: `attach(response, session)`, `clear(response)` |
| What to do | 1. Write the unit test file `backend/apps/admin_api/presenters/test_session_cookie_presenter.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/presenters/session_cookie_presenter.py`.<br>3. Build what the LLD names: SessionCookiePresenter: `attach(response, session)`, `clear(response)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/admin_api/presenters/test_session_cookie_presenter.py` (supporting, no TC id; carries US-SEC01-015 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-015-BE-06 - TestSessions, TestCookies

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_sessions.py` - New<br>`backend/tests/security/test_cookies.py` - New |
| Classes and methods | **TestSessions**, **TestCookies**: `test_idle_and_old_token_refused`, `test_refresh_rotates_and_signout_ends_session`; `test_cookie_attributes`, `test_new_session_value_at_sign_in` |
| What to do | 1. Create `backend/tests/security/test_sessions.py`, `backend/tests/security/test_cookies.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-015-S01` (AC-SEC-PLT-38): `test_idle_and_old_token_refused`, `test_refresh_rotates_and_signout_ends_session`, `test_new_session_value_at_sign_in`<br>`TC-SEC01-015-S02` (AC-SEC-PLT-40): `test_new_session_value_at_sign_in`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-015-S01, TC-SEC01-015-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-015-FE-01 - ApiClient

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/api-client.ts` - New<br>`frontend/src/lib/api-error.ts` - New |
| Classes and methods | **ApiClient**: `request(path, init)` credentials included, console header on unsafe methods, no token in script; `ApiError.from(body)` reads the standard failure body |
| What to do | 1. Create `frontend/src/lib/api-client.ts`; Create `frontend/src/lib/api-error.ts`.<br>2. Build what the LLD names: ApiClient: `request(path, init)` credentials included, console header on unsafe methods, no token in script; `ApiError.from(body)` reads the standard failure body.<br>3. Steps of `ApiClient.request` (LLD 6.8): 1. **control:** `credentials: include`, no token read or stored; `X-FDAPI-Console` header on unsafe methods 2. Turn a non-2xx body into `ApiError` from the standard body; show only `error.message` and `hint`<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-021-BE-03 (OriginAllowListMiddleware) - story 021 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a Vitest unit test beside the file{/blue} that carries US-SEC01-015; the story's cases are closed in ST-SEC01-015-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`ApiClient.request`) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/01-Login/HF-LGN-01-admin-login.html`, state: sign-in failure state (shows the standard message only; page by EPIC-LGN-01). Test ids: UX-LGN01-sign-in-failed. This epic has no screen and no UX case (LLD section 10); the screen epic that shows the piece owns the UX test. |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-015-BE-06); {blue}test_<branch> names are Suggested{/blue}<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-015-BE-01 | - | - | `backend/libs/accounts/policies/session_time_policy.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-015-BE-02 | - | - | `backend/libs/accounts/models/admin_session_model.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-015-BE-03 | AC-SEC01-015-01 | TC-SEC01-015-S01 | `backend/libs/accounts/services/session_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-015-BE-04 | AC-SEC01-015-02 | TC-SEC01-015-S02 | `backend/libs/accounts/services/session_cookie_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-015-BE-05 | - | - | `backend/apps/admin_api/presenters/session_cookie_presenter.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-015-BE-06 | AC-SEC01-015-01, AC-SEC01-015-02 | TC-SEC01-015-S01, TC-SEC01-015-S02 | `backend/tests/security/test_sessions.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-015-FE-01 | - | - | `frontend/src/lib/api-client.ts` | EPIC-SEC-01 LLD 6.8 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | LLD point 1: Opaque session values or signed tokens (Annex D says "access token and refresh token in cookies") | {blue}Opaque random values, hashes in `admin_sessions`; lets sign-out and role change act at once. `JWT_SECRET` leaves `.env.example`{/blue} | Open |
| 2 | LLD point 12: Sign-in and second-factor pages are in 9c of this epic, but the epic has no screen | {blue}EPIC-LGN-01 draws the pages from HF-LGN-01; this epic delivers `AuthService`, `signInSchema`, `ApiClient`, `sessionStore` and the server classes{/blue} | Open |
| 3 | LLD point 13: Owner of `admin_users`, `admin_sessions`, `mfa_factors`, `tenants` (minimal) | {blue}This epic creates the security tables and a minimal `tenants`; EPIC-PLT-01, PLT-04, TEN-09 and LGN-01 add columns by their own migrations{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
