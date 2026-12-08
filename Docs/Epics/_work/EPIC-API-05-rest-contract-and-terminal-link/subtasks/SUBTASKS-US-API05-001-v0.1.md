# Sub-tasks US-API05-001 Reply envelope, status codes and the fixed list of reason codes (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want one reply shape and one list of fixed codes for every call, so that the terminal can show the right message without guessing.

| Item | Value |
|---|---|
| Story | US-API05-001 Reply envelope, status codes and the fixed list of reason codes |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices A), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-01 |
| Sub-tasks | 8 (ST-API05-001-BE-01 to ST-API05-001-BE-08) |
| Criteria | 6 (4 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-001-BE-06**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-001-01 | AC-API-05-01 | Given the endpoint list of FR-031.1, when the OpenAPI description is read, then each listed method and path is present under `/v1` and answers with the standard reply shape. | `TC-API05-001-J01`, `TC-API05-001-P01` | ST-API05-001-BE-06 |
| SC-API05-001-02 | AC-API-05-06 | Given a refused check, when the reply is read, then `error.code` is one of the fixed codes of Annex D.5 (the FR-031.3 list plus the spoof codes of FR-017 to FR-019), with `message` and `hint`, and the code text is the same in every release. | `TC-API05-001-J02`, `TC-API05-001-P02` | ST-API05-001-BE-06 |
| SC-API05-001-03 | AC-API-05-07 | Given a completed check that does not match, when the reply is read, then it is HTTP 200 with `matched` false: a non-match is a normal result, not an error. | `TC-API05-001-J03`, `TC-API05-001-P03` | ST-API05-001-BE-06 |
| SC-API05-001-04 | AC-API-05-08 | Given a key that is wrong, a body over the size cap, or a key over its limit, when the call is made, then the reply is 401, 413 or 429 (with `Retry-After`) and a fixed code from the list. | `TC-API05-001-J04`, `TC-API05-001-P04` | ST-API05-001-BE-06 |
| SC-API05-001-05 | AC-SEC-API-05-09 (security) | Given a failure of any kind, including an unknown route, when the reply is read, then the body is the standard failure body without stack, query, path or library names. | `TC-API05-001-S01` | ST-API05-001-BE-06, ST-API05-001-BE-07 |
| SC-API05-001-06 | AC-SEC-API-05-11 (security) | Given any reply or log line of any call, when it is scanned, then no image, face template, key secret, password or token appears. | `TC-API05-001-S02` | ST-API05-001-BE-06 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-01 | `TC-API05-001-C01` | `backend/tests/api/test_contract_envelope.py` | ST-API05-001-BE-06 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `LogMaskingService.filter` (EPIC-SEC-01) | ST-API05-001-BE-06, ST-API05-001-BE-07 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Check pipeline, verify and identify routers, usage counter | EPIC-API-01, -02, -03, -04 | fake routers that return the envelope in the contract tests |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-001-BE-06 | `TC-API05-001-C01`, `TC-API05-001-J01`, `TC-API05-001-J02`, `TC-API05-001-J03`, `TC-API05-001-J04`, `TC-API05-001-P01`, `TC-API05-001-P02`, `TC-API05-001-P03`, `TC-API05-001-P04`, `TC-API05-001-S01`, `TC-API05-001-S02` (the full list of the story) | presenter `reply_envelope_presenter.py` (ReplyEnvelopePresenter) |
| 2 | ST-API05-001-BE-01 | supporting test (no case id) | enum `reason_code_enum.py` (ReasonCode) |
| 3 | ST-API05-001-BE-02 | supporting test (no case id) | policy `reason_status_policy.py` (ReasonStatusPolicy) |
| 4 | ST-API05-001-BE-03 | supporting test (no case id) | exception `invalid_image_exception.py` (InvalidImageException) |
| 5 | ST-API05-001-BE-04 | supporting test (no case id) | exception `payload_too_large_exception.py` (PayloadTooLargeException) |
| 6 | ST-API05-001-BE-05 | supporting test (no case id) | schema `reply_envelope_schema.py` (ReplyEnvelopeSchema, ErrorBodySchema) |
| 7 | ST-API05-001-BE-07 | `TC-API05-001-S01` | util `error_handler_util.py` (ErrorHandlerUtil) |
| 8 | ST-API05-001-BE-08 | supporting test (no case id) | code `main.py` |

## 5. The sub-tasks

### ST-API05-001-BE-01 ReasonCode (enum, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/enums/reason_code_enum.py` (New) |
| Classes and methods | `ReasonCode` |
| What to do | 1. Write the enum `ReasonCode` as the single master list of Annex D.5 (the FR-031.3 list plus the spoof codes of FR-017 to FR-019).<br>2. Add the codes of DR-16: `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE`, `CONFLICT`, `INTERNAL_ERROR`, `GROUP_INACTIVE`, `FACE_TOO_SMALL`, `SPOOF_SUSPECTED`. The photo codes are mapped to the Annex D codes in `RejectionCode` (one `PhotoRejectedException` carries it; no file per code).<br>3. A code is added, never renamed. A test pins the list so a rename fails the build. |
| Depends on | ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/common/enums/test_reason_code_enum.py` (no case id of its own; carries US-API05-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-16 is applied; class under 250 lines, method under 30 |

### ST-API05-001-BE-02 ReasonStatusPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/policies/reason_status_policy.py` (New) |
| Classes and methods | `ReasonStatusPolicy`: `status_for`, `person_text_for`, `is_known` |
| What to do | 1. Build `ReasonStatusPolicy` as the one table from code to HTTP status and to the text shown to a person.<br>2. Methods: `status_for` (steps below), `person_text_for` (fixed text and hint per code; same text in every release), `is_known` (true only for a member of `ReasonCode`).<br>3. 413 maps `PAYLOAD_TOO_LARGE` (DR-16).<br>**`ReasonStatusPolicy.status_for`**<br>1. Look up the code: 400 `INVALID_IMAGE`; 401 `UNAUTHORIZED`; 403 `FORBIDDEN`; 404 `NOT_FOUND`; 413; 422 for every quality, gate and spoof code; 429 `RATE_LIMITED`; 503 `SERVICE_UNAVAILABLE`; {blue}`TENANT_SUSPENDED` and `ALLOWANCE_EXCEEDED` as 403 (suggested; Annex D.2 does not say, section 11 point 2){/blue}. |
| Depends on | ST-API05-001-BE-01 `ReasonCode`; ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/common/policies/test_reason_status_policy.py` (no case id of its own; carries US-API05-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-16 is applied; class under 250 lines, method under 30 |

### ST-API05-001-BE-03 InvalidImageException (exception, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/invalid_image_exception.py` (Reuse (EPIC-SEC-01, per DR-10)) |
| Classes and methods | `InvalidImageException` |
| What to do | 1. `InvalidImageException` belongs to EPIC-SEC-01 (DR-10). Confirm it exists in `libs/common/errors/` and carries `ReasonCode.INVALID_IMAGE` (status 400).<br>2. If EPIC-SEC-01 has not built it yet, it is built there, in its order; no copy is made here.<br>3. This card only proves that the envelope answers it with 400 and the fixed code. |
| Depends on | ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/common/errors/test_invalid_image_exception.py` (no case id of its own; carries US-API05-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-10 is applied; class under 250 lines, method under 30 |

### ST-API05-001-BE-04 PayloadTooLargeException (exception, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/payload_too_large_exception.py` (Reuse (EPIC-SEC-01, per DR-10)) |
| Classes and methods | `PayloadTooLargeException` |
| What to do | 1. `PayloadTooLargeException` belongs to EPIC-SEC-01 (DR-10). Confirm it exists in `libs/common/errors/` and carries `ReasonCode.PAYLOAD_TOO_LARGE` (status 413).<br>2. If EPIC-SEC-01 has not built it yet, it is built there, in its order; no copy is made here.<br>3. This card only proves that the envelope answers it with 413 and the fixed code. |
| Depends on | ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/common/errors/test_payload_too_large_exception.py` (no case id of its own; carries US-API05-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-10 is applied; class under 250 lines, method under 30 |

### ST-API05-001-BE-05 ReplyEnvelopeSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/common/reply_envelope_schema.py` (New) |
| Classes and methods | `ReplyEnvelopeSchema`; `ErrorBodySchema` |
| What to do | 1. `ReplyEnvelopeSchema`: fields `request_id`, `outcome` (matched, not_matched, rejected, error, ok), `data`, `error`.<br>2. `ErrorBodySchema`: `code`, `message`, `hint` (contract C-API05-01); `error` is null on success.<br>3. No field for an image, template, key secret, password or token exists in either schema. |
| Depends on | ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/schemas/common/test_reply_envelope_schema.py` (no case id of its own; carries US-API05-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-001-BE-06 ReplyEnvelopePresenter (presenter, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/recognition_api/presenters/reply_envelope_presenter.py` (New) |
| Classes and methods | `ReplyEnvelopePresenter`: `ok`, `rejected`, `error`, `_allow_fields` |
| What to do | **`ReplyEnvelopePresenter.ok`**<br>1. Take the typed result of the router and the request id.<br>2. `_allow_fields`: copy only fields on the allow-list of the call's response schema (no secret, image, template, token). Control (A02, AC-SEC-API-05-11).<br>3. Return `request_id`, `outcome`, `data`, `error` = null.<br>**`ReplyEnvelopePresenter.error`**<br>1. Take the code, message, hint and optional `data` (signals).<br>2. Check the code with `ReasonStatusPolicy.is_known`; an unknown code becomes `SERVICE_UNAVAILABLE` and is logged.<br>3. Return `outcome` rejected or error, `data`, and `error` = code, message, hint. Control (A05, AC-SEC-API-05-09): never stack, query, path or library names. |
| Depends on | ST-API05-001-BE-05 `ReplyEnvelopeSchema`; Reuse `LogMaskingService.filter` (EPIC-SEC-01); ST-API05-001-BE-02 `ReasonStatusPolicy`; this card writes the story's tests first |
| Test first | `TC-API05-001-C01` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-001-J01` in `backend/apps/recognition_api/presenters/test_reply_envelope_presenter.py`; `TC-API05-001-J02` in `backend/apps/recognition_api/presenters/test_reply_envelope_presenter.py`; `TC-API05-001-J03` in `backend/apps/recognition_api/presenters/test_reply_envelope_presenter.py`; `TC-API05-001-J04` in `backend/apps/recognition_api/presenters/test_reply_envelope_presenter.py`; `TC-API05-001-P01` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-001-P02` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-001-P03` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-001-P04` in `backend/tests/api/test_contract_envelope.py`; `TC-API05-001-S01` in `backend/tests/security/test_contract_security.py`; `TC-API05-001-S02` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| OWASP | A02 · AC-SEC-API-05-11 · No image, template, key secret, password or token in any reply or log line; A09 · AC-SEC-API-05-11 · Sensitive fields are masked in replies and logs |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-05-11 passes, and `@owasp A02 AC-SEC-API-05-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-001-BE-07 ErrorHandlerUtil (util, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/utils/error_handler_util.py` (New) |
| Classes and methods | `ErrorHandlerUtil`: `handle_app_exception`, `handle_unknown` |
| What to do | **`ErrorHandlerUtil.handle_app_exception`**<br>1. Read `code` and `data` from the `BaseApiException`.<br>2. Get the HTTP status from `ReasonStatusPolicy.status_for` (422 for a refused check, 200 is never used for an exception).<br>3. Build the body with `ReplyEnvelopePresenter.error`.<br>**`ErrorHandlerUtil.handle_unknown`**<br>1. Log the exception with the request id (masked).<br>2. Control (A05): return the standard 503 or 500 body with no internal text; an unknown route returns the standard `NOT_FOUND` body.<br>Per DR-10 `ErrorHandlerUtil` is a thin adapter: it calls `ErrorBodyService` and `ErrorPresenter` (EPIC-SEC-01) and passes the result into the envelope; it holds no error text of its own. |
| Depends on | ST-API05-001-BE-02 `ReasonStatusPolicy`; ST-API05-001-BE-06 `ReplyEnvelopePresenter`; Reuse `LogMaskingService.filter` (EPIC-SEC-01); ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | `TC-API05-001-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| OWASP | A05 · AC-SEC-API-05-09 · A failure of any kind, or an unknown route, gets the standard failure body with no stack, query, path or library names |
| Prevention checks | Branch table: 400, 401, 403, 404, 413, 422, 429, 503 and unknown route each answer with the standard body, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-09 passes, and `@owasp A05 AC-SEC-API-05-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-10 is applied; class under 250 lines, method under 30 |

### ST-API05-001-BE-08 main.py (code, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/main.py` (Extend) |
| Classes and methods | `create_app` |
| What to do | 1. Replace the `NotImplementedError` of `create_app` with the real application build.<br>2. Mount the layers in the order of LLD 4.1: request id outermost, then HTTPS only, call log, reply compression, rate-limit headers, body size.<br>3. Bind the key, tenant and rate-limit dependencies to every `/v1` router (the idempotency dependency to enrol and bulk).<br>4. Register `ErrorHandlerUtil` for every app exception and for unknown errors and unknown routes.<br>5. Mount the device API under `/v1`; a later `/v2` is mounted next to it, never over it. |
| Depends on | ST-API05-001-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/recognition_api/test_main.py` (no case id of its own; carries US-API05-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-001-BE-01 | - | supporting | `backend/libs/common/enums/reason_code_enum.py` | 6.1 slice A |
| ST-API05-001-BE-02 | - | supporting | `backend/libs/common/policies/reason_status_policy.py` | 6.1 slice A |
| ST-API05-001-BE-03 | - | supporting | `backend/libs/common/errors/invalid_image_exception.py` | 6.1 slice A |
| ST-API05-001-BE-04 | - | supporting | `backend/libs/common/errors/payload_too_large_exception.py` | 6.1 slice A |
| ST-API05-001-BE-05 | - | supporting | `backend/apps/recognition_api/schemas/common/reply_envelope_schema.py` | 6.1 slice A |
| ST-API05-001-BE-06 | AC-API-05-01, AC-API-05-06, AC-API-05-07, AC-API-05-08, AC-SEC-API-05-09, AC-SEC-API-05-11 | TC-API05-001-C01, TC-API05-001-J01, TC-API05-001-J02, TC-API05-001-J03, TC-API05-001-J04, TC-API05-001-P01, TC-API05-001-P02, TC-API05-001-P03, TC-API05-001-P04, TC-API05-001-S01, TC-API05-001-S02 | `backend/apps/recognition_api/presenters/reply_envelope_presenter.py` | 6.1 slice A |
| ST-API05-001-BE-07 | AC-SEC-API-05-09 | TC-API05-001-S01 | `backend/apps/recognition_api/utils/error_handler_util.py` | 6.1 slice A |
| ST-API05-001-BE-08 | - | supporting | `backend/apps/recognition_api/main.py` | 6.1 slice A |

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
| 1 | ST-API05-001-BE-01: the register DR-16 differs from the LLD. LLD says: the master list is Annex D.5 only. | Follow the register: reason codes added: INVALID_REQUEST, PAYLOAD_TOO_LARGE (413), CONFLICT, INTERNAL_ERROR, GROUP_INACTIVE, FACE_TOO_SMALL, SPOOF_SUSPECTED, mapped to Annex D codes in `RejectionCode`. | Decided (DR-16) |
| 2 | ST-API05-001-BE-02: the register DR-16 differs from the LLD. LLD says: maps 413 without a named code. | Follow the register: 413 is `PAYLOAD_TOO_LARGE`; the added codes need a status (only 413 is fixed by the register). | Decided (DR-16) |
| 3 | ST-API05-001-BE-03: the register DR-10 differs from the LLD. LLD says: new in this epic. | Follow the register: `InvalidImageException` belongs to EPIC-SEC-01 and other epics list it as Reuse. | Decided (DR-10) |
| 4 | ST-API05-001-BE-04: the register DR-10 differs from the LLD. LLD says: new in this epic. | Follow the register: `PayloadTooLargeException` belongs to EPIC-SEC-01 and other epics list it as Reuse. | Decided (DR-10) |
| 5 | ST-API05-001-BE-07: the register DR-10 differs from the LLD. LLD says: the util builds the body through `ReplyEnvelopePresenter` on its own. | Follow the register: the error body is made by `ErrorBodyService` and `ErrorPresenter` (EPIC-SEC-01); `ErrorHandlerUtil` is a thin adapter that calls them. | Decided (DR-10) |
| 6 | Endpoint list of FR-031.1 differs from Annex D.3 (challenge, series, parameters, evaluations; `{external_user_id}`) (LLD point 1) | {blue}Annex D.3 is the list; update FR-031.1 in the next FRD version.{/blue} | Open: suggested answer applies |
| 7 | Master code list: FR-031.3, Annex D.5 and HLD 13.4 differ; status of `TENANT_SUSPENDED` and `ALLOWANCE_EXCEEDED` (LLD point 2) | {blue}Annex D.5 is the master; replace `LIVENESS_FAILED` by the spoof codes; both tenant codes answer 403.{/blue} | Open: suggested answer applies |
| 8 | 413 is not in Annex D.2 (LLD point 3) | {blue}Add 413 to Annex D.2; `ReasonStatusPolicy` already maps it.{/blue} | Open: suggested answer applies |
| 9 | Reason-code exceptions and the enum in `libs/common` (LLD point 21) | {blue}This epic owns the enum and policy; each business epic owns the exception files of its own codes (rule B7).{/blue} | Open: suggested answer applies |
| 10 | Method names of the platform classes (`authenticate`, `hit`, `invalidate`, `record`, `mask`) (LLD point 22) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |
| 11 | Plain value objects and the `utils/` folder in `apps/recognition_api` (LLD point 23) | {blue}Allowed by rule B1 (`utils`); confirm that the structure checker accepts `_util.py` there.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
