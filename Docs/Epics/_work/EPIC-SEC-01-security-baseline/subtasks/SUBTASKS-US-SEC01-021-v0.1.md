# Sub-tasks US-SEC01-021 Configuration and delivery: header set, cross-origin allow-list and no-store - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-021 Configuration and delivery: header set, cross-origin allow-list and no-store (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (021-BE-01, 021-BE-02, 021-BE-03, 021-BE-04, 021-FE-01) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want every response to carry the project's header set, a request from an origin not on the allow-list to be refused, and sensitive responses to tell browsers and proxies not to store them.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-021-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-021-01 | AC-SEC-PLT-10 (security) | {blue}Given a response that carries sensitive data (sign-in, personal data, keys, exports), when it is returned, then it tells browsers and proxies not to store it.{/blue} | TC-SEC01-021-S01 | `TC-SEC01-021-S01`: `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py` (ST-SEC01-021-BE-04): `test_no_store_on_sensitive_routes` | ST-SEC01-021-BE-01, ST-SEC01-021-BE-04 |
| AC-SEC01-021-02 | AC-SEC-PLT-25 (security) | {blue}Given any response, when its headers are read, then the project's header set is present (content policy, no content-type guessing, frame protection, referrer policy, transport policy).{/blue} | TC-SEC01-021-S02 | `TC-SEC01-021-S02`: `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py` (ST-SEC01-021-BE-04): `test_header_set_on_sample_of_routes` | ST-SEC01-021-BE-01, ST-SEC01-021-BE-04 |
| AC-SEC01-021-03 | AC-SEC-PLT-26 (security) | {blue}Given a request from an origin that is not on the allow-list, when it is made, then it is refused.{/blue} | TC-SEC01-021-S03 | `TC-SEC01-021-S03`: `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py` (ST-SEC01-021-BE-04): `test_unlisted_origin_refused` | ST-SEC01-021-BE-03, ST-SEC01-021-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-021-BE-03 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-021-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-021-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-021-BE-04 | TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03 (all cases of the story, as placeholders) | `backend/tests/security/test_headers.py` |
| 2 | ST-SEC01-021-BE-01 | TC-SEC01-021-S01, TC-SEC01-021-S02; unit file `test_security_header_service.py` | SecurityHeaderService, NoStorePolicy |
| 3 | ST-SEC01-021-BE-02 | unit file `test_security_headers_middleware.py` | SecurityHeadersMiddleware |
| 4 | ST-SEC01-021-BE-03 | TC-SEC01-021-S03; unit file `test_origin_allow_list_middleware.py` | OriginAllowListMiddleware |
| 5 | ST-SEC01-021-FE-01 | supporting test only | buildSecurityHeaders |

## 5. The sub-tasks

### ST-SEC01-021-BE-01 - SecurityHeaderService, NoStorePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/security_header_service.py` - New<br>`backend/libs/common/policies/no_store_policy.py` - New<br>`backend/libs/common/services/test_security_header_service.py` - New (unit test beside the class) |
| Classes and methods | **SecurityHeaderService**, **NoStorePolicy**: `headers_for(kind)` the header set of section 6.5; `NoStorePolicy.applies(path)` (every route except health) |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_security_header_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/security_header_service.py`; Create `backend/libs/common/policies/no_store_policy.py`.<br>3. Build what the LLD names: SecurityHeaderService, NoStorePolicy: `headers_for(kind)` the header set of section 6.5; `NoStorePolicy.applies(path)` (every route except health).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_security_header_service.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).<br>`TC-SEC01-021-S01` (AC-SEC-PLT-10) in `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py` (card ST-SEC01-021-BE-04)<br>`TC-SEC01-021-S02` (AC-SEC-PLT-25) in `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py` (card ST-SEC01-021-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| OWASP | {blue}A02 · AC-SEC-PLT-10 · No-store on every response except health (NoStorePolicy.applies){/blue}<br>{blue}A05 · AC-SEC-PLT-25 · The project header set is added to every response (SecurityHeaderService.headers_for){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-10` passes, and `@owasp A02 AC-SEC-PLT-10` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-25` passes, and `@owasp A05 AC-SEC-PLT-25` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-021-BE-02 - SecurityHeadersMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/middleware/security_headers_middleware.py` - New<br>`backend/apps/admin_api/middleware/security_headers_middleware.py` - New<br>`backend/apps/recognition_api/middleware/test_security_headers_middleware.py` - New (unit test beside the class) |
| Classes and methods | **SecurityHeadersMiddleware**: `__call__(scope, receive, send)` adds the set and `Cache-Control: no-store`; one file in each app |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/middleware/test_security_headers_middleware.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/middleware/security_headers_middleware.py`; Create `backend/apps/admin_api/middleware/security_headers_middleware.py`.<br>3. Build what the LLD names: SecurityHeadersMiddleware: `__call__(scope, receive, send)` adds the set and `Cache-Control: no-store`; one file in each app.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/recognition_api/middleware/test_security_headers_middleware.py` (supporting, no TC id; carries US-SEC01-021 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-021-BE-04); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-021-BE-03 - OriginAllowListMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/origin_allow_list_middleware.py` - New<br>`backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` - New (unit test beside the class) |
| Classes and methods | **OriginAllowListMiddleware**: `__call__(scope, receive, send)` refuses an `Origin` not on the list; refuses an unsafe method without the console header (second defence against cross-site requests) |
| What to do | 1. Write the unit test file `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/middleware/origin_allow_list_middleware.py`.<br>3. Build what the LLD names: OriginAllowListMiddleware: `__call__(scope, receive, send)` refuses an `Origin` not on the list; refuses an unsafe method without the console header (second defence against cross-site requests).<br>4. Steps of `OriginAllowListMiddleware.__call__` (LLD 6.5): 1. **control:** Refuse an `Origin` not on the list; refuse an unsafe method with a cookie and no `X-FDAPI-Console` header<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) - story 020 |
| Test first | Unit test beside the class: `backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py` (supporting, no TC id; carries US-SEC01-021 and the criterion).<br>`TC-SEC01-021-S03` (AC-SEC-PLT-26) in `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py` (card ST-SEC01-021-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`OriginAllowListMiddleware.__call__`) |
| OWASP | {blue}A05 · AC-SEC-PLT-26 · Origin allow-list from settings, no wildcard; unsafe methods need the console header (OriginAllowListMiddleware.__call__){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-26` passes, and `@owasp A05 AC-SEC-PLT-26` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-021-BE-04); {blue}test_<branch> names are Suggested{/blue}<br>Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-021-BE-04 - TestHeaders, TestCors

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_headers.py` - New<br>`backend/tests/security/test_cors.py` - New |
| Classes and methods | **TestHeaders**, **TestCors**: `test_header_set_on_sample_of_routes`, `test_no_store_on_sensitive_routes`; `test_unlisted_origin_refused` |
| What to do | 1. Create `backend/tests/security/test_headers.py`, `backend/tests/security/test_cors.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-021-S01` (AC-SEC-PLT-10): `test_no_store_on_sensitive_routes`<br>`TC-SEC01-021-S02` (AC-SEC-PLT-25): `test_header_set_on_sample_of_routes`<br>`TC-SEC01-021-S03` (AC-SEC-PLT-26): `test_unlisted_origin_refused`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-021-FE-01 - buildSecurityHeaders

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/next.config.ts` - New<br>`frontend/src/lib/security-headers.ts` - New |
| Classes and methods | **buildSecurityHeaders**: `buildSecurityHeaders()` for `next.config.ts`; `buildCsp(nonce)` used by `src/proxy.ts` of the shell (EPIC-LGN-01) |
| What to do | 1. Create `frontend/next.config.ts`; Create `frontend/src/lib/security-headers.ts`.<br>2. Build what the LLD names: buildSecurityHeaders: `buildSecurityHeaders()` for `next.config.ts`; `buildCsp(nonce)` used by `src/proxy.ts` of the shell (EPIC-LGN-01).<br>3. Steps of `buildSecurityHeaders` (LLD 6.8): 1. Return the console header set of section 6.5 for `next.config.ts`<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-021-BE-01 (SecurityHeaderService) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a Vitest unit test beside the file{/blue} that carries US-SEC01-021; the story's cases are closed in ST-SEC01-021-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`buildSecurityHeaders`) |
| HF reference | Not applicable: no screen of its own; the piece appears inside the screens of other epics (LLD 6.8). No UX test id here. |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-021-BE-01 | AC-SEC01-021-01, AC-SEC01-021-02 | TC-SEC01-021-S01, TC-SEC01-021-S02 | `backend/libs/common/services/security_header_service.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-021-BE-02 | - | - | `backend/apps/recognition_api/middleware/security_headers_middleware.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-021-BE-03 | AC-SEC01-021-03 | TC-SEC01-021-S03 | `backend/apps/admin_api/middleware/origin_allow_list_middleware.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-021-BE-04 | AC-SEC01-021-01, AC-SEC01-021-02, AC-SEC01-021-03 | TC-SEC01-021-S01, TC-SEC01-021-S02, TC-SEC01-021-S03 | `backend/tests/security/test_headers.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-021-FE-01 | - | - | `frontend/next.config.ts` | EPIC-SEC-01 LLD 6.8 |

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
| 1 | TBD-SEC01-B15: header set (Appendix B B-15) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point 5: Exact header set (B-15) | {blue}Table of section 6.5{/blue} | Open |
| 3 | LLD point 15: Same class name in both apps for the thin middleware and dependencies | {blue}Keep (apps never import each other); the two files stay under 25 lines{/blue} | Open |
| 4 | LLD point 18: Cross-site request defence for cookie sign-in | {blue}SameSite=Strict plus the `Origin` check plus the `X-FDAPI-Console` header on unsafe methods{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
