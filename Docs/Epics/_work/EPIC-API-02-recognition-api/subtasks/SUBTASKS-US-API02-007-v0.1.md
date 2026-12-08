# Sub-tasks US-API02-007: Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want every reply to carry a request ID, the processing time and the rate-limit headers, and every refusal a reason code from the list, so that a slow or odd result can be traced and the terminal can tell the person what to do.*

| Item | Value |
|---|---|
| Story | US-API02-007 Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 4 (BE-01, BE-02, BE-03, BE-04) |
| Test-pack card | ST-API02-007-BE-02 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-007-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-007-01 | AC-API-02-16 | Given any reply, when it is received, then it carries the request ID (header X-Request-Id and field request_id; the caller's own ID is kept if sent), the processing time and the rate-limit headers X-RateLimit-Limit and X-RateLimit-Remaining. | TC-API02-007-J01 (unit, `backend/apps/recognition_api/middleware/test_processing_time_middleware.py`); TC-API02-007-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-007-BE-03, ST-API02-007-BE-01, ST-API02-007-BE-02 |
| AC-US-API02-007-02 | AC-API-02-17 | Given a refused check (presence, live-person, challenge, key or limit), when the reply is made, then it carries a reason code from the rejection-code list (FR-031) and a message; there is no silent failure and no bare 500. | TC-API02-007-J02 (unit, `backend/apps/recognition_api/middleware/test_processing_time_middleware.py`); TC-API02-007-P02 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-007-BE-04, ST-API02-007-BE-02 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse RequestIdMiddleware.dispatch (EPIC-SEC-01) | ST-API02-007-BE-03 |
| Reuse RejectionReplyPolicy.reply_for (EPIC-API-01) | ST-API02-007-BE-04 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-007-BE-02 | all cases of the story as placeholders: TC-API02-007-J01/TC-API02-007-P01, TC-API02-007-J02/TC-API02-007-P02 | tests of backend/apps/recognition_api/middleware/test_processing_time_middleware.py |
| 2 | ST-API02-007-BE-01 | TC-API02-007-J01, TC-API02-007-P01 | backend/apps/recognition_api/middleware/processing_time_middleware.py |
| 3 | ST-API02-007-BE-03 | TC-API02-007-J01, TC-API02-007-P01 | RequestIdMiddleware.dispatch |
| 4 | ST-API02-007-BE-04 | TC-API02-007-J02, TC-API02-007-P02 | RejectionReplyPolicy.reply_for |

## 5. The sub-tasks

### ST-API02-007-BE-01 ProcessingTimeMiddleware.dispatch

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/middleware/processing_time_middleware.py` (New) |
| Classes and methods | ProcessingTimeMiddleware.dispatch (sets X-Processing-Ms and request.state.processing_ms) |
| What to do | Write the middleware. It runs for every reply, adds the header and keeps the request id.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01; C-API02-02. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-007-J01, TC-API02-007-P01 (written first in ST-API02-007-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-007-BE-02 TestProcessingTime.test_header_and_field_present

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/test_processing_time_middleware.py` (New) |
| Classes and methods | TestProcessingTime.test_header_and_field_present; TestProcessingTime.test_request_id_kept |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-007-J01/TC-API02-007-P01, TC-API02-007-J02/TC-API02-007-P02; named tests: TestProcessingTime.test_header_and_field_present; TestProcessingTime.test_request_id_kept |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-007-BE-03 Wire RequestIdMiddleware.dispatch

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app (X-Request-Id and X-RateLimit headers)); built in backend/apps/recognition_api/middleware/request_id_middleware.py (EPIC-SEC-01) (not changed here) |
| Classes and methods | RequestIdMiddleware.dispatch (platform class; contract -) |
| What to do | Do not rebuild `RequestIdMiddleware.dispatch`. Call it from main.create_app (X-Request-Id and X-RateLimit headers) (built by backend/apps/recognition_api/middleware/request_id_middleware.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse RequestIdMiddleware.dispatch (EPIC-SEC-01) |
| Test first | TC-API02-007-J01, TC-API02-007-P01 (written first in ST-API02-007-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of RequestIdMiddleware.dispatch) |
| Prevention checks | Branch table: X-Request-Id and rate-limit headers present on 200, 4xx and 5xx; one case each (TC-API02-007-J01, TC-API02-007-P01). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-007-BE-04 Wire RejectionReplyPolicy.reply_for

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in CheckPipelineService (every refusal maps to code, message, hint); built in backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05) (not changed here) |
| Classes and methods | RejectionReplyPolicy.reply_for (platform class; contract -) |
| What to do | Do not rebuild `RejectionReplyPolicy.reply_for`. Call it from CheckPipelineService (every refusal maps to code, message, hint) (built by backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05)). The card is the wiring and the test that proves the control.<br>**Per DR-16:** The reply policy also covers INVALID_REQUEST, PAYLOAD_TOO_LARGE, CONFLICT, INTERNAL_ERROR, GROUP_INACTIVE and the photo codes mapped to Annex D codes (FACE_TOO_SMALL, SPOOF_SUSPECTED). |
| Depends on | Reuse RejectionReplyPolicy.reply_for (EPIC-API-01) |
| Test first | TC-API02-007-J02, TC-API02-007-P02 (written first in ST-API02-007-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of RejectionReplyPolicy.reply_for) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-16 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-007-BE-01 | AC-US-API02-007-01 | TC-API02-007-J01, TC-API02-007-P01 | backend/apps/recognition_api/middleware/processing_time_middleware.py | 6.4 |
| ST-API02-007-BE-02 | supporting | covered by ST-API02-007-BE-02 | backend/apps/recognition_api/middleware/test_processing_time_middleware.py | 6.4 |
| ST-API02-007-BE-03 | AC-US-API02-007-01 | TC-API02-007-J01, TC-API02-007-P01 | RequestIdMiddleware.dispatch | 6.4 |
| ST-API02-007-BE-04 | AC-US-API02-007-02 | TC-API02-007-J02, TC-API02-007-P02 | RejectionReplyPolicy.reply_for | 6.4 |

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
| 1 | TBD-API02-05 (EPIC-API-05 owns the rejection-code list) | {blue}Stand-in List of Annex D D.5 written by EPIC-API-01 behind `RejectionCode`, `RejectionReplyPolicy.reply_for` until: EPIC-API-05 LLD{/blue} | |
| 2 | LLD open point 5: Code names. FR-003.2 says RATE_LIMIT_EXCEEDED; Annex D D.5 says RATE_LIMITED. HLD 13.4 uses LIVENESS_FAILED, not in D.5. FR-031.3 names 413; D.2 has no 413. | {blue}One code list in the OpenAPI file; align FRD, HLD and Annex D.{/blue} | |
| 3 | ST-API02-007-BE-04: LLD names the Annex D D.5 list only. The register (DR-16) is used on the card. | {blue}Fold DR-16 into LLD v0.2{/blue} | |
| 4 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
