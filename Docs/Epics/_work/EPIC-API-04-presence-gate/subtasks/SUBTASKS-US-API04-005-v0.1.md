# Sub-tasks US-API04-005 Inspect-frame guidance call

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an Integrator developer I want a fast call that tells the terminal whether the face is well placed and what to tell the person, so that the terminal fires a check only when the person has stayed in place.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-005 Inspect-frame guidance call |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API04-05; uses: none |
| Sub-tasks | 6 (`ST-API04-005-BE-01` to `ST-API04-005-BE-06`) |
| Test cases | 17 (C, J, P, S) |
| Test-pack card | `ST-API04-005-BE-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-005-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-005-01 | AC-API-04-11 | the reply carries the gate figures and a hint to show the person, in about 15 ms for the call. | `TC-API04-005-J01` unit (pytest); `TC-API04-005-P01` API (pytest + httpx) | `ST-API04-005-BE-01`, `ST-API04-005-BE-02`, `ST-API04-005-BE-03`, `ST-API04-005-BE-04`, `ST-API04-005-BE-05`, `ST-API04-005-BE-06` |
| SC-API04-005-02 | AC-API-04-12 | the stricter enrolment minimum (20% of the frame height) is applied, as in the enrolment check. | `TC-API04-005-J02` unit (pytest); `TC-API04-005-P02` API (pytest + httpx) | `ST-API04-005-BE-03`, `ST-API04-005-BE-06` |
| SC-API04-005-03 | AC-API-04-13 | nothing about the call is written to the check log, and no image or template is kept. | `TC-API04-005-J03` unit (pytest); `TC-API04-005-P03` API (pytest + httpx) | `ST-API04-005-BE-05`, `ST-API04-005-BE-06` |
| SC-API04-005-04 | AC-API-04-14 | {blue}it is not counted as a check in the usage figures and does not use the monthly allowance.{/blue} | `TC-API04-005-J04` unit (pytest); `TC-API04-005-P04` API (pytest + httpx) | `ST-API04-005-BE-06` |
| SC-API04-005-05 | AC-API-04-15 | the two replies are the same: FDAPI keeps no waiting time or earlier-frame state; the 0.6-second waiting rule is the terminal's. | `TC-API04-005-J05` unit (pytest); `TC-API04-005-P05` API (pytest + httpx) | `ST-API04-005-BE-06` |
| SC-API04-005-06 | AC-API-04-16 | no check, usage count or match is produced by FDAPI on its own. | `TC-API04-005-J06` unit (pytest); `TC-API04-005-P06` API (pytest + httpx) | `ST-API04-005-BE-01`, `ST-API04-005-BE-06` |
| SC-API04-005-07 | AC-SEC-API-04-01 | the server answers 401 with the standard error, does no image work and writes a security-log entry. | `TC-API04-005-S01` security (pytest) | `ST-API04-005-BE-01` |
| SC-API04-005-08 | AC-SEC-API-04-05 | it is refused with `INVALID_IMAGE` (400) or 413 and nothing is processed further. | `TC-API04-005-S02` security (pytest) | `ST-API04-005-BE-03` |
| SC-API04-005-09 | AC-SEC-API-04-06 | the reply is 429 `RATE_LIMITED` with `Retry-After` and the rate-limit headers; the call is not processed. | `TC-API04-005-S03` security (pytest) | `ST-API04-005-BE-01` |
| SC-API04-005-10 | AC-SEC-API-04-07 | no image, template or key appears; only codes, figures and the request id are kept. | `TC-API04-005-S04` security (pytest) | `ST-API04-005-BE-05` |
| Contract of the story | C-API04-05 | Reply and errors match the OpenAPI file | `TC-API04-005-C05` contract (pytest) | `ST-API04-005-BE-01` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-001-BE-03` GateFigures and GateResult value classes | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-001-BE-13` PresenceGateService: assess and evaluate | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-001-BE-14` FrameAnalysisService: decode, detect, pose | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| `ST-API04-002-BE-02` GateHintPolicy | this epic, slice 6.2 (story US-API04-002) | Built first so the cards below can call it and the tests can run |
| `ST-API04-003-BE-02` PresenceLimitsPolicy: standard and resolve | this epic, slice 6.3 (story US-API04-003) | Built first so the cards below can call it and the tests can run |
| `ST-API04-003-BE-05` GateLimitsAdapterService | this epic, slice 6.3 (story US-API04-003) | Built first so the cards below can call it and the tests can run |
| Reuse ApiKeyAuthenticationService, TenantScopeService, RateLimitService, body_size_middleware (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse ImageCheckService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse ReplyEnvelopePresenter (EPIC-API-05), LogMaskingService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-005-BE-01` | all test cases of the story: TC-API04-005-C05, TC-API04-005-J01, TC-API04-005-J02, TC-API04-005-J03, TC-API04-005-J04, TC-API04-005-J05, TC-API04-005-J06, TC-API04-005-P01, TC-API04-005-P02, TC-API04-005-P03, TC-API04-005-P04, TC-API04-005-P05, TC-API04-005-P06, TC-API04-005-S01, TC-API04-005-S02, TC-API04-005-S03, TC-API04-005-S04 | no production code yet: placeholders only |
| 2 | `ST-API04-005-BE-02` | `TC-API04-005-J01`, `TC-API04-005-P01` | exports `router` only |
| 3 | `ST-API04-005-BE-03` | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J02`, `TC-API04-005-P02`, `TC-API04-005-S02` | `InspectFrameRequestSchema`: `check_image`, `check_mode` |
| 4 | `ST-API04-005-BE-04` | `TC-API04-005-J01`, `TC-API04-005-P01` | `InspectFrameResponseSchema` |
| 5 | `ST-API04-005-BE-05` | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J03`, `TC-API04-005-P03`, `TC-API04-005-S04` | `InspectFramePresenter`: `present` |
| 6 | `ST-API04-005-BE-06` | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J02`, `TC-API04-005-P02`, `TC-API04-005-J03`, `TC-API04-005-P03`, `TC-API04-005-J04`, `TC-API04-005-P04`, `TC-API04-005-J05`, `TC-API04-005-P05`, `TC-API04-005-J06`, `TC-API04-005-P06` | `InspectFrameService`: `inspect`, `_hint_for` |
| 7 | `ST-API04-005-BE-01` | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J06`, `TC-API04-005-P06`, `TC-API04-005-S01`, `TC-API04-005-S03`, `TC-API04-005-C05` | `InspectFrameRouter`: `post_inspect_frame` |

## 5. The sub-tasks

### ST-API04-005-BE-01 Inspect-frame route

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/recognition_api/routers/presence_gate/inspect_frame_router.py` (New) |
| Classes and methods | `InspectFrameRouter`: `post_inspect_frame` |
| What to do | Write `InspectFrameRouter.post_inspect_frame` for `POST /v1/faces/inspect-frame` (C-API04-05), a new router folder `routers/presence_gate/`. The guards run first, so a bad key costs no image work. One call to `InspectFrameService.inspect`; the reply goes through the presenter. Scope `device` is required (open point 9, Suggested).<br>Steps (from the LLD, plain words):<br>**InspectFrameRouter.post_inspect_frame**<br>1. Control (A07, A01, AC-SEC-API-04-01): `ApiKeyAuthenticationService.authenticate` runs as a route dependency; no key, wrong key or revoked key gives 401 and a security-log entry before any image work. Scope `device` is required; an admin-scope key is refused (section 11 point 9).<br>2. Control (A04, AC-SEC-API-04-06): `RateLimitService.hit` with the bucket `inspect_frame`; over the limit gives 429 with `Retry-After`.<br>3. Control (A04): `body_size_middleware` refuses a body over the inspect-frame cap with 413 before the body is read.<br>4. Validate the body with `InspectFrameRequestSchema`.<br>5. Call `InspectFrameService.inspect(tenant_id, image, mode)` once.<br>6. Return the envelope through `InspectFramePresenter.present`.<br>**Per DR-15:** the device API rate limit falls back to an in-process counter when Redis is down.<br>**Per DR-16:** a request over the cap answers 413 `PAYLOAD_TOO_LARGE`; a bad field answers 400 `INVALID_REQUEST`.<br>**Register DR-05:** key lookup and verification belong to EPIC-TEN-05 (`KeyVerificationService`, `KeyCacheService`); EPIC-SEC-01 supplies only `SecureTokenService`; the guard calls the TEN-05 classes. |
| Depends on | `ST-API04-005-BE-02`; `ST-API04-005-BE-03`; `ST-API04-005-BE-05`; `ST-API04-005-BE-06`; Reuse ApiKeyAuthenticationService, TenantScopeService, RateLimitService, body_size_middleware (EPIC-SEC-01) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-005-C05`, `TC-API04-005-J01`, `TC-API04-005-J02`, `TC-API04-005-J03`, `TC-API04-005-J04`, `TC-API04-005-J05`, `TC-API04-005-J06`, `TC-API04-005-P01`, `TC-API04-005-P02`, `TC-API04-005-P03`, `TC-API04-005-P04`, `TC-API04-005-P05`, `TC-API04-005-P06`, `TC-API04-005-S01`, `TC-API04-005-S02`, `TC-API04-005-S03`, `TC-API04-005-S04`. Files: J cases in {blue}`backend/libs/presence_gate/services/test_inspect_frame_service.py` (Suggested file; the LLD reserves no unit test file for this story){/blue}; P cases in `backend/tests/api/test_inspect_frame.py` (ST-API04-007-IN-01); S cases in `backend/tests/security/test_gate_security.py` (ST-API04-007-IN-08), saved under `test-results/security/`; C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, table "Steps of the non-trivial methods" |
| OWASP | A01 · AC-SEC-API-04-01 · A call with no key, a wrong key or a revoked key is refused with 401 before any image work<br>A04 · AC-SEC-API-04-06 · Per-key rate limit with its own bucket for inspect-frame; 429 with Retry-After<br>A07 · AC-SEC-API-04-01 · Key sign-in on inspect-frame and every check (key header, hashed key, revoke within 60 s) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-04-01, S03 of AC-SEC-API-04-06 passes, and `@owasp A01 AC-SEC-API-04-01`; `@owasp A04 AC-SEC-API-04-06`; `@owasp A07 AC-SEC-API-04-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: 400, 401, 403 (not device scope), 413, 429 with Retry-After, 503 and the 200 answer (a refusal code is a hint, not an error); each has a test (TC-API04-005-S01 unauthorised, S02 bad input, S03 rate limit, P01 to P06). Identifiers in the path: none; the route is added to the hostile-input sweep and the company-scope manifest. Credential question: not applicable (no form). Late call: not applicable. |

### ST-API04-005-BE-02 Router folder door

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/routers/presence_gate/__init__.py` (New) |
| Classes and methods | exports `router` only |
| What to do | Write `routers/presence_gate/__init__.py`: it exports `router` only, as the other router folders do (rule B15: one folder per module). |
| Depends on | `ST-API04-005-BE-01` |
| Test first | `TC-API04-005-J01`, `TC-API04-005-P01` (SC-API04-005-01). An import test: the folder exports `router` only. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this method) |
| Done when | the cases TC-API04-005-J01, TC-API04-005-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-005-BE-03 Inspect-frame request schema

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py` (New) |
| Classes and methods | `InspectFrameRequestSchema`: `check_image`, `check_mode` |
| What to do | Write `InspectFrameRequestSchema.check_image` and `check_mode`.<br>Steps (from the LLD, plain words):<br>**InspectFrameRequestSchema.check_image**<br>1. Control (A03, AC-SEC-API-04-05): the value must be base64; the type is read from the content (JPEG, PNG or WebP), not from a name; unreadable or oversize gives `INVALID_IMAGE` (400).<br>2. Reuse the platform image check; add no second decoder.<br>3. Unknown fields, including any tenant or group name, are dropped and never read (AC-SEC-API-04-02).<br>**InspectFrameRequestSchema.check_mode**<br>1. Control (A03): `mode` must be exactly `verify` or `enroll`; anything else gives 400 `INVALID_IMAGE` naming the field.<br>**Register DR-16:** a `mode` that is not exactly `verify` or `enroll` answers 400 with the code `INVALID_REQUEST` and the field named. |
| Depends on | Reuse ImageCheckService (EPIC-SEC-01) |
| Test first | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J02`, `TC-API04-005-P02`, `TC-API04-005-S02` (SC-API04-005-01, SC-API04-005-02, SC-API04-005-08). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, table "Steps of the non-trivial methods" |
| OWASP | A03 · AC-SEC-API-04-05 · Image checked by content and size, `mode` checked against the list; refused with INVALID_IMAGE or 413 |
| Done when | the cases TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J02, TC-API04-005-P02, TC-API04-005-S02 pass; the security test S02 of AC-SEC-API-04-05 passes, and `@owasp A03 AC-SEC-API-04-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-005-BE-04 Inspect-frame reply schema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py` (New) |
| Classes and methods | `InspectFrameResponseSchema` |
| What to do | Write `InspectFrameResponseSchema`: `ready`, `code`, `hint`, `face_height_pct`, `face_center_offset_pct`, `yaw`, `pitch`, `roll`, `faces_found`, `background_faces_ignored` (Suggested names, open point 11; the OpenAPI file fixes them). |
| Depends on | `ST-API04-001-BE-03` |
| Test first | `TC-API04-005-J01`, `TC-API04-005-P01` (SC-API04-005-01). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this method) |
| Done when | the cases TC-API04-005-J01, TC-API04-005-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-005-BE-05 Inspect-frame presenter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/inspect_frame_presenter.py` (New) |
| Classes and methods | `InspectFramePresenter`: `present` |
| What to do | Write `InspectFramePresenter.present`.<br>Steps (from the LLD, plain words):<br>**InspectFramePresenter.present**<br>1. Control (A02, A09, AC-SEC-API-04-07): copy only the allowed fields: ready flag, code, hint and the figures. No image, template, key or tenant detail.<br>2. Wrap in the standard envelope (EPIC-API-05) with the request id.<br>3. `LogMaskingService.filter` keeps the same fields out of the logs. |
| Depends on | `ST-API04-005-BE-04`; Reuse ReplyEnvelopePresenter (EPIC-API-05), LogMaskingService (EPIC-SEC-01) |
| Test first | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J03`, `TC-API04-005-P03`, `TC-API04-005-S04` (SC-API04-005-01, SC-API04-005-03, SC-API04-005-10). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, table "Steps of the non-trivial methods" |
| OWASP | A02 · AC-SEC-API-04-07 · Reply and presenter carry only codes, figures and the request id; no image, template or key<br>A09 · AC-SEC-API-04-07 · Logs and metrics keep no image, template or key; inspect-frame is not logged |
| Done when | the cases TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J03, TC-API04-005-P03, TC-API04-005-S04 pass; the security test S04 of AC-SEC-API-04-07 passes, and `@owasp A02 AC-SEC-API-04-07`; `@owasp A09 AC-SEC-API-04-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-005-BE-06 InspectFrameService: guide the person

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/services/inspect_frame_service.py` (New) |
| Classes and methods | `InspectFrameService`: `inspect`, `_hint_for` |
| What to do | Write `InspectFrameService.inspect` and `_hint_for`.<br>Steps (from the LLD, plain words):<br>**InspectFrameService.inspect**<br>1. Read the limits with `GateLimitsAdapterService.read`; resolve for `mode` with `PresenceLimitsPolicy.resolve` (enroll gives the 20 % minimum).<br>2. Analyse the frame with `FrameAnalysisService.analyse`.<br>3. Call `PresenceGateService.assess` (the non-raising call): a refusal code is not an error here; it is returned as a hint with the figures (HTTP 200).<br>4. `_hint_for`: take the hint text from `GateHintPolicy.hint_for`.<br>5. Write nothing to the check log or the usage counter (AC-API-04-13, AC-API-04-14). Keep nothing between calls (AC-API-04-15).<br>6. A model failure raises `GateModelUnavailableException` (503). |
| Depends on | `ST-API04-001-BE-13`; `ST-API04-001-BE-14`; `ST-API04-002-BE-02`; `ST-API04-003-BE-02`; `ST-API04-003-BE-05` |
| Test first | `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J02`, `TC-API04-005-P02`, `TC-API04-005-J03`, `TC-API04-005-P03`, `TC-API04-005-J04`, `TC-API04-005-P04`, `TC-API04-005-J05`, `TC-API04-005-P05`, `TC-API04-005-J06`, `TC-API04-005-P06` (SC-API04-005-01, SC-API04-005-02, SC-API04-005-03, SC-API04-005-04, SC-API04-005-05, SC-API04-005-06). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J02, TC-API04-005-P02, TC-API04-005-J03, TC-API04-005-P03, TC-API04-005-J04, TC-API04-005-P04, TC-API04-005-J05, TC-API04-005-P05, TC-API04-005-J06, TC-API04-005-P06 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-005-BE-01` | SC-API04-005-01, SC-API04-005-06, SC-API04-005-07, SC-API04-005-09, contract of the story | TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J06, TC-API04-005-P06, TC-API04-005-S01, TC-API04-005-S03, TC-API04-005-C05 | backend/apps/recognition_api/routers/presence_gate/inspect_frame_router.py | LLD 6.5 |
| `ST-API04-005-BE-02` | SC-API04-005-01 | TC-API04-005-J01, TC-API04-005-P01 | backend/apps/recognition_api/routers/presence_gate/__init__.py | LLD 6.5 |
| `ST-API04-005-BE-03` | SC-API04-005-01, SC-API04-005-02, SC-API04-005-08 | TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J02, TC-API04-005-P02, TC-API04-005-S02 | backend/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py | LLD 6.5 |
| `ST-API04-005-BE-04` | SC-API04-005-01 | TC-API04-005-J01, TC-API04-005-P01 | backend/apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py | LLD 6.5 |
| `ST-API04-005-BE-05` | SC-API04-005-01, SC-API04-005-03, SC-API04-005-10 | TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J03, TC-API04-005-P03, TC-API04-005-S04 | backend/apps/recognition_api/presenters/inspect_frame_presenter.py | LLD 6.5 |
| `ST-API04-005-BE-06` | SC-API04-005-01, SC-API04-005-02, SC-API04-005-03, SC-API04-005-04, SC-API04-005-05, SC-API04-005-06 | TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J02, TC-API04-005-P02, TC-API04-005-J03, TC-API04-005-P03, TC-API04-005-J04, TC-API04-005-P04, TC-API04-005-J05, TC-API04-005-P05, TC-API04-005-J06, TC-API04-005-P06 | backend/libs/presence_gate/services/inspect_frame_service.py | LLD 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | {blue}Register DR-05{/blue} on `ST-API04-005-BE-01`: the register says: key lookup and verification belong to EPIC-TEN-05 (`KeyVerificationService`, `KeyCacheService`); EPIC-SEC-01 supplies only `SecureTokenService`; the guard calls the TEN-05 classes. LLD says: `ApiKeyAuthenticationService` is an EPIC-SEC-01 class that does the key check. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | {blue}Register DR-16{/blue} on `ST-API04-005-BE-03`: the register says: a `mode` that is not exactly `verify` or `enroll` answers 400 with the code `INVALID_REQUEST` and the field named. LLD says: 400 `INVALID_IMAGE` naming the field. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 3 | May an admin-scope key call inspect-frame; which group applies (open point 9). | {blue}Device scope only; tenant-level limits; optional `group_id` checked against the tenant if ABC needs it.{/blue} | - |
| 4 | Rate limit and body cap of inspect-frame (open point 10). | {blue}Own bucket (1800 per key per minute, Suggested), smaller body cap, not counted in usage, not logged.{/blue} | - |
| 5 | The LLD reserves no unit test file for the card classes of this story. | {blue}Suggested `backend/libs/presence_gate/services/test_inspect_frame_service.py`.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
