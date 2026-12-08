# Sub-tasks US-API05-005 Rate limit headers and HTTPS-only rule (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Platform operator I want a per-key limit on every call and plain HTTP refused, so that one terminal cannot overload the service and secrets are not sent in clear.

| Item | Value |
|---|---|
| Story | US-API05-005 Rate limit headers and HTTPS-only rule |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices E), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-05 |
| Sub-tasks | 3 (ST-API05-005-BE-01 to ST-API05-005-BE-03) |
| Criteria | 2 (0 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-005-BE-03**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-005-01 | AC-SEC-API-05-05 (security) | Given a key above its per-minute limit (default 600), when a call is made, then 429 `RATE_LIMITED` with `Retry-After`; every reply carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`. | `TC-API05-005-S01` | ST-API05-005-BE-01 |
| SC-API05-005-02 | AC-SEC-API-05-10 (security) | Given a request over plain HTTP, when it reaches the entry point, then it is refused or redirected; responses that carry a key secret are marked not to be stored. | `TC-API05-005-S02` | ST-API05-005-BE-03 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-05 | `TC-API05-005-C05` | `backend/tests/api/test_contract_headers.py` | ST-API05-005-BE-03 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `RateLimitDependency` as built in EPIC-SEC-01 | ST-API05-005-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `RateLimitService.hit` (EPIC-SEC-01) | ST-API05-005-BE-01 | build it in its own epic first, or use the stand-in below |
| ST-API05-004-BE-01 `ApiContractSettings` | ST-API05-005-BE-03 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-005-BE-03 | `TC-API05-005-C05`, `TC-API05-005-S01`, `TC-API05-005-S02` (the full list of the story) | middleware `https_only_middleware.py` (HttpsOnlyMiddleware) |
| 2 | ST-API05-005-BE-01 | `TC-API05-005-S01` | dependency `rate_limit_dependency.py` (RateLimitDependency) |
| 3 | ST-API05-005-BE-02 | supporting test (no case id) | middleware `rate_limit_header_middleware.py` (RateLimitHeaderMiddleware) |

## 5. The sub-tasks

### ST-API05-005-BE-01 RateLimitDependency (dependency, reuse)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` (Reuse (EPIC-SEC-01)) |
| Classes and methods | `RateLimitDependency`: `__call__` |
| What to do | This is a platform class built in EPIC-SEC-01: call it, do not rebuild it. The card binds it here and tests only the behaviour of this story.<br>**`RateLimitDependency.__call__`**<br>1. Control (A04, AC-SEC-API-05-05): `RateLimitService.hit(key)` counts the call in the per-minute window (default 600; set per key by `rate_limit_rpm`).<br>2. Over the limit: 429 `RATE_LIMITED` with `Retry-After`; the call is not processed.<br>3. Store limit and remaining in the request state for the header middleware. |
| Depends on | Reuse `RateLimitService.hit` (EPIC-SEC-01); Reuse `RateLimitDependency` as built in EPIC-SEC-01; ST-API05-005-BE-03 (the story's tests are written first) |
| Test first | `TC-API05-005-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E, steps table |
| OWASP | A04 · AC-SEC-API-05-05 · A key above its per-minute limit gets 429 with Retry-After and the rate headers |
| Prevention checks | Branch table: 429 with Retry-After; Redis down falls back to the in-process counter (DR-15), each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-05 passes, and `@owasp A04 AC-SEC-API-05-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-005-BE-02 RateLimitHeaderMiddleware (middleware, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/rate_limit_header_middleware.py` (New) |
| Classes and methods | `RateLimitHeaderMiddleware`: `dispatch` |
| What to do | **`RateLimitHeaderMiddleware.dispatch`**<br>1. After the call, copy `X-RateLimit-Limit` and `X-RateLimit-Remaining` from the request state to every reply, including 401 and 429 where they are known. |
| Depends on | ST-API05-005-BE-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/middleware/test_rate_limit_header_middleware.py` (no case id of its own; carries US-API05-005). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E, steps table |
| Prevention checks | Branch table: headers on 200, 401, 429, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-005-BE-03 HttpsOnlyMiddleware (middleware, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/https_only_middleware.py` (New) |
| Classes and methods | `HttpsOnlyMiddleware`: `dispatch`, `_is_secure` |
| What to do | **`HttpsOnlyMiddleware.dispatch`**<br>1. `_is_secure`: the request is secure when the scheme is https or when `X-Forwarded-Proto` is https from a trusted proxy address listed in `ApiContractSettings` (TLS ends at the proxy).<br>2. Control (A02, AC-SEC-API-05-10): a plain request in the production profile is refused {blue}(suggested: 403 `FORBIDDEN`, no redirect, so a secret is never sent twice; a 308 redirect in other profiles){/blue}.<br>3. Add `Cache-Control: no-store` to every reply on the paths of `no_store_prefixes` (default `/v1/api-keys`), where a key secret may be shown once. |
| Depends on | ST-API05-004-BE-01 `ApiContractSettings`; this card writes the story's tests first |
| Test first | `TC-API05-005-C05` in `backend/tests/api/test_contract_headers.py`; `TC-API05-005-S01` in `backend/tests/security/test_contract_security.py`; `TC-API05-005-S02` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E, steps table |
| OWASP | A02 · AC-SEC-API-05-10 · Plain HTTP is refused; replies that carry a key secret are marked not to be stored |
| Prevention checks | Branch table: https accepted; plain http 403 in production, 308 in other profiles; untrusted proxy header ignored, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-05-10 passes, and `@owasp A02 AC-SEC-API-05-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-005-BE-01 | AC-SEC-API-05-05 | TC-API05-005-S01 | `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` | 6.5 slice E |
| ST-API05-005-BE-02 | - | supporting | `backend/apps/recognition_api/middleware/rate_limit_header_middleware.py` | 6.5 slice E |
| ST-API05-005-BE-03 | AC-SEC-API-05-10 | TC-API05-005-C05, TC-API05-005-S01, TC-API05-005-S02 | `backend/apps/recognition_api/middleware/https_only_middleware.py` | 6.5 slice E |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Rate limit 600 per key per minute (LLD point 12) | {blue}ABC to confirm; separate bucket for inspect-frame (EPIC-API-04).{/blue} | Open: suggested answer applies |
| 2 | Method names of the platform classes (`authenticate`, `hit`, `invalidate`, `record`, `mask`) (LLD point 22) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
