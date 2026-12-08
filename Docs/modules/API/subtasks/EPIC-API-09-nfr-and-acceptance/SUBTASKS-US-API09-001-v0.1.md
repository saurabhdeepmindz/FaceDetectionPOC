# Sub-tasks US-API09-001 Request size and rate limits on every call - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-001 Request size and rate limits on every call (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 8 (001-BE-01, 001-BE-02, 001-BE-03, 001-BE-04, 001-BE-05, 001-BE-06, 001-BE-07, 001-BE-08) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want clear limits on image size, body size and request rate so that one caller cannot overload the service and I know the answer when I pass a limit.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-001-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-001-01 | AC-API-09-13 | Oversized image refused. Given an image over 12 MB or a compressed body over 50 MB, when it is sent, then the answer is HTTP 413 and nothing is processed. | TC-API09-001-J01<br>TC-API09-001-P01 | `TC-API09-001-J01`: `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (ST-API09-001-BE-06): `test_over_12mb_refused`, `test_small_image_untouched`<br>`TC-API09-001-P01`: `backend/tests/api/test_limits_headers.py` (ST-API09-001-BE-07): `test_413_nothing_processed` | ST-API09-001-BE-01, ST-API09-001-BE-06, ST-API09-001-BE-07 |
| AC-API09-001-02 | AC-API-09-14 | Large image downscaled. Given an image with a longest side over 1280 pixels and within the size limit, when it is processed, then it is downscaled to 1280 pixels before use and the result is returned as normal. | TC-API09-001-J02<br>TC-API09-001-P02 | `TC-API09-001-J02`: `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (ST-API09-001-BE-06): `test_1280_downscale`, `test_small_image_untouched`<br>`TC-API09-001-P02`: `backend/tests/api/test_limits_headers.py` (ST-API09-001-BE-07): `test_downscaled_result_normal` | ST-API09-001-BE-01, ST-API09-001-BE-03, ST-API09-001-BE-04, ST-API09-001-BE-06, ST-API09-001-BE-07 |
| AC-API09-001-03 | AC-API-09-15 | Rate limit per key. Given a key sends more than its limit in a minute (default 600), when the next call arrives, then the answer is 429 `RATE_LIMITED` with `Retry-After`; every reply carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`. | TC-API09-001-J03<br>TC-API09-001-P03 | `TC-API09-001-J03`: no J test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2<br>`TC-API09-001-P03`: `backend/tests/api/test_limits_headers.py` (ST-API09-001-BE-07): `test_429_with_retry_after_and_headers` | ST-API09-001-BE-05, ST-API09-001-BE-07 |
| AC-API09-001-04 | AC-SEC-API-09-09 (security) | {blue}Compressed body cannot hide size. Given a gzip body within 50 MB compressed that expands far beyond a safe size, when it is read, then reading stops at the decompressed limit and the request is refused.{/blue} | TC-API09-001-S01 | `TC-API09-001-S01`: `backend/tests/security/test_size_and_rate_limits.py` (ST-API09-001-BE-08): `test_gzip_bomb_stops_at_decompressed_limit` | ST-API09-001-BE-01, ST-API09-001-BE-08 |
| AC-API09-001-05 | AC-SEC-API-09-10 (security) | {blue}Limits are per key. Given one key floods the service, when another tenant's key calls, then the other key is not slowed by the first key's limit.{/blue} | TC-API09-001-S02 | `TC-API09-001-S02`: `backend/tests/security/test_size_and_rate_limits.py` (ST-API09-001-BE-08): `test_one_key_flood_does_not_slow_other_key` | ST-API09-001-BE-08 |
| AC-API09-001-06 | AC-SEC-API-09-11 (security) | Standard error for every refusal. Given a 401, 403, 413 or 429 answer, when the body is read, then it is the standard failure body with no stack, path, query or library name. | TC-API09-001-S03 | `TC-API09-001-S03`: `backend/tests/security/test_size_and_rate_limits.py` (ST-API09-001-BE-08): `test_refusals_use_standard_body` | ST-API09-001-BE-08 |

Contract owned: C-API09-01. It is a rule every call follows, not a route.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse LimitSettings (EPIC-API-08) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-01, ST-API09-001-BE-03 |
| Reuse BodySizeMiddleware (EPIC-SEC-01, ST-SEC01-011-BE-02; built there) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-01 |
| Reuse ErrorPresenter (EPIC-SEC-01, ST-SEC01-026-BE-04) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-01 |
| Reuse PayloadTooLargeException (EPIC-SEC-01, ST-SEC01-008-BE-03; built there) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-02 |
| Reuse ImageDecoderService (EPIC-API-07) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-03 |
| Reuse RateLimitService (EPIC-SEC-01, ST-SEC01-011-BE-04; built there) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-05 |
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-001-BE-07, ST-API09-001-BE-08 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-001-BE-08: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-001-BE-08 | TC-API09-001-S01, TC-API09-001-S02, TC-API09-001-S03 (all cases of the story, as placeholders) | `backend/tests/security/test_size_and_rate_limits.py` |
| 2 | ST-API09-001-BE-06 | TC-API09-001-J01, TC-API09-001-J02 | `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (tests only) |
| 3 | ST-API09-001-BE-07 | TC-API09-001-P01, TC-API09-001-P02, TC-API09-001-P03 | `backend/tests/api/test_limits_headers.py` (tests only) |
| 4 | ST-API09-001-BE-02 | supporting test only | PayloadTooLargeException |
| 5 | ST-API09-001-BE-04 | TC-API09-001-J02, TC-API09-001-P02 | ImageDownscaleService |
| 6 | ST-API09-001-BE-03 | TC-API09-001-J02, TC-API09-001-P02 | UploadSizeGuard |
| 7 | ST-API09-001-BE-01 | TC-API09-001-J01, TC-API09-001-P01, TC-API09-001-J02, TC-API09-001-P02, TC-API09-001-S01 | BodySizeMiddleware |
| 8 | ST-API09-001-BE-05 | TC-API09-001-J03, TC-API09-001-P03 | RateLimitService |

## 5. The sub-tasks

### ST-API09-001-BE-01 - BodySizeMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/middleware/body_size_middleware.py` - Extend (file created by EPIC-SEC-01 ST-SEC01-011-BE-02) |
| Classes and methods | `BodySizeMiddleware`: `dispatch`, `_read_with_cap`. Stops reading a gzip body at the decompressed limit ({blue}suggested{/blue}, AC-SEC-API-09-09); body over 50 MB compressed gives 413 with nothing processed |
| What to do | 1. Extend `backend/apps/recognition_api/middleware/body_size_middleware.py`.<br>2. Build what the LLD names: `BodySizeMiddleware`: `dispatch`, `_read_with_cap`. Stops reading a gzip body at the decompressed limit ({blue}suggested{/blue}, AC-SEC-API-09-09); body over 50 MB compressed gives 413 with nothing processed.<br>3. Steps of BodySizeMiddleware.dispatch (LLD 6.1): 1. Read `Content-Length`; over the 50 MB limit gives 413 at once (control A04). 2. `_read_with_cap`: stream the body; for a gzip body count decompressed bytes and stop at the decompressed limit (control A04, blue). 3. Hand the body to the route; images pass `UploadSizeGuard.check_image` later in the pipeline. 4. Every refusal is the standard failure body without stack, path or library name (control A05).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-API09-001-BE-03 (UploadSizeGuard)<br>Reuse LimitSettings (EPIC-API-08)<br>Reuse BodySizeMiddleware (EPIC-SEC-01, ST-SEC01-011-BE-02; built there)<br>Reuse ErrorPresenter (EPIC-SEC-01, ST-SEC01-026-BE-04) |
| Test first | `TC-API09-001-J01` (AC-API-09-13) in `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (card ST-API09-001-BE-06)<br>`TC-API09-001-P01` (AC-API-09-13) in `backend/tests/api/test_limits_headers.py` (card ST-API09-001-BE-07)<br>`TC-API09-001-J02` (AC-API-09-14) in `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (card ST-API09-001-BE-06)<br>`TC-API09-001-P02` (AC-API-09-14) in `backend/tests/api/test_limits_headers.py` (card ST-API09-001-BE-07)<br>`TC-API09-001-S01` (AC-SEC-API-09-09) in `backend/tests/security/test_size_and_rate_limits.py` (card ST-API09-001-BE-08) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (BodySizeMiddleware.dispatch) |
| OWASP | {blue}A04 · AC-SEC-API-09-09 · A gzip body within 50 MB compressed cannot expand past the decompressed limit (BodySizeMiddleware._read_with_cap){/blue} |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-09` passes, and `@owasp A04 AC-SEC-API-09-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-API09-001-BE-08); {blue}test_<branch> names are Suggested{/blue} |


### ST-API09-001-BE-02 - PayloadTooLargeException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/payload_too_large_exception.py` - New |
| Classes and methods | `PayloadTooLargeException`. HTTP 413; reason code name is {blue}suggested{/blue} `PAYLOAD_TOO_LARGE` (Annex D.5 lists none: TBD-API09-B05) |
| What to do | 1. Create `backend/libs/common/errors/payload_too_large_exception.py`.<br>2. Build what the LLD names: `PayloadTooLargeException`. HTTP 413; reason code name is {blue}suggested{/blue} `PAYLOAD_TOO_LARGE` (Annex D.5 lists none: TBD-API09-B05).<br>3. **Register DR-10:** `PayloadTooLargeException` belongs to EPIC-SEC-01 (ST-SEC01-008-BE-03) and the reason code `PAYLOAD_TOO_LARGE` (413) is agreed in DR-16. This card does not create the file: it checks the reason code and the 413 mapping and adds the test for this epic.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | Reuse PayloadTooLargeException (EPIC-SEC-01, ST-SEC01-008-BE-03; built there) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-API09-001; the story's cases are closed in ST-API09-001-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-001-BE-03 - UploadSizeGuard

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/upload_size_guard_service.py` - New |
| Classes and methods | `UploadSizeGuard`: `check_image`. Image over 12 MB gives `PayloadTooLargeException`; then calls the downscale |
| What to do | 1. Create `backend/libs/ml_runtime/services/upload_size_guard_service.py`.<br>2. Build what the LLD names: `UploadSizeGuard`: `check_image`. Image over 12 MB gives `PayloadTooLargeException`; then calls the downscale.<br>3. Steps of UploadSizeGuard.check_image (LLD 6.1): 1. Refuse an image over 12 MB (per image; TBD-API09-B05) with `PayloadTooLargeException`. 2. Downscale when the longest side is over 1280 px. 3. Return the image to the decoder; no copy is written (EPIC-API-07).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-API09-001-BE-02 (PayloadTooLargeException)<br>ST-API09-001-BE-04 (ImageDownscaleService)<br>Reuse ImageDecoderService (EPIC-API-07)<br>Reuse LimitSettings (EPIC-API-08) |
| Test first | `TC-API09-001-J02` (AC-API-09-14) in `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (card ST-API09-001-BE-06)<br>`TC-API09-001-P02` (AC-API-09-14) in `backend/tests/api/test_limits_headers.py` (card ST-API09-001-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (UploadSizeGuard.check_image) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-001-BE-04 - ImageDownscaleService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/image_downscale_service.py` - New |
| Classes and methods | `ImageDownscaleService`: `downscale`. Longest side over 1280 px is reduced to 1280 before use; runs in the bounded pool |
| What to do | 1. Create `backend/libs/ml_runtime/services/image_downscale_service.py`.<br>2. Build what the LLD names: `ImageDownscaleService`: `downscale`. Longest side over 1280 px is reduced to 1280 before use; runs in the bounded pool.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-001-J02` (AC-API-09-14) in `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` (card ST-API09-001-BE-06)<br>`TC-API09-001-P02` (AC-API-09-14) in `backend/tests/api/test_limits_headers.py` (card ST-API09-001-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-001-BE-05 - RateLimitService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/rate_limit_service.py` - Reuse (file created by EPIC-SEC-01 ST-SEC01-011-BE-04) |
| Classes and methods | `RateLimitService`: `check`. Reuse; headers `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After` |
| What to do | 1. Do not change (reuse) `backend/libs/cache/services/rate_limit_service.py`.<br>2. Build what the LLD names: `RateLimitService`: `check`. Reuse; headers `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | Reuse RateLimitService (EPIC-SEC-01, ST-SEC01-011-BE-04; built there) |
| Test first | `TC-API09-001-J03` (AC-API-09-15): no J test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-001-P03` (AC-API-09-15) in `backend/tests/api/test_limits_headers.py` (card ST-API09-001-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-API09-001-BE-06 - TestUploadSizeGuard

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` - New |
| Classes and methods | `TestUploadSizeGuard`: `test_over_12mb_refused`, `test_1280_downscale`, `test_small_image_untouched` |
| What to do | 1. Create `backend/libs/ml_runtime/services/test_upload_size_guard_service.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | ST-API09-001-BE-03 (UploadSizeGuard) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-001-J01` (AC-API-09-13): `test_over_12mb_refused`, `test_small_image_untouched`<br>`TC-API09-001-J02` (AC-API-09-14): `test_1280_downscale`, `test_small_image_untouched` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-001-BE-07 - TestLimitsHeaders, TestContractEveryCall

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_limits_headers.py` - New |
| Classes and methods | `TestLimitsHeaders`: `test_413_nothing_processed`, `test_downscaled_result_normal`, `test_429_with_retry_after_and_headers`; `TestContractEveryCall`: `test_c_api09_01_limits_on_every_route` |
| What to do | 1. Create `backend/tests/api/test_limits_headers.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-001-P01` (AC-API-09-13): `test_413_nothing_processed`<br>`TC-API09-001-P02` (AC-API-09-14): `test_downscaled_result_normal`<br>`TC-API09-001-P03` (AC-API-09-15): `test_429_with_retry_after_and_headers` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-001-BE-08 - TestSizeAndRateLimits

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_size_and_rate_limits.py` - New |
| Classes and methods | `TestSizeAndRateLimits`: `test_gzip_bomb_stops_at_decompressed_limit`, `test_one_key_flood_does_not_slow_other_key`, `test_refusals_use_standard_body` |
| What to do | 1. Create `backend/tests/security/test_size_and_rate_limits.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-001-S01` (AC-SEC-API-09-09): `test_gzip_bomb_stops_at_decompressed_limit`<br>`TC-API09-001-S02` (AC-SEC-API-09-10): `test_one_key_flood_does_not_slow_other_key`<br>`TC-API09-001-S03` (AC-SEC-API-09-11): `test_refusals_use_standard_body`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| OWASP | {blue}A04 · AC-SEC-API-09-10 · One key's flood does not slow another tenant's key (RateLimitService.check){/blue}<br>A05 · AC-SEC-API-09-11 · Every 401, 403, 413 and 429 uses the standard failure body without stack, path, query or library name (ErrorPresenter.present) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-001-J01, TC-API09-001-P01, TC-API09-001-J02, TC-API09-001-P02, TC-API09-001-J03, TC-API09-001-P03, TC-API09-001-S01, TC-API09-001-S02, TC-API09-001-S03; the security test `S02` of `AC-SEC-API-09-10` passes, and `@owasp A04 AC-SEC-API-09-10` is in the class block of the pseudo-code; the security test `S03` of `AC-SEC-API-09-11` passes, and `@owasp A05 AC-SEC-API-09-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-001-BE-01 | AC-API09-001-01, AC-API09-001-02, AC-API09-001-04 | TC-API09-001-J01, TC-API09-001-P01, TC-API09-001-J02, TC-API09-001-P02, TC-API09-001-S01 | `backend/apps/recognition_api/middleware/body_size_middleware.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-02 | - | - | `backend/libs/common/errors/payload_too_large_exception.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-03 | AC-API09-001-02 | TC-API09-001-J02, TC-API09-001-P02 | `backend/libs/ml_runtime/services/upload_size_guard_service.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-04 | AC-API09-001-02 | TC-API09-001-J02, TC-API09-001-P02 | `backend/libs/ml_runtime/services/image_downscale_service.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-05 | AC-API09-001-03 | TC-API09-001-J03, TC-API09-001-P03 | `backend/libs/cache/services/rate_limit_service.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-06 | AC-API09-001-01, AC-API09-001-02 | TC-API09-001-J01, TC-API09-001-P01, TC-API09-001-J02, TC-API09-001-P02 | `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-07 | AC-API09-001-01, AC-API09-001-02, AC-API09-001-03 | TC-API09-001-J01, TC-API09-001-P01, TC-API09-001-J02, TC-API09-001-P02, TC-API09-001-J03, TC-API09-001-P03 | `backend/tests/api/test_limits_headers.py` | EPIC-API-09 LLD 6.1 |
| ST-API09-001-BE-08 | AC-API09-001-04, AC-API09-001-05, AC-API09-001-06 | TC-API09-001-S01, TC-API09-001-S02, TC-API09-001-S03 | `backend/tests/security/test_size_and_rate_limits.py` | EPIC-API-09 LLD 6.1 |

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
| 1 | ST-API09-001-BE-02: register DR-10 applied. LLD says: new file in this epic. | {blue}Written as the register says: `PayloadTooLargeException` belongs to EPIC-SEC-01 (ST-SEC01-008-BE-03) and the reason code `PAYLOAD_TOO_LARGE` (413) is agreed in DR-16. This card does not create the file: it checks the reason code and the 413 mapping and adds the test for this epic.{/blue} | Register DR-10 (decided) |
| 2 | TBD-API09-B05: 413 code and per-image or per-request size (Appendix B B-05) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 3 | LLD point B-05: 413 code and size per image or per request. | {blue}Add 413 and the three values to Annex D; 12 MB per image.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
