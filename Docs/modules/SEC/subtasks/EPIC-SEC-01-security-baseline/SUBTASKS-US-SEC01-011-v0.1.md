# Sub-tasks US-SEC01-011 Input handling: size, page and rate limits - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-011 Input handling: size, page and rate limits (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 8 (011-BE-01, 011-BE-02, 011-BE-03, 011-BE-04, 011-BE-05, 011-BE-06, 011-BE-07, 011-BE-08) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want a request beyond the stated size, page size or rate to be refused or limited with the standard error.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-011-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-011-01 | AC-SEC-PLT-21 (security) | Given a request beyond the stated size, page size or rate, when it is sent, then it is refused or limited with the standard error. | TC-SEC01-011-S01 | `TC-SEC01-011-S01`: `backend/tests/security/test_limits.py` (ST-SEC01-011-BE-07): `test_oversize_body_413`, `test_page_size_capped`, `test_rate_limit_429_with_retry_after` | ST-SEC01-011-BE-04, ST-SEC01-011-BE-07 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-008-BE-03 | US-SEC01-008 - PayloadTooLargeException, InvalidImageException | ST-SEC01-011-BE-01 |
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-011-BE-04 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-011-BE-07 |
| ST-SEC01-016-BE-05 | US-SEC01-016 - ChallengeCacheService | ST-SEC01-011-BE-08 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-011-BE-07: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-011-BE-07 | TC-SEC01-011-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_limits.py` |
| 2 | ST-SEC01-011-BE-01 | unit file `test_request_limit_service.py` | RequestLimitService |
| 3 | ST-SEC01-011-BE-02 | unit file `test_body_size_middleware.py` | BodySizeMiddleware |
| 4 | ST-SEC01-011-BE-03 | unit file `test_admin_body_size_middleware.py` | AdminBodySizeMiddleware |
| 5 | ST-SEC01-011-BE-05 | unit file `test_key_cache_service.py` | KeyCacheService |
| 6 | ST-SEC01-011-BE-06 | unit file `test_rate_limit_dependency.py` | RateLimitDependency |
| 7 | ST-SEC01-011-BE-04 | TC-SEC01-011-S01; unit file `test_rate_limit_service.py` | RateLimitService, RateLimitedException |
| 8 | ST-SEC01-011-BE-08 | supporting test only | (door) |

## 5. The sub-tasks

### ST-SEC01-011-BE-01 - RequestLimitService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/request_limit_service.py` - New<br>`backend/libs/common/services/test_request_limit_service.py` - New (unit test beside the class) |
| Classes and methods | **RequestLimitService**: `check_content_length(header, cap)`, `counting_stream(stream, cap)`, `cap_decompressed(stream, cap)`, `cap_page_size(limit)` |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_request_limit_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/request_limit_service.py`.<br>3. Build what the LLD names: RequestLimitService: `check_content_length(header, cap)`, `counting_stream(stream, cap)`, `cap_decompressed(stream, cap)`, `cap_page_size(limit)`.<br>4. Steps of `RequestLimitService` (LLD 6.2): 1. **control:** Refuse a `Content-Length` above the cap before reading; count streamed bytes; cap decompressed gzip output<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-008-BE-03 (PayloadTooLargeException) - story 008 |
| Test first | Unit test beside the class: `backend/libs/common/services/test_request_limit_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).<br>`TC-SEC01-008-S01` (AC-SEC-PLT-15, story of the criterion owner) runs in the security suite |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`RequestLimitService`) |
| OWASP | A04 · AC-SEC-PLT-15 · Oversize image is refused with 413 before decoding (second code) (RequestLimitService.check_content_length) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A04 AC-SEC-PLT-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-011-BE-02 - BodySizeMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/middleware/body_size_middleware.py` - New<br>`backend/apps/recognition_api/middleware/test_body_size_middleware.py` - New (unit test beside the class) |
| Classes and methods | **BodySizeMiddleware**: `__call__(scope, receive, send)` answers 413 over the cap |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/middleware/test_body_size_middleware.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/middleware/body_size_middleware.py`.<br>3. Build what the LLD names: BodySizeMiddleware: `__call__(scope, receive, send)` answers 413 over the cap.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/recognition_api/middleware/test_body_size_middleware.py` (supporting, no TC id; carries US-SEC01-011 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-011-BE-07); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-011-BE-03 - AdminBodySizeMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/admin_body_size_middleware.py` - New<br>`backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` - New (unit test beside the class) |
| Classes and methods | **AdminBodySizeMiddleware**: same rule, own cap for bulk upload |
| What to do | 1. Write the unit test file `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/middleware/admin_body_size_middleware.py`.<br>3. Build what the LLD names: AdminBodySizeMiddleware: same rule, own cap for bulk upload.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` (supporting, no TC id; carries US-SEC01-011 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-011-BE-07); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-011-BE-04 - RateLimitService, RateLimitedException

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/cache/services/rate_limit_service.py` - New<br>`backend/libs/cache/errors/rate_limited_exception.py` - New<br>`backend/libs/cache/services/test_rate_limit_service.py` - New (unit test beside the class) |
| Classes and methods | **RateLimitService**, **RateLimitedException**: `hit(bucket, limit, window_seconds)` returns allowed, remaining, retry_after; `RATE_LIMITED` (429) |
| What to do | 1. Write the unit test file `backend/libs/cache/services/test_rate_limit_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/cache/services/rate_limit_service.py`; Create `backend/libs/cache/errors/rate_limited_exception.py`.<br>3. Build what the LLD names: RateLimitService, RateLimitedException: `hit(bucket, limit, window_seconds)` returns allowed, remaining, retry_after; `RATE_LIMITED` (429).<br>4. Steps of `RateLimitService.hit` (LLD 6.2): 1. One atomic counter per bucket and window in Redis (`INCR` then `EXPIRE` in one script) 2. **Over the limit: `RateLimitedException` (429) with `Retry-After`**; headers carry limit and remaining (default 600 per key per minute) 3. {blue}Redis down: the device-API key limit falls back to an in-process counter; sign-in limits refuse (fail closed){/blue}<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-011-BE-06 (RateLimitDependency)<br>ST-SEC01-020-BE-01 (SecuritySettings) - story 020 |
| Test first | Unit test beside the class: `backend/libs/cache/services/test_rate_limit_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).<br>`TC-SEC01-011-S01` (AC-SEC-PLT-21) in `backend/tests/security/test_limits.py` (card ST-SEC01-011-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`RateLimitService.hit`) |
| OWASP | A04 · AC-SEC-PLT-21 · Size, page and rate limits with the standard error (RateLimitService.hit) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-21` passes, and `@owasp A04 AC-SEC-PLT-21` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-011-BE-05 - KeyCacheService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/cache/services/key_cache_service.py` - New (class owned by EPIC-TEN-05, DR-05)<br>`backend/libs/cache/services/test_key_cache_service.py` - New (unit test beside the class) |
| Classes and methods | **KeyCacheService**: `get(key_id)`, `put(key_id, identity, ttl=60)`, `evict(key_id)` at once on revoke |
| What to do | 1. Write the unit test file `backend/libs/cache/services/test_key_cache_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/cache/services/key_cache_service.py`.<br>3. Build what the LLD names: KeyCacheService: `get(key_id)`, `put(key_id, identity, ttl=60)`, `evict(key_id)` at once on revoke.<br>4. **Register DR-05:** Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/cache/services/test_key_cache_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue}<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-011-BE-06 - RateLimitDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` - New<br>`backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` - New (unit test beside the class) |
| Classes and methods | **RateLimitDependency**: `__call__(principal, response)` sets `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After` |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/dependencies/rate_limit_dependency.py`.<br>3. Build what the LLD names: RateLimitDependency: `__call__(principal, response)` sets `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` (supporting, no TC id; carries US-SEC01-011 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-011-BE-07); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-011-BE-07 - TestLimits

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_limits.py` - New |
| Classes and methods | **TestLimits**: `test_oversize_body_413`, `test_page_size_capped`, `test_rate_limit_429_with_retry_after` |
| What to do | 1. Create `backend/tests/security/test_limits.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-011-S01` (AC-SEC-PLT-21): `test_oversize_body_413`, `test_page_size_capped`, `test_rate_limit_429_with_retry_after`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-011-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-011-BE-08 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` |
| What to do | 1. Open `backend/libs/cache/__init__.py`. Replace the empty `__all__` with the public names of the library: `RateLimitService`, `RateLimitedException`, `KeyCacheService`, `ChallengeCacheService`. |
| Depends on | ST-SEC01-011-BE-04 (RateLimitService)<br>ST-SEC01-011-BE-05 (KeyCacheService)<br>ST-SEC01-016-BE-05 (ChallengeCacheService) - story 016 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-011; the story's cases are closed in ST-SEC01-011-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-011-BE-01 | - | - | `backend/libs/common/services/request_limit_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-02 | - | - | `backend/apps/recognition_api/middleware/body_size_middleware.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-03 | - | - | `backend/apps/admin_api/middleware/admin_body_size_middleware.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-04 | AC-SEC01-011-01 | TC-SEC01-011-S01 | `backend/libs/cache/services/rate_limit_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-05 | - | - | `backend/libs/cache/services/key_cache_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-06 | - | - | `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-07 | AC-SEC01-011-01 | TC-SEC01-011-S01 | `backend/tests/security/test_limits.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-011-BE-08 | - | - | `backend/libs/cache/__init__.py` | EPIC-SEC-01 LLD 6.2 |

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
| 1 | ST-SEC01-011-BE-05: register DR-05 applied. LLD says: KeyCacheService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.{/blue} | Register DR-05 (decided) |
| 2 | TBD-SEC01-B13: numbers depend on Q-001 and Q-017 (Appendix B B-13) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 3 | LLD point 2: Rate limit when Redis is down | {blue}Device API: in-process fallback, sign-in: refuse (fail closed){/blue} | Open |
| 4 | LLD point 15: Same class name in both apps for the thin middleware and dependencies | {blue}Keep (apps never import each other); the two files stay under 25 lines{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
