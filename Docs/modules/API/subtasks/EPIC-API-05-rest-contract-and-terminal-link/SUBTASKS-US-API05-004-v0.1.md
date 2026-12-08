# Sub-tasks US-API05-004 Body size, gzip and safe header values (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Platform operator I want large, compressed and hostile requests to be bounded before the body is read into memory, so that one call cannot exhaust the service.

| Item | Value |
|---|---|
| Story | US-API05-004 Body size, gzip and safe header values |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices D), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-04 |
| Sub-tasks | 5 (ST-API05-004-BE-01 to ST-API05-004-BE-05) |
| Criteria | 4 (1 functional, 3 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-004-BE-04**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-004-01 | AC-API-05-10 | Given a request body compressed with gzip (`Content-Encoding: gzip`, up to 50 MB), when it is sent, then it is accepted; a reply is compressed when the caller asks for it (Appendix B 8). | `TC-API05-004-J01`, `TC-API05-004-P01` | ST-API05-004-BE-05 |
| SC-API05-004-02 | AC-SEC-API-05-06 (security) | Given a body over 50 MB after decompression or an image over the longest-side cap, when it is sent, then 413 or `INVALID_IMAGE`; the service does not read the whole body into work memory first. | `TC-API05-004-S01` | ST-API05-004-BE-02, ST-API05-004-BE-03 |
| SC-API05-004-03 | AC-SEC-API-05-07 (security) | Given a wrong type, length, format or range in any field, an image of the wrong type by content, or an unknown field value, when the call is made, then 400 with the standard error naming the field; nothing is saved. | `TC-API05-004-S02` | ST-API05-004-BE-02 |
| SC-API05-004-04 | AC-SEC-API-05-18 (security) | Given a caller-supplied `X-Request-Id` or `Idempotency-Key` that has line breaks, is too long or has unsafe characters, when the call is made, then it is refused or replaced; no extra header or log line appears. | `TC-API05-004-S03` | ST-API05-004-BE-04 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-04 | `TC-API05-004-C04` | `backend/tests/api/test_contract_headers.py` | ST-API05-004-BE-04 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `BodySizeMiddleware` as built in EPIC-SEC-01 | ST-API05-004-BE-02 | build it in its own epic first, or use the stand-in below |
| ST-API05-001-BE-04 `PayloadTooLargeException` | ST-API05-004-BE-02 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Object of the reference page decision (Appendix B 5), notice period (Appendix B 9), reply compression (Appendix B 8) | ABC and Deepmindz | defaults suggested in section 11 |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-004-BE-04 | `TC-API05-004-C04`, `TC-API05-004-J01`, `TC-API05-004-P01`, `TC-API05-004-S01`, `TC-API05-004-S02`, `TC-API05-004-S03` (the full list of the story) | service `safe_header_service.py` (SafeHeaderService) |
| 2 | ST-API05-004-BE-01 | supporting test (no case id) | config `api_contract.py` (ApiContractSettings) |
| 3 | ST-API05-004-BE-02 | `TC-API05-004-S01`, `TC-API05-004-S02` | middleware `body_size_middleware.py` (BodySizeMiddleware) |
| 4 | ST-API05-004-BE-03 | `TC-API05-004-S01` | util `gzip_body_util.py` (GzipBodyUtil) |
| 5 | ST-API05-004-BE-05 | `TC-API05-004-J01`, `TC-API05-004-P01` | middleware `reply_compression_middleware.py` (ReplyCompressionMiddleware) |

## 5. The sub-tasks

### ST-API05-004-BE-01 ApiContractSettings (config, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/api_contract.py` (New) |
| Classes and methods | `ApiContractSettings` |
| What to do | 1. Write `ApiContractSettings` in `backend/config/api_contract.py`: body cap of the route (50 MB general, a smaller cap for inspect-frame), longest-side cap of an image, trusted proxy addresses, `no_store_prefixes` (default `/v1/api-keys`), `docs_mode` (`on`, `key`, `off`), reply-compression switch and size.<br>2. Every value is read from the environment; no secret is kept in the file. |
| Depends on | ST-API05-004-BE-04 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/config/test_api_contract.py` (no case id of its own; carries US-API05-004). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-004-BE-02 BodySizeMiddleware (middleware, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/body_size_middleware.py` (Extend) |
| Classes and methods | `BodySizeMiddleware`: `dispatch` |
| What to do | **`BodySizeMiddleware.dispatch`**<br>1. Refuse at once when `Content-Length` is above the cap of the route (50 MB general; a smaller cap for inspect-frame, set in `ApiContractSettings`): 413 `PayloadTooLargeException`.<br>2. If `Content-Encoding` is gzip, hand the stream to `GzipBodyUtil.read_limited`.<br>3. Control (A03, AC-SEC-API-05-06): an image above the longest-side cap is refused with `INVALID_IMAGE` by the image check; the body is never read whole into work memory first. |
| Depends on | ST-API05-004-BE-03 `GzipBodyUtil`; ST-API05-001-BE-04 `PayloadTooLargeException`; Reuse `BodySizeMiddleware` as built in EPIC-SEC-01; ST-API05-004-BE-04 (the story's tests are written first) |
| Test first | `TC-API05-004-S01` in `backend/tests/security/test_contract_security.py`; `TC-API05-004-S02` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D, steps table |
| OWASP | A03 · AC-SEC-API-05-06 · An image over the longest-side cap is refused before it is read whole; A03 · AC-SEC-API-05-07 · A wrong type, length, format or range gives 400 naming the field and nothing is saved; this card keeps the body-size check ahead of any parsing so the field rules (ST-API05-003-BE-02 and the shared request validator of EPIC-SEC-01) see a bounded body |
| Prevention checks | Branch table: 413 (length header, decompressed size), 400 INVALID_IMAGE (longest side), each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01/S02 of AC-SEC-API-05-06, AC-SEC-API-05-07 passes, and `@owasp A03 AC-SEC-API-05-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-004-BE-03 GzipBodyUtil (util, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/utils/gzip_body_util.py` (New) |
| Classes and methods | `GzipBodyUtil`: `read_limited` |
| What to do | **`GzipBodyUtil.read_limited`**<br>1. Read the compressed stream in blocks.<br>2. Control (A04, AC-SEC-API-05-06): count the decompressed bytes as they appear; stop and raise 413 as soon as the total passes 50 MB, so a small compressed bomb is stopped early.<br>3. Return the decompressed stream to the parser. |
| Depends on | ST-API05-004-BE-04 (the story's tests are written first) |
| Test first | `TC-API05-004-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D, steps table |
| OWASP | A04 · AC-SEC-API-05-06 · A body over 50 MB after decompression is stopped while it is read |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-06 passes, and `@owasp A04 AC-SEC-API-05-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-004-BE-04 SafeHeaderService (service, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/common/services/safe_header_service.py` (New) |
| Classes and methods | `SafeHeaderService`: `clean_request_id`, `clean_idempotency_key` |
| What to do | **`SafeHeaderService.clean_request_id`**<br>1. Accept a value of up to 64 characters from `A-Z a-z 0-9 - _ .` only ({blue}suggested rule, Appendix B 9 of EPIC-API-06{/blue}).<br>2. Control (A03, AC-SEC-API-05-18): anything else (line break, too long, other characters) is replaced by a generated id; no extra header or log line can appear.<br>**`SafeHeaderService.clean_idempotency_key`**<br>1. Same rule, up to 64 characters.<br>2. An unsafe `Idempotency-Key` is refused with 400 naming the header (a replaced key would make a repeat look new). |
| Depends on | this card writes the story's tests first |
| Test first | `TC-API05-004-C04` in `backend/tests/api/test_contract_headers.py`; `TC-API05-004-J01` in `backend/libs/common/services/test_safe_header_service.py`; `TC-API05-004-P01` in `backend/tests/api/test_contract_headers.py`; `TC-API05-004-S01` in `backend/tests/security/test_contract_security.py`; `TC-API05-004-S02` in `backend/tests/security/test_contract_security.py`; `TC-API05-004-S03` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D, steps table |
| OWASP | A03 · AC-SEC-API-05-18 · Caller-supplied X-Request-Id and Idempotency-Key with line breaks, over the length or unsafe are replaced or refused |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S03 of AC-SEC-API-05-18 passes, and `@owasp A03 AC-SEC-API-05-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-004-BE-05 ReplyCompressionMiddleware (middleware, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/reply_compression_middleware.py` (New) |
| Classes and methods | `ReplyCompressionMiddleware`: `dispatch` |
| What to do | **`ReplyCompressionMiddleware.dispatch`**<br>1. {blue}If the caller sends `Accept-Encoding: gzip`, compress a reply above a small size (suggested 1 KB). Request bodies are accepted gzip-compressed in any case (AC-API-05-10; Appendix B 8).{/blue}<br>2. Never compress a reply that carries a key secret in a way that changes its headers (the no-store header is kept). |
| Depends on | ST-API05-004-BE-04 (the story's tests are written first) |
| Test first | `TC-API05-004-J01` in `backend/apps/recognition_api/middleware/test_reply_compression_middleware.py`; `TC-API05-004-P01` in `backend/tests/api/test_contract_headers.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 slice D, steps table |
| Prevention checks | Branch table: gzip asked and not asked; reply under the size limit; no-store header kept, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-004-BE-01 | - | supporting | `backend/config/api_contract.py` | 6.4 slice D |
| ST-API05-004-BE-02 | AC-SEC-API-05-06, AC-SEC-API-05-07 | TC-API05-004-S01, TC-API05-004-S02 | `backend/apps/recognition_api/middleware/body_size_middleware.py` | 6.4 slice D |
| ST-API05-004-BE-03 | AC-SEC-API-05-06 | TC-API05-004-S01 | `backend/apps/recognition_api/utils/gzip_body_util.py` | 6.4 slice D |
| ST-API05-004-BE-04 | AC-SEC-API-05-18 | TC-API05-004-C04, TC-API05-004-J01, TC-API05-004-P01, TC-API05-004-S01, TC-API05-004-S02, TC-API05-004-S03 | `backend/libs/common/services/safe_header_service.py` | 6.4 slice D |
| ST-API05-004-BE-05 | AC-API-05-10 | TC-API05-004-J01, TC-API05-004-P01 | `backend/apps/recognition_api/middleware/reply_compression_middleware.py` | 6.4 slice D |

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
| 1 | 413 is not in Annex D.2 (LLD point 3) | {blue}Add 413 to Annex D.2; `ReasonStatusPolicy` already maps it.{/blue} | Open: suggested answer applies |
| 2 | Reply compression and binary images (LLD point 8) | {blue}Keep base64 JSON; gzip the reply when `Accept-Encoding` says so.{/blue} | Open: suggested answer applies |
| 3 | Plain value objects and the `utils/` folder in `apps/recognition_api` (LLD point 23) | {blue}Allowed by rule B1 (`utils`); confirm that the structure checker accepts `_util.py` there.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
