# Sub-tasks US-API02-010: Integrator developer gets clean validation of every field and image

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want wrong fields and hostile or oversized images to be refused with a clear error, so that nothing unsafe is searched or processed.*

| Item | Value |
|---|---|
| Story | US-API02-010 Integrator developer gets clean validation of every field and image (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 6 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06) |
| Test-pack card | ST-API02-010-BE-03 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-010-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-010-01 | AC-SEC-API-02-04 | Given a request with a field of the wrong type, length, format or range (external_user_id, group_id, frames, threshold, top_k outside 1 to 10, challenge_id), when it is sent, then the server answers 400 naming the field and no search is made; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | TC-API02-010-S01 (security test, `backend/tests/security/`) | ST-API02-010-BE-01, ST-API02-010-BE-03 |
| AC-US-API02-010-02 | AC-SEC-API-02-05 | Given an image that is not JPEG, PNG or WebP by its content, is damaged, is larger than 12 MB, or a request larger than 50 MB compressed, when it is sent, then damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | TC-API02-010-S02 (security test, `backend/tests/security/`) | ST-API02-010-BE-04, ST-API02-010-BE-06, ST-API02-010-BE-03 |
| AC-US-API02-010-03 | AC-SEC-API-02-06 | Given a request that carries a web address where an image is expected, when it is sent, then it is refused with INVALID_IMAGE and the server makes no outside call to that address. | TC-API02-010-S03 (security test, `backend/tests/security/`) | ST-API02-010-BE-05, ST-API02-010-BE-03 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse ImageCheckService.check_image (EPIC-SEC-01) | ST-API02-010-BE-04 |
| Reuse PhotoInput.check_photos (EPIC-API-01) | ST-API02-010-BE-05 |
| Reuse BodySizeMiddleware.dispatch (EPIC-SEC-01) | ST-API02-010-BE-06 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-010-BE-03 | all cases of the story as placeholders: TC-API02-010-S01, TC-API02-010-S02, TC-API02-010-S03 | tests of backend/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py |
| 2 | ST-API02-010-BE-01 | TC-API02-010-S01 | backend/apps/recognition_api/schemas/recognition/verify_request_schema.py |
| 3 | ST-API02-010-BE-02 | cases of the test-pack card stay green | backend/apps/recognition_api/schemas/recognition/identify_request_schema.py |
| 4 | ST-API02-010-BE-04 | TC-API02-010-S02 | ImageCheckService.check_image |
| 5 | ST-API02-010-BE-05 | TC-API02-010-S03 | PhotoInput.check_photos |
| 6 | ST-API02-010-BE-06 | TC-API02-010-S02 | BodySizeMiddleware.dispatch |

## 5. The sub-tasks

### ST-API02-010-BE-01 VerifyRequest.check_fields

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/recognition/verify_request_schema.py` (New) |
| Classes and methods | VerifyRequest.check_fields; VerifyRequest.to_command |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-01.<br>Controls built here: Every field has type, length, format and range (top_k 1 to 10, threshold range); hostile text stays plain text; unknown fields are refused<br>**Per DR-08:** group_id is the site id as text (flat group model), checked for length and characters only. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-010-S01 (written first in ST-API02-010-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this card) |
| OWASP | A03 · AC-SEC-API-02-04 · Every field has type, length, format and range (top_k 1 to 10, threshold range); hostile text stays plain text; unknown fields are refused |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-04` passes, and `@owasp A03 AC-SEC-API-02-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. |

### ST-API02-010-BE-02 IdentifyRequest.check_fields

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/recognition/identify_request_schema.py` (New) |
| Classes and methods | IdentifyRequest.check_fields; IdentifyRequest.to_command |
| What to do | Write the Pydantic schema. Unknown fields are refused (extra=forbid), each field has type, length and range, text stays plain text.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract C-API02-02.<br>Controls built here: {blue}No request field can switch a check off or loosen it; unknown fields are refused{/blue}<br>**Per DR-08:** group_id is the site id as text (flat group model), checked for length and characters only. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API02-010-BE-03 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this card) |
| OWASP | A04 · AC-SEC-API-02-17 · {blue}No request field can switch a check off or loosen it; unknown fields are refused{/blue} |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `TC-API02-002-S01` of `AC-SEC-API-02-17` passes, and `@owasp A04 AC-SEC-API-02-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. |

### ST-API02-010-BE-03 TestRecognitionRequests.test_top_k_1_to_10

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py` (New) |
| Classes and methods | TestRecognitionRequests.test_top_k_1_to_10; TestRecognitionRequests.test_threshold_range; TestRecognitionRequests.test_unknown_field_refused |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-010-S01, TC-API02-010-S02, TC-API02-010-S03; named tests: TestRecognitionRequests.test_top_k_1_to_10; TestRecognitionRequests.test_threshold_range; TestRecognitionRequests.test_unknown_field_refused |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-010-BE-04 Wire ImageCheckService.check_image

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in OpenCvImageDecoderService.decode (EPIC-API-01); built in backend/libs/ml_runtime/ (EPIC-SEC-01, Image check) (not changed here) |
| Classes and methods | ImageCheckService.check_image (platform class; contract -) |
| What to do | Do not rebuild `ImageCheckService.check_image`. Call it from OpenCvImageDecoderService.decode (EPIC-API-01) (built by backend/libs/ml_runtime/ (EPIC-SEC-01, Image check)). The card is the wiring and the test that proves the control.<br>Controls to prove: An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise |
| Depends on | Reuse ImageCheckService.check_image (EPIC-SEC-01) |
| Test first | TC-API02-010-S02 (written first in ST-API02-010-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of ImageCheckService.check_image) |
| OWASP | A03 · AC-SEC-API-02-05 · An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise |
| Prevention checks | Branch table: INVALID_IMAGE for wrong type, damaged or over 12 MB; nothing written to disk; one case each (TC-API02-010-S02). |
| Done when | the security test `S02` of `AC-SEC-API-02-05` passes, and `@owasp A03 AC-SEC-API-02-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-010-BE-05 Wire PhotoInput.check_photos

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in VerifyRequest and IdentifyRequest extend PhotoInput; built in backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01) (not changed here) |
| Classes and methods | PhotoInput.check_photos (platform class; contract C-API02-01; C-API02-02) |
| What to do | Do not rebuild `PhotoInput.check_photos`. Call it from VerifyRequest and IdentifyRequest extend PhotoInput (built by backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address |
| Depends on | Reuse PhotoInput.check_photos (EPIC-API-01) |
| Test first | TC-API02-010-S03 (written first in ST-API02-010-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of PhotoInput.check_photos) |
| OWASP | A10 · AC-SEC-API-02-06 · A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S03` of `AC-SEC-API-02-06` passes, and `@owasp A10 AC-SEC-API-02-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-010-BE-06 Wire BodySizeMiddleware.dispatch

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app); built in backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01) (not changed here) |
| Classes and methods | BodySizeMiddleware.dispatch (platform class; contract -) |
| What to do | Do not rebuild `BodySizeMiddleware.dispatch`. Call it from main.create_app (built by backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: A request over 50 MB compressed is refused 413 before the body is read |
| Depends on | Reuse BodySizeMiddleware.dispatch (EPIC-SEC-01) |
| Test first | TC-API02-010-S02 (written first in ST-API02-010-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of BodySizeMiddleware.dispatch) |
| OWASP | A04 · AC-SEC-API-02-05 · A request over 50 MB compressed is refused 413 before the body is read |
| Prevention checks | Branch table: 413 before the body is read; a normal body passes; one case each (TC-API02-010-S02). |
| Done when | the security test `S02` of `AC-SEC-API-02-05` passes, and `@owasp A04 AC-SEC-API-02-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-010-BE-01 | AC-US-API02-010-01 | TC-API02-010-S01 | backend/apps/recognition_api/schemas/recognition/verify_request_schema.py | 6.5 |
| ST-API02-010-BE-02 | supporting | covered by ST-API02-010-BE-03 | backend/apps/recognition_api/schemas/recognition/identify_request_schema.py | 6.5 |
| ST-API02-010-BE-03 | supporting | covered by ST-API02-010-BE-03 | backend/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py | 6.5 |
| ST-API02-010-BE-04 | AC-US-API02-010-02 | TC-API02-010-S02 | ImageCheckService.check_image | 6.5 |
| ST-API02-010-BE-05 | AC-US-API02-010-03 | TC-API02-010-S03 | PhotoInput.check_photos | 6.5 |
| ST-API02-010-BE-06 | AC-US-API02-010-02 | TC-API02-010-S02 | BodySizeMiddleware.dispatch | 6.5 |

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
| 1 | None for this story beyond the LLD open points. | - | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
