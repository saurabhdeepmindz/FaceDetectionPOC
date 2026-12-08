# Sub-tasks US-SEC01-008 Input handling: images are checked by content and not stored - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-008 Input handling: images are checked by content and not stored (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (008-BE-01, 008-BE-02, 008-BE-03, 008-BE-04, 008-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want an image with a wrong type, too large, unsafe name or damaged to be refused (413 for oversize) and an accepted image to be processed in memory and not stored.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-008-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-008-01 | AC-SEC-PLT-15 (security) | Given an image with a wrong type (by content, not name), too large, an unsafe name or damaged, when it is uploaded, then it is refused (413 for oversize) and an accepted image is processed in memory and not stored. | TC-SEC01-008-S01 | `TC-SEC01-008-S01`: `backend/tests/security/test_image_upload.py` (ST-SEC01-008-BE-04): `build`, `test_each_case_refused_or_accepted_in_memory` | ST-SEC01-008-BE-02, ST-SEC01-008-BE-04 (also ST-SEC01-011-BE-01) |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-005-BE-01 | US-SEC01-005 - StrictRequestModel | ST-SEC01-008-BE-01 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-008-BE-04 |
| ST-SEC01-024-BE-04 | US-SEC01-024 - ModelIntegrityService | ST-SEC01-008-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-008-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-008-BE-04 | TC-SEC01-008-S01 (all cases of the story, as placeholders) | `backend/tests/data/images/make_upload_test_set.py` |
| 2 | ST-SEC01-008-BE-01 | supporting test only | ImagePayloadSchema |
| 3 | ST-SEC01-008-BE-03 | supporting test only | PayloadTooLargeException, InvalidImageException |
| 4 | ST-SEC01-008-BE-02 | TC-SEC01-008-S01; unit file `test_image_check_service.py` | ImageCheckService, CheckedImage |
| 5 | ST-SEC01-008-BE-05 | supporting test only | (door) |

## 5. The sub-tasks

### ST-SEC01-008-BE-01 - ImagePayloadSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/common/image_payload_schema.py` - New |
| Classes and methods | **ImagePayloadSchema**: `image_base64` (length cap), `declared_name`; extends `StrictRequestModel` |
| What to do | 1. Create `backend/apps/recognition_api/schemas/common/image_payload_schema.py`.<br>2. Build what the LLD names: ImagePayloadSchema: `image_base64` (length cap), `declared_name`; extends `StrictRequestModel`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-005-BE-01 (StrictRequestModel) - story 005 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-008-BE-02 - ImageCheckService, CheckedImage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/services/image_check_service.py` - New<br>`backend/libs/ml_runtime/models/checked_image_model.py` - New<br>`backend/libs/ml_runtime/services/test_image_check_service.py` - New (unit test beside the class) |
| Classes and methods | **ImageCheckService**, **CheckedImage**: `check(data, declared_name)` returns `CheckedImage`; private `_sniff_type`, `_safe_name`, `_decode_in_memory` |
| What to do | 1. Write the unit test file `backend/libs/ml_runtime/services/test_image_check_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/ml_runtime/services/image_check_service.py`; Create `backend/libs/ml_runtime/models/checked_image_model.py`.<br>3. Build what the LLD names: ImageCheckService, CheckedImage: `check(data, declared_name)` returns `CheckedImage`; private `_sniff_type`, `_safe_name`, `_decode_in_memory`.<br>4. Steps of `ImageCheckService.check` (LLD 6.2): 1. **control:** Read the type from the first bytes (JPEG, PNG, WebP), not from the name or the content type 2. **Refuse above 12 MB with `PAYLOAD_TOO_LARGE` (413); refuse an unsafe `declared_name`** (not `^[A-Za-z0-9._-]{1,100}$`) 3. **control:** Read the header size first and refuse above the pixel cap (decompression-bomb guard) 4. Decode in memory; a damaged image gives `INVALID_IMAGE`; nothing is written to disk<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-008-BE-03 (PayloadTooLargeException) |
| Test first | Unit test beside the class: `backend/libs/ml_runtime/services/test_image_check_service.py` (supporting, no TC id; carries US-SEC01-008 and the criterion).<br>`TC-SEC01-008-S01` (AC-SEC-PLT-15) in `backend/tests/security/test_image_upload.py` (card ST-SEC01-008-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`ImageCheckService.check`) |
| OWASP | A03 · AC-SEC-PLT-15 · Image type read from content, size and name checked, decoded in memory only (ImageCheckService.check)<br>A08 · AC-SEC-PLT-15 · Image checked by content, never trusted by name (second code) (ImageCheckService.check) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A03 AC-SEC-PLT-15` is in the class block of the pseudo-code; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A08 AC-SEC-PLT-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-008-BE-03 - PayloadTooLargeException, InvalidImageException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/payload_too_large_exception.py` - New<br>`backend/libs/ml_runtime/errors/invalid_image_exception.py` - New |
| Classes and methods | **PayloadTooLargeException**, **InvalidImageException**: `PAYLOAD_TOO_LARGE` (413); `INVALID_IMAGE` (400, existing code of Annex D.5) |
| What to do | 1. Create `backend/libs/common/errors/payload_too_large_exception.py`; Create `backend/libs/ml_runtime/errors/invalid_image_exception.py`.<br>2. Build what the LLD names: PayloadTooLargeException, InvalidImageException: `PAYLOAD_TOO_LARGE` (413); `INVALID_IMAGE` (400, existing code of Annex D.5).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-008-BE-04 - UploadTestSetBuilder, TestImageUpload

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/data/images/make_upload_test_set.py` - New<br>`backend/tests/security/test_image_upload.py` - New |
| Classes and methods | **UploadTestSetBuilder**, **TestImageUpload**: `build(folder)` writes wrong type, oversize, unsafe name, damaged, valid images; `test_each_case_refused_or_accepted_in_memory` |
| What to do | 1. Create `backend/tests/data/images/make_upload_test_set.py`, `backend/tests/security/test_image_upload.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-008-S01` (AC-SEC-PLT-15): `build`, `test_each_case_refused_or_accepted_in_memory`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-008-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-008-BE-05 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` |
| What to do | 1. Open `backend/libs/ml_runtime/__init__.py`. Replace the empty `__all__` with the public names of the library: `ImageCheckService`, `CheckedImage`, `PayloadTooLargeException`, `InvalidImageException`, `ModelIntegrityService`. |
| Depends on | ST-SEC01-008-BE-02 (ImageCheckService)<br>ST-SEC01-008-BE-03 (PayloadTooLargeException)<br>ST-SEC01-024-BE-04 (ModelIntegrityService) - story 024 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-008-BE-01 | - | - | `backend/apps/recognition_api/schemas/common/image_payload_schema.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-008-BE-02 | AC-SEC01-008-01 | TC-SEC01-008-S01 | `backend/libs/ml_runtime/services/image_check_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-008-BE-03 | - | - | `backend/libs/common/errors/payload_too_large_exception.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-008-BE-04 | AC-SEC01-008-01 | TC-SEC01-008-S01 | `backend/tests/data/images/make_upload_test_set.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-008-BE-05 | - | - | `backend/libs/ml_runtime/__init__.py` | EPIC-SEC-01 LLD 6.2 |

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
| 1 | LLD point 16: New reason codes `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE`, `CONFLICT`, `INTERNAL_ERROR` | {blue}Add to Annex D.5 in the next HLD version{/blue} | Open |
| 2 | LLD point 17: Image over 1280 px: refuse or shrink | {blue}`ImageCheckService` refuses over 12 MB and over the pixel cap; shrinking to 1280 px belongs to the enrolment and recognition epics{/blue} | Open |
| 3 | LLD point 21: Proof-of-concept image check not in this repository | {blue}Port it from the proof of concept into `ImageCheckService`; the owner of the proof of concept gives the code{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
