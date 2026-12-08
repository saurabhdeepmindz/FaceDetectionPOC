# Sub-tasks US-API06-004 Request id and process time on every reply (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want every reply to carry a request id and the server time, so that I can quote the id and support can find that exact request.

| Item | Value |
|---|---|
| Story | US-API06-004 Request id and process time on every reply |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices C), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-04 |
| Sub-tasks | 3 (ST-API06-004-BE-01 to ST-API06-004-BE-03) |
| Criteria | 5 (3 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-004-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-004-01 | AC-API-06-05 | Given any call, accepted or refused (including 401, 413 and 429), when the reply headers are read, then `X-Request-Id` and `X-Process-Time-Ms` are present. | `TC-API06-004-J01`, `TC-API06-004-P01` | ST-API06-004-BE-02 |
| SC-API06-004-02 | AC-API-06-06 | Given a call that sends its own valid `X-Request-Id`, when the reply is read, then the same id is returned in the header and in `request_id` of the body; without one, a new id is generated. | `TC-API06-004-J02`, `TC-API06-004-P02` | ST-API06-004-BE-02 |
| SC-API06-004-03 | AC-API-06-07 | Given a request id quoted by ABC for a slow check, when the vendor support team searches the logs, then the log rows of that exact request are found by the id (FR-025 layman example). | `TC-API06-004-J03`, `TC-API06-004-P03` | ST-API06-004-BE-01 |
| SC-API06-004-04 | AC-SEC-API-06-03 (security) | Given a caller-supplied `X-Request-Id` with line breaks, over the length limit or unsafe characters, when the call is made, then it is replaced by a generated id; no extra header or log line appears. | `TC-API06-004-S01` | ST-API06-004-BE-01 |
| SC-API06-004-05 | AC-SEC-API-06-04 (security) | Given the metrics, headers and logs of any call, when they are scanned, then no image, template, key, token, employee name or employee id appears as a value or label. | `TC-API06-004-S02` | ST-API06-004-BE-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-04 | `TC-API06-004-C04` | `backend/tests/api/test_request_headers.py` | ST-API06-004-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `LogMaskingService.filter` (EPIC-SEC-01) | ST-API06-004-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `RequestIdMiddleware` as built in EPIC-SEC-01 | ST-API06-004-BE-02 | build it in its own epic first, or use the stand-in below |
| ST-API05-004-BE-04 `SafeHeaderService` (EPIC-API-05, per DR-10) | ST-API06-004-BE-01 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| Header safety helper | EPIC-API-05 | a private pattern check in `TracingService` until it exists |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-004-BE-01 | `TC-API06-004-C04`, `TC-API06-004-J01`, `TC-API06-004-J02`, `TC-API06-004-J03`, `TC-API06-004-P01`, `TC-API06-004-P02`, `TC-API06-004-P03`, `TC-API06-004-S01`, `TC-API06-004-S02` (the full list of the story) | service `tracing_service.py` (TracingService) |
| 2 | ST-API06-004-BE-02 | `TC-API06-004-J01`, `TC-API06-004-P01`, `TC-API06-004-J02`, `TC-API06-004-P02` | middleware `request_id_middleware.py` (RequestIdMiddleware) |
| 3 | ST-API06-004-BE-03 | supporting test (no case id) | middleware `request_id_middleware.py` (AdminRequestIdMiddleware) |

## 5. The sub-tasks

### ST-API06-004-BE-01 TracingService (service, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/observability/services/tracing_service.py` (New) |
| Classes and methods | `TracingService`: `accept_or_create`, `bind_context`, `bind_tenant` |
| What to do | **`TracingService.accept_or_create`**<br>1. Read the caller's `X-Request-Id`; give it to `SafeHeaderService.clean_request_id` (EPIC-API-05).<br>2. Control (A03, A09, AC-SEC-API-06-03): a value with a line break, over 64 characters or with unsafe characters is replaced by a new id (`req_` plus a random token from the platform secure-token helper); no extra header or log line can appear.<br>3. Return the id.<br>**`TracingService.bind_context`**<br>1. Set the id in the logging context (a context variable) so every log row of the request carries it (AC-API-06-07). `bind_tenant` adds the tenant id after the key check. |
| Depends on | ST-API05-004-BE-04 `SafeHeaderService` (EPIC-API-05, per DR-10); Reuse `LogMaskingService.filter` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API06-004-C04` in `backend/tests/api/test_request_headers.py`; `TC-API06-004-J01` in `backend/libs/observability/services/test_tracing_service.py`; `TC-API06-004-J02` in `backend/libs/observability/services/test_tracing_service.py`; `TC-API06-004-J03` in `backend/libs/observability/services/test_tracing_service.py`; `TC-API06-004-P01` in `backend/tests/api/test_request_headers.py`; `TC-API06-004-P02` in `backend/tests/api/test_request_headers.py`; `TC-API06-004-P03` in `backend/tests/api/test_request_headers.py`; `TC-API06-004-S01` in `backend/tests/security/test_ops_security.py`; `TC-API06-004-S02` in `backend/tests/security/test_ops_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 slice C, steps table |
| OWASP | A03 · AC-SEC-API-06-03 · A caller-supplied X-Request-Id with line breaks, over the length or unsafe is replaced by a generated id; A09 · AC-SEC-API-06-04 · Metrics, headers and logs carry no secret, and every log row carries the request id |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01/S02 of AC-SEC-API-06-03, AC-SEC-API-06-04 passes, and `@owasp A03 AC-SEC-API-06-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-004-BE-02 RequestIdMiddleware (middleware, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/request_id_middleware.py` (Reuse (EPIC-SEC-01, per DR-10); the extra behaviour of this story is a small extension agreed with its owner) |
| Classes and methods | `RequestIdMiddleware`: `dispatch` |
| What to do | **`RequestIdMiddleware.dispatch`**<br>1. Start a timer; call `accept_or_create` and `bind_context`; store the id in the request state so that the envelope presenter writes `request_id` in the body (same value as the header, AC-API-06-06).<br>2. Call the next layer inside a guard so that an exception still produces a response (the handler of EPIC-API-05).<br>3. Set `X-Request-Id` and `X-Process-Time-Ms` on the response, whatever the status (401, 413, 429, 503 included, AC-API-06-05). {blue}Time is the whole server time in milliseconds with one decimal (Appendix B 9).{/blue}<br>Per DR-10 the class belongs to EPIC-SEC-01: the process-time header, the error paths and the header rule (`SafeHeaderService`, EPIC-API-05) are the extension of this story; agree the change with the EPIC-SEC-01 owner. |
| Depends on | ST-API06-004-BE-01 `TracingService`; Reuse `RequestIdMiddleware` as built in EPIC-SEC-01; ST-API06-004-BE-01 (the story's tests are written first) |
| Test first | `TC-API06-004-J01` in `backend/apps/recognition_api/middleware/test_request_id_middleware.py`; `TC-API06-004-P01` in `backend/tests/api/test_request_headers.py`; `TC-API06-004-J02` in `backend/apps/recognition_api/middleware/test_request_id_middleware.py`; `TC-API06-004-P02` in `backend/tests/api/test_request_headers.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 slice C, steps table |
| Prevention checks | Branch table: header on 200, 401, 413, 429 and 503; an exception still produces a response, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-10 is applied; class under 250 lines, method under 30 |

### ST-API06-004-BE-03 AdminRequestIdMiddleware (middleware, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/middleware/request_id_middleware.py` (New) |
| Classes and methods | `AdminRequestIdMiddleware`: `dispatch` |
| What to do | 1. `AdminRequestIdMiddleware.dispatch`: the same behaviour as `RequestIdMiddleware` for `admin_api` (accept or create the id, bind it to the log, set `X-Request-Id` and `X-Process-Time-Ms` on every reply) (blue: same rule on `admin_api`).<br>2. Call `TracingService` and the shared header rule; no second copy of the logic. |
| Depends on | ST-API06-004-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/middleware/test_request_id_middleware.py` (no case id of its own; carries US-API06-004). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 slice C |
| Prevention checks | Branch table: same branches as the device middleware, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-004-BE-01 | AC-API-06-07, AC-SEC-API-06-03, AC-SEC-API-06-04 | TC-API06-004-C04, TC-API06-004-J01, TC-API06-004-J02, TC-API06-004-J03, TC-API06-004-P01, TC-API06-004-P02, TC-API06-004-P03, TC-API06-004-S01, TC-API06-004-S02 | `backend/libs/observability/services/tracing_service.py` | 6.3 slice C |
| ST-API06-004-BE-02 | AC-API-06-05, AC-API-06-06 | TC-API06-004-J01, TC-API06-004-P01, TC-API06-004-J02, TC-API06-004-P02 | `backend/apps/recognition_api/middleware/request_id_middleware.py` | 6.3 slice C |
| ST-API06-004-BE-03 | - | supporting | `backend/apps/admin_api/middleware/request_id_middleware.py` | 6.3 slice C |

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
| 1 | ST-API06-004-BE-02: the register DR-10 differs from the LLD. LLD says: extend: the process-time header, the error paths and the header rule are added here. | Follow the register: `RequestIdMiddleware` belongs to EPIC-SEC-01 and other epics list it as Reuse. | Decided (DR-10) |
| 2 | Probes on `admin_api` as well (LLD point 8) | {blue}Same three routes on both apps (rows in slice A are blue).{/blue} | Open: suggested answer applies |
| 3 | `X-Process-Time-Ms` unit; request id rule (LLD point 9) | {blue}Milliseconds, whole server time, one decimal; request id up to 64 safe characters.{/blue} | Open: suggested answer applies |
| 4 | Where the request-id rule lives (LLD point 21) | {blue}`SafeHeaderService` of EPIC-API-05 is the one owner; `TracingService` calls it.{/blue} | Open: suggested answer applies |
| 5 | Method names of the platform classes (`is_public`, `assert_inventory`, `allows`, `record`, `mask`, `hit`) (LLD point 24) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
