# Sub-tasks US-API03-010 Integrator developer gets clean validation of every field and image

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want wrong fields and hostile or oversized images to be refused with a clear error, so that nothing unsafe is processed.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-010 Integrator developer gets clean validation of every field and image |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 5 (`ST-API03-010-BE-01` to `ST-API03-010-BE-05`) |
| Test cases | 4 (C, S) |
| Test-pack card | `ST-API03-010-BE-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-010-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-010-01 | AC-SEC-API-03-04 | the server answers 400 naming the field and no image is processed; hostile text (quotes, comment marks, line breaks, script) in any text field is kept as plain text, changes no query and no log line. | `TC-API03-010-S01` security (pytest) | `ST-API03-010-BE-01`, `ST-API03-010-BE-02`, `ST-API03-010-BE-04` |
| AC-US-API03-010-02 | AC-SEC-API-03-05 | damaged or wrong-type images are refused with INVALID_IMAGE, oversized ones with 413, nothing is processed and no file is written. | `TC-API03-010-S02` security (pytest) | `ST-API03-010-BE-01`, `ST-API03-010-BE-03`, `ST-API03-010-BE-05` |
| AC-US-API03-010-03 | AC-SEC-API-03-06 | it is refused with INVALID_IMAGE and the server makes no outside call to that address. | `TC-API03-010-S03` security (pytest) | `ST-API03-010-BE-04` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-010-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| Reuse ImageCheckService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse PhotoInput (EPIC-API-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse BodySizeMiddleware (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-010-BE-02` | all test cases of the story: TC-API03-010-C01, TC-API03-010-S01, TC-API03-010-S02, TC-API03-010-S03 | no production code yet: placeholders only |
| 2 | `ST-API03-010-BE-04` | `TC-API03-010-S01`, `TC-API03-010-S03` | PhotoInput.check_photos |
| 3 | `ST-API03-010-BE-01` | `TC-API03-010-S01`, `TC-API03-010-S02` | LivenessRequest.check_fields; LivenessRequest.to_command |
| 4 | `ST-API03-010-BE-03` | `TC-API03-010-S02` | ImageCheckService.check_image |
| 5 | `ST-API03-010-BE-05` | `TC-API03-010-S02` | BodySizeMiddleware.dispatch |

## 5. The sub-tasks

### ST-API03-010-BE-01 Liveness request schema

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/liveness/liveness_request_schema.py` (New) |
| Classes and methods | LivenessRequest.check_fields; LivenessRequest.to_command |
| What to do | Write `LivenessRequest.check_fields` and `to_command`: type, length, format and range of `frames` (2 to 5), `image`, `ir_image` and `challenge_id`; unknown fields are refused; hostile text stays plain text. Frames and image together: frames wins; exactly one frame is refused (Suggested, Appendix B item 4). It extends `PhotoInput`.<br>**Register DR-16:** a wrong field answers 400 with the code `INVALID_REQUEST` and the field named. |
| Depends on | `ST-API03-010-BE-04` |
| Test first | `TC-API03-010-S01`, `TC-API03-010-S02` (AC-US-API03-010-01, AC-US-API03-010-02). Written in the files named by the test-pack card `ST-API03-010-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A03 · AC-SEC-API-03-04 · Every field has type, length, format and range; frames 2 to 5; hostile text stays plain text; unknown fields are refused |
| Done when | the cases TC-API03-010-S01, TC-API03-010-S02 pass; the security test S01 of AC-SEC-API-03-04 passes, and `@owasp A03 AC-SEC-API-03-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-010-BE-02 Unit tests of the request schema

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/schemas/liveness/test_liveness_request_schema.py` (New) |
| Classes and methods | TestLivenessRequest.test_frames_2_to_5; TestLivenessRequest.test_url_is_invalid_image; TestLivenessRequest.test_unknown_field_refused |
| What to do | Write `test_frames_2_to_5`, `test_url_is_invalid_image` and `test_unknown_field_refused` first. |
| Depends on | `ST-API03-010-BE-01` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-010-C01`, `TC-API03-010-S01`, `TC-API03-010-S02`, `TC-API03-010-S03`. Files: J cases in `backend/apps/recognition_api/schemas/liveness/test_liveness_request_schema.py` (ST-API03-010-BE-02); S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-010-BE-03 Wire the image check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/ml_runtime/ (EPIC-SEC-01, Image check). Wired in: OpenCvImageDecoderService.decode (EPIC-API-01). Action: reuse and wire |
| Classes and methods | ImageCheckService.check_image |
| What to do | Reuse `ImageCheckService.check_image` (backend/libs/ml_runtime/ (EPIC-SEC-01, Image check)). Do not rebuild it. Call it where the LLD says: OpenCvImageDecoderService.decode (EPIC-API-01). Write the test that proves the behaviour: An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise.<br>**Per DR-10:** `InvalidImageException` belongs to EPIC-SEC-01; this card reuses it. |
| Depends on | Reuse ImageCheckService (EPIC-SEC-01) |
| Test first | `TC-API03-010-S02` (AC-US-API03-010-02). Written in the files named by the test-pack card `ST-API03-010-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A03 · AC-SEC-API-03-05 · An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise |
| Done when | the cases TC-API03-010-S02 pass; the security test S02 of AC-SEC-API-03-05 passes, and `@owasp A03 AC-SEC-API-03-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-010-BE-04 Wire PhotoInput and refuse web addresses

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01). Wired in: LivenessRequest extends PhotoInput. Action: reuse and wire |
| Classes and methods | PhotoInput.check_photos |
| What to do | Reuse `PhotoInput.check_photos` (backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01)). Do not rebuild it. Call it where the LLD says: LivenessRequest extends PhotoInput. Write the test that proves the behaviour: A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address. |
| Depends on | Reuse PhotoInput (EPIC-API-01) |
| Test first | `TC-API03-010-S01`, `TC-API03-010-S03` (AC-US-API03-010-01, AC-US-API03-010-03). Written in the files named by the test-pack card `ST-API03-010-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A10 · AC-SEC-API-03-06 · A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address |
| Done when | the cases TC-API03-010-S01, TC-API03-010-S03 pass; the security test S03 of AC-SEC-API-03-06 passes, and `@owasp A10 AC-SEC-API-03-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-010-BE-05 Wire the body size limit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01). Wired in: main.create_app. Action: reuse and wire |
| Classes and methods | BodySizeMiddleware.dispatch |
| What to do | Reuse `BodySizeMiddleware.dispatch` (backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: main.create_app. Write the test that proves the behaviour: A request over 50 MB compressed is refused 413 before the body is read.<br>**Per DR-16:** a request over the limit answers 413 `PAYLOAD_TOO_LARGE` (`PayloadTooLargeException`, EPIC-SEC-01, DR-10). |
| Depends on | Reuse BodySizeMiddleware (EPIC-SEC-01) |
| Test first | `TC-API03-010-S02` (AC-US-API03-010-02). Written in the files named by the test-pack card `ST-API03-010-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A04 · AC-SEC-API-03-05 · A request over 50 MB compressed is refused 413 before the body is read |
| Done when | the cases TC-API03-010-S02 pass; the security test S02 of AC-SEC-API-03-05 passes, and `@owasp A04 AC-SEC-API-03-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: 413 for an image over 12 MB or a request over 50 MB compressed. Test: TC-API03-010-S02. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-010-BE-01` | AC-US-API03-010-01, AC-US-API03-010-02 | TC-API03-010-S01, TC-API03-010-S02 | backend/apps/recognition_api/schemas/liveness/liveness_request_schema.py | LLD 6.6 |
| `ST-API03-010-BE-02` | AC-US-API03-010-01 | TC-API03-010-S01 | backend/apps/recognition_api/schemas/liveness/test_liveness_request_schema.py | LLD 6.6 |
| `ST-API03-010-BE-03` | AC-US-API03-010-02 | TC-API03-010-S02 | ImageCheckService.check_image | LLD 6.6 |
| `ST-API03-010-BE-04` | AC-US-API03-010-01, AC-US-API03-010-03 | TC-API03-010-S01, TC-API03-010-S03 | PhotoInput.check_photos | LLD 6.6 |
| `ST-API03-010-BE-05` | AC-US-API03-010-02 | TC-API03-010-S02 | BodySizeMiddleware.dispatch | LLD 6.6 |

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
| 1 | {blue}Register DR-16{/blue} on `ST-API03-010-BE-01`: the register says: a wrong field answers 400 with the code `INVALID_REQUEST` and the field named. LLD says: stories and the contract table say `400 BAD_REQUEST`. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Frames and image together; one frame alone (Appendix B item 4). | {blue}Frames wins; exactly one frame is refused.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
