# Sub-tasks US-API01-008: Integrator developer is protected by size, image-type and rate limits

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want oversized or wrong-type requests and over-limit callers to be refused cleanly, so that the service stays available for everyone and no hostile file is processed.*

| Item | Value |
|---|---|
| Story | US-API01-008 Integrator developer is protected by size, image-type and rate limits (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 5 (BE-01, BE-02, BE-03, BE-04, BE-05) |
| Test-pack card | ST-API01-008-BE-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-008-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-008-01 | AC-API-01-17 | Given any reply, when it is received, then it carries X-Request-Id (the caller's own if sent) and the rate-limit headers X-RateLimit-Limit and X-RateLimit-Remaining. | TC-API01-008-J01 (unit, `backend/apps/recognition_api/middleware/test_enroll_limits.py`); TC-API01-008-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-008-BE-05, ST-API01-008-BE-02, ST-API01-008-BE-01 |
| AC-US-API01-008-02 | AC-SEC-API-01-05 | Given an image that is not JPEG, PNG or WebP by its content, is damaged, is larger than 12 MB, or a request larger than 50 MB compressed, when it is sent, then damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | TC-API01-008-S01 (security test, `backend/tests/security/`) | ST-API01-008-BE-03, ST-API01-008-BE-04, ST-API01-008-BE-01 |
| AC-US-API01-008-03 | AC-SEC-API-01-07 | Given a key that has used its requests per minute (default 600), when another call arrives in the same minute, then the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | TC-API01-008-S02 (security test, `backend/tests/security/`) | ST-API01-008-BE-02, ST-API01-008-BE-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse RateLimitService.check_rate (EPIC-SEC-01) | ST-API01-008-BE-02 |
| Reuse BodySizeMiddleware.dispatch (EPIC-SEC-01) | ST-API01-008-BE-03 |
| Reuse ImageCheckService.check_image (EPIC-SEC-01) | ST-API01-008-BE-04 |
| Reuse RequestIdMiddleware.dispatch (EPIC-SEC-01) | ST-API01-008-BE-05 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-008-BE-01 | all cases of the story as placeholders: TC-API01-008-J01/TC-API01-008-P01, TC-API01-008-S01, TC-API01-008-S02 | tests of backend/apps/recognition_api/middleware/test_enroll_limits.py |
| 2 | ST-API01-008-BE-02 | TC-API01-008-J01, TC-API01-008-P01, TC-API01-008-S02 | RateLimitService.check_rate |
| 3 | ST-API01-008-BE-03 | TC-API01-008-S01 | BodySizeMiddleware.dispatch |
| 4 | ST-API01-008-BE-04 | TC-API01-008-S01 | ImageCheckService.check_image |
| 5 | ST-API01-008-BE-05 | TC-API01-008-J01, TC-API01-008-P01 | RequestIdMiddleware.dispatch |

## 5. The sub-tasks

### ST-API01-008-BE-01 TestEnrollLimits.test_oversize_413_before_read

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/test_enroll_limits.py` (New) |
| Classes and methods | TestEnrollLimits.test_oversize_413_before_read |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-008-J01/TC-API01-008-P01, TC-API01-008-S01, TC-API01-008-S02; named tests: TestEnrollLimits.test_oversize_413_before_read |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-008-BE-02 Wire RateLimitService.check_rate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in rate_limit_dependency.require_rate_limit (per-minute limit and monthly allowance); built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) (not changed here) |
| Classes and methods | RateLimitService.check_rate (platform class; contract -) |
| What to do | Do not rebuild `RateLimitService.check_rate`. Call it from rate_limit_dependency.require_rate_limit (per-minute limit and monthly allowance) (built by backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done<br>**Per DR-15:** When Redis is down the device API falls back to an in-process counter (sign-in is different: it fails closed). Test it. |
| Depends on | Reuse RateLimitService.check_rate (EPIC-SEC-01) |
| Test first | TC-API01-008-J01, TC-API01-008-P01, TC-API01-008-S02 (written first in ST-API01-008-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of RateLimitService.check_rate) |
| OWASP | A04 · AC-SEC-API-01-07 · 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done |
| Prevention checks | Branch table: 429 with Retry-After; ALLOWANCE_EXCEEDED; cache down: in-process counter (DR-15); one case each (TC-API01-008-J01, TC-API01-008-P01, TC-API01-008-S02). Date rule: monthly allowance rolls over at the month change: use the shared day helper; test with the clock at 23:00 local time on the last day of the month. |
| Done when | the security test `S02` of `AC-SEC-API-01-07` passes, and `@owasp A04 AC-SEC-API-01-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-15 value above is used, not the LLD value. |

### ST-API01-008-BE-03 Wire BodySizeMiddleware.dispatch

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app (413 before the body is read)); built in backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01) (not changed here) |
| Classes and methods | BodySizeMiddleware.dispatch (platform class; contract -) |
| What to do | Do not rebuild `BodySizeMiddleware.dispatch`. Call it from main.create_app (413 before the body is read) (built by backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: Request over 50 MB compressed is refused 413 before the body is read |
| Depends on | Reuse BodySizeMiddleware.dispatch (EPIC-SEC-01) |
| Test first | TC-API01-008-S01 (written first in ST-API01-008-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of BodySizeMiddleware.dispatch) |
| OWASP | A04 · AC-SEC-API-01-05 · Request over 50 MB compressed is refused 413 before the body is read |
| Prevention checks | Branch table: 413 before the body is read; a normal body passes; one case each (TC-API01-008-S01). |
| Done when | the security test `S01` of `AC-SEC-API-01-05` passes, and `@owasp A04 AC-SEC-API-01-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-008-BE-04 Wire ImageCheckService.check_image

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/ml_runtime/services/opencv_image_decoder_service.py` (the wiring site, OpenCvImageDecoderService.decode (type by content, 12 MB, damaged)); built in backend/libs/ml_runtime/ (EPIC-SEC-01, Image check; extends the proof-of-concept check) (not changed here) |
| Classes and methods | ImageCheckService.check_image (platform class; contract -) |
| What to do | Do not rebuild `ImageCheckService.check_image`. Call it from OpenCvImageDecoderService.decode (type by content, 12 MB, damaged) (built by backend/libs/ml_runtime/ (EPIC-SEC-01, Image check; extends the proof-of-concept check)). The card is the wiring and the test that proves the control.<br>Controls to prove: An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise; nothing is written to disk |
| Depends on | Reuse ImageCheckService.check_image (EPIC-SEC-01) |
| Test first | TC-API01-008-S01 (written first in ST-API01-008-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of ImageCheckService.check_image) |
| OWASP | A03 · AC-SEC-API-01-05 · An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise; nothing is written to disk |
| Prevention checks | Branch table: INVALID_IMAGE for wrong type, damaged or over 12 MB; nothing written to disk; one case each (TC-API01-008-S01). |
| Done when | the security test `S01` of `AC-SEC-API-01-05` passes, and `@owasp A03 AC-SEC-API-01-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-008-BE-05 Wire RequestIdMiddleware.dispatch

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app (X-Request-Id and X-RateLimit headers)); built in backend/apps/recognition_api/middleware/request_id_middleware.py (EPIC-SEC-01) (not changed here) |
| Classes and methods | RequestIdMiddleware.dispatch (platform class; contract -) |
| What to do | Do not rebuild `RequestIdMiddleware.dispatch`. Call it from main.create_app (X-Request-Id and X-RateLimit headers) (built by backend/apps/recognition_api/middleware/request_id_middleware.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse RequestIdMiddleware.dispatch (EPIC-SEC-01) |
| Test first | TC-API01-008-J01, TC-API01-008-P01 (written first in ST-API01-008-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of RequestIdMiddleware.dispatch) |
| Prevention checks | Branch table: X-Request-Id and rate-limit headers present on 200, 4xx and 5xx; one case each (TC-API01-008-J01, TC-API01-008-P01). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-008-BE-01 | supporting | covered by ST-API01-008-BE-01 | backend/apps/recognition_api/middleware/test_enroll_limits.py | 6.4 |
| ST-API01-008-BE-02 | AC-US-API01-008-01, AC-US-API01-008-03 | TC-API01-008-J01, TC-API01-008-P01, TC-API01-008-S02 | RateLimitService.check_rate | 6.4 |
| ST-API01-008-BE-03 | AC-US-API01-008-02 | TC-API01-008-S01 | BodySizeMiddleware.dispatch | 6.4 |
| ST-API01-008-BE-04 | AC-US-API01-008-02 | TC-API01-008-S01 | ImageCheckService.check_image | 6.4 |
| ST-API01-008-BE-05 | AC-US-API01-008-01 | TC-API01-008-J01, TC-API01-008-P01 | RequestIdMiddleware.dispatch | 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
