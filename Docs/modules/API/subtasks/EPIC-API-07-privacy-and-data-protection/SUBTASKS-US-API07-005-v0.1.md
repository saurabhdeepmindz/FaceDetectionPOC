# Sub-tasks US-API07-005: Photos of checks are decoded, scored and discarded in memory

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-005. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-005 Photos of checks are decoded, scored and discarded in memory (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.5), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 7 |
| Criteria | 5 (2 functional, 3 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-005-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-005-01 | AC-API-07-07 | Check photos are not kept | Given a verify, identify, live-person or inspect-frame call with photos, when the call has ended, then no image file exists on disk and no image content is in the database, cache, queue or any log. | TC-API07-005-J01 and TC-API07-005-P01 | `test_image_decoder_service.py` `TestImageDecoderService` (005-BE-04) and `test_no_image_on_disk.py` `TestNoImageOnDisk` (005-BE-07) | ST-API07-005-BE-01, ST-API07-005-BE-02, ST-API07-005-BE-03 |
| AC-API07-005-02 | AC-API-07-08 | Refused or failed calls keep nothing | Given a call refused for quality (`NO_FACE`, `TOO_BLURRY`), for a spoof, or one that fails with an error or timeout, when it ends, then no copy of the photo remains. | TC-API07-005-J02 and TC-API07-005-P02 | `test_image_decoder_service.py` `TestImageDecoderService` (005-BE-04) and `test_no_image_on_disk.py` `TestNoImageOnDisk` (005-BE-07) | ST-API07-005-BE-01, ST-API07-005-BE-02 |
| AC-API07-005-03 | AC-SEC-API-07-12 | No image path in the product | Given the code and a test run under full load, when the file system and the stores are watched, then no image bytes are written anywhere (a test proves that no image path exists). | TC-API07-005-S01 | `test_no_image_on_disk.py` `TestNoImageOnDisk` (005-BE-07) | ST-API07-005-BE-01 |
| AC-API07-005-04 | AC-SEC-API-07-13 | No image or template in any log or error | Given any request, error or log line, when it is read, then it holds no image, template, key, password, code or token; the log scan of the pipeline finds none. | TC-API07-005-S02 | `test_no_image_on_disk.py` `TestNoImageOnDisk` (005-BE-07) | ST-API07-005-BE-07 |
| AC-API07-005-05 | AC-SEC-API-07-14 | {blue}Photos are not an outside call | Given a photo, when it is processed, then it is not sent to any outside system; the models run inside the service. | TC-API07-005-S03 | `test_no_image_on_disk.py` `TestNoImageOnDisk` (005-BE-07) | ST-API07-005-BE-07 |

The test-pack card of the story is **ST-API07-005-BE-07** (`backend/tests/security/test_no_image_on_disk.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `ImageCheck` | EPIC-SEC-01 | 005-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `LogMaskingService` | EPIC-SEC-01 | 005-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-005-BE-07 | J01, J02, P01, P02, S01, S02, S03 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-005-BE-04 | J01, J02 | The test file itself (see Test first). |
| 3 | ST-API07-005-BE-05 | S01, S02, S03 | The test file itself (see Test first). |
| 4 | ST-API07-005-BE-06 | S01, S02, S03 | The test file itself (see Test first). |
| 5 | ST-API07-005-BE-03 | J01, P01 | `image_decoder_port.py` (ImageDecoderPort) |
| 6 | ST-API07-005-BE-01 | J01, P01, J02, P02, S01 | `image_decoder_service.py` (ImageDecoderService) |
| 7 | ST-API07-005-BE-02 | J01, P01, J02, P02 | `photo_buffer_service.py` (PhotoBufferService) |

## 5. The sub-tasks

### ST-API07-005-BE-01 ImageDecoderService (image_decoder_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/services/image_decoder_service.py` - New (skeleton: `libs/ml_runtime/__init__.py` only) |
| Classes and methods | `ImageDecoderService`: `decode_in_memory`. Runs inside the bounded pool (EPIC-API-09 story 002); `cv2` only here (rule B16); no file path is accepted |
| What to do | 1. Create `backend/libs/ml_runtime/services/image_decoder_service.py` (skeleton: `libs/ml_runtime/__init__.py` only).<br>2. Write: `ImageDecoderService`: `decode_in_memory`.<br>3. Rule from the LLD: Runs inside the bounded pool (EPIC-API-09 story 002); `cv2` only here (rule B16); no file path is accepted.<br>4. Follow these method steps (LLD steps table of `ImageDecoderService.decode_in_memory`):<br>&nbsp;&nbsp;1. Take the bytes inside `PhotoBufferService.hold` (the holder owns the only reference). Uses: PhotoBufferService.hold.<br>&nbsp;&nbsp;2. Check content, size and readability before decode (control A03). Uses: ImageCheck.verify_content (EPIC-SEC-01).<br>&nbsp;&nbsp;3. Decode to an array in memory; downscale rule is EPIC-API-09; no temp file, no cache, no queue. Uses: cv2 behind the port (rule B16).<br>&nbsp;&nbsp;4. Return the array to the caller; on any exit the holder zeroes the bytes (control A02). Uses: PhotoBufferService.hold.<br>&nbsp;&nbsp;5. Log only the request id and the result code; the log filter removes any image or template field (control A09). Uses: LogMaskingService.filter (EPIC-SEC-01).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-005-BE-07 (the story's tests are written first); ST-API07-005-BE-02; Reuse LogMaskingService (EPIC-SEC-01); Reuse ImageCheck (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-005-BE-07 (`backend/tests/security/test_no_image_on_disk.py`): TC-API07-005-J01, TC-API07-005-P01, TC-API07-005-J02, TC-API07-005-P02, TC-API07-005-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / steps table of `ImageDecoderService.decode_in_memory` |
| OWASP | A02 · AC-SEC-API-07-12 · The decoder keeps no image on disk; the buffer is cleared on every exit |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API07-005-S01) of `AC-SEC-API-07-12` passes, and `@owasp A02 AC-SEC-API-07-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-005-BE-02 PhotoBufferService (photo_buffer_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/photo_buffer_service.py` - New |
| Classes and methods | `PhotoBufferService`: `hold`. Context manager: clears the bytes and drops references on success, refusal, error and time-out |
| What to do | 1. Create `backend/libs/ml_runtime/services/photo_buffer_service.py`.<br>2. Write: `PhotoBufferService`: `hold`.<br>3. Rule from the LLD: Context manager: clears the bytes and drops references on success, refusal, error and time-out.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-005-BE-07 (the story's tests are written first) |
| Test first | Write first, from ST-API07-005-BE-07 (`backend/tests/security/test_no_image_on_disk.py`): TC-API07-005-J01, TC-API07-005-P01, TC-API07-005-J02, TC-API07-005-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-005-BE-03 ImageDecoderPort (image_decoder_port.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/image_decoder_port.py` - New |
| Classes and methods | `ImageDecoderPort`: `decode_in_memory`. Callers (EPIC-API-02, 03, 04) use the port; tests use a fake |
| What to do | 1. Create `backend/libs/ml_runtime/ports/image_decoder_port.py`.<br>2. Write: `ImageDecoderPort`: `decode_in_memory`.<br>3. Rule from the LLD: Callers (EPIC-API-02, 03, 04) use the port; tests use a fake.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-005-BE-07 (the story's tests are written first) |
| Test first | Write first, from ST-API07-005-BE-07 (`backend/tests/security/test_no_image_on_disk.py`): TC-API07-005-J01, TC-API07-005-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-005-BE-04 Tests TestImageDecoderService

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/test_image_decoder_service.py` - New |
| Classes and methods | `TestImageDecoderService`: `test_buffer_cleared_on_error_and_timeout`, `test_no_file_api_used` |
| What to do | 1. Create `backend/libs/ml_runtime/services/test_image_decoder_service.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_buffer_cleared_on_error_and_timeout`: buffer cleared on error and timeout.<br>3. Write `test_no_file_api_used`: no file api used.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-005-BE-07 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-005-J01, TC-API07-005-J02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-005-BE-05 Tests in filesystem_watch_util.py

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/filesystem_watch_util.py` - New |
| Classes and methods | `FileSystemWatch`: `start`, `changes`. Records any new file or changed size under the temp, working and swap folders during a run |
| What to do | 1. Create `backend/tests/security/filesystem_watch_util.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write: `FileSystemWatch`: `start`, `changes`.<br>3. LLD note: Records any new file or changed size under the temp, working and swap folders during a run.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-005-BE-07 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-005-S01, TC-API07-005-S02, TC-API07-005-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-005-BE-06 Tests in network_block_util.py

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/network_block_util.py` - New |
| Classes and methods | `NetworkBlock`: `deny_outbound`, `attempts`. Fails the test when the process opens a socket to an outside address |
| What to do | 1. Create `backend/tests/security/network_block_util.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write: `NetworkBlock`: `deny_outbound`, `attempts`.<br>3. LLD note: Fails the test when the process opens a socket to an outside address.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-005-BE-07 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-005-S01, TC-API07-005-S02, TC-API07-005-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-005-BE-07 Tests TestNoImageOnDisk

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_no_image_on_disk.py` - New |
| Classes and methods | `TestNoImageOnDisk`: `test_verify_identify_liveness_inspect_leave_nothing`, `test_refused_and_failed_calls_leave_nothing`, `test_inspect_frame_logs_nothing`; `TestLogScan`: `test_pipeline_log_scan_finds_no_image_template_key`; `TestNoOutsideCall`: `test_photo_makes_no_outbound_call` |
| What to do | 1. Create `backend/tests/security/test_no_image_on_disk.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_verify_identify_liveness_inspect_leave_nothing`: verify identify liveness inspect leave nothing.<br>3. Write `test_refused_and_failed_calls_leave_nothing`: refused and failed calls leave nothing.<br>4. Write `test_inspect_frame_logs_nothing`: inspect frame logs nothing.<br>5. Write `test_pipeline_log_scan_finds_no_image_template_key`: pipeline log scan finds no image template key.<br>6. Write `test_photo_makes_no_outbound_call`: photo makes no outbound call.<br>7. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, P01, P02, S01, S02, S03) as a placeholder, so each other card starts from it.<br>8. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-005-J01, TC-API07-005-J02, TC-API07-005-P01, TC-API07-005-P02, TC-API07-005-S01, TC-API07-005-S02, TC-API07-005-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-13 · No image, template, key, password, code or token in a log or error; A09 · AC-SEC-API-07-13 · The log scan of the pipeline finds no image, template or key; A10 · AC-SEC-API-07-14 · {blue}A photo is never sent to an outside system; the models run inside the service{/blue} |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API07-005-S02) of `AC-SEC-API-07-13` passes, and `@owasp A02 AC-SEC-API-07-13` is in the class block of the pseudo-code; the security test `S02` (TC-API07-005-S02) of `AC-SEC-API-07-13` passes, and `@owasp A09 AC-SEC-API-07-13` is in the class block of the pseudo-code; the security test `S03` (TC-API07-005-S03) of `AC-SEC-API-07-14` passes, and `@owasp A10 AC-SEC-API-07-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-005-BE-01 | AC-API07-005-01, AC-API07-005-02, AC-API07-005-03 | J01, P01, J02, P02, S01 | `backend/libs/ml_runtime/services/image_decoder_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |
| ST-API07-005-BE-02 | AC-API07-005-01, AC-API07-005-02 | J01, P01, J02, P02 | `backend/libs/ml_runtime/services/photo_buffer_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |
| ST-API07-005-BE-03 | AC-API07-005-01 | J01, P01 | `backend/libs/ml_runtime/ports/image_decoder_port.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |
| ST-API07-005-BE-04 | AC-API07-005-01, AC-API07-005-02 | J01, J02 | `backend/libs/ml_runtime/services/test_image_decoder_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |
| ST-API07-005-BE-05 | AC-API07-005-03, AC-API07-005-04, AC-API07-005-05 | S01, S02, S03 | `backend/tests/security/filesystem_watch_util.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |
| ST-API07-005-BE-06 | AC-API07-005-03, AC-API07-005-04, AC-API07-005-05 | S01, S02, S03 | `backend/tests/security/network_block_util.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |
| ST-API07-005-BE-07 | AC-API07-005-04, AC-API07-005-05 | J01, J02, P01, P02, S01, S02, S03 | `backend/tests/security/test_no_image_on_disk.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-005-BE-07, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-005-01 | TBD-API07-B11: test method for 'not written to disk' (Appendix B B-11) | Stand-in: File-system watch during the load run plus code review of the image path. Resolved when: Test method accepted. | Open |
| OP-005-02 | ST-API07-005-BE-01: the LLD uses `ImageCheck.verify_content`. | EPIC-SEC-01 LLD names `ImageCheckService.check(data, declared_name)`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
