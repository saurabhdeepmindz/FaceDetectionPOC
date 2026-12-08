# Sub-tasks US-API07-006: Enrolment photos are handled the same way and checked by content

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-006. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-006 Enrolment photos are handled the same way and checked by content (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.6), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 5 |
| Criteria | 2 (1 functional, 1 security) |
| Register decisions applied | DR-01, DR-14, DR-17 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-006-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-006-01 | AC-API-07-09 | Enrolment photos the same way | Given an enrolment (one photo, a burst, or a console upload from EPIC-TEN-03), when it completes, then only the template, the quality figures and the employee's id and name are kept; the photos are discarded. | TC-API07-006-J01 and TC-API07-006-P01 | `test_enrol_image_content.py` `TestEnrolImageContent` (006-BE-05) and `test_enrol_memory_only.py` `TestEnrolMemoryOnly` (006-BE-04) | ST-API07-006-BE-01, ST-API07-006-BE-02, ST-API07-006-BE-03 |
| AC-API07-006-02 | AC-SEC-API-07-11 | Image content is checked, not the name | Given a file that is not a readable JPEG, PNG or WebP, is too large or is damaged, when it is sent, then it is refused with `INVALID_IMAGE` or the size error and nothing is stored. | TC-API07-006-S01 | `test_enrol_image_content.py` `TestEnrolImageContent` (006-BE-05) | ST-API07-006-BE-05 |

The test-pack card of the story is **ST-API07-006-BE-04** (`backend/tests/api/test_enrol_memory_only.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `EnrollmentService` | EPIC-API-01 | 006-BE-02 | Fakes in `*_fakes.py` (LLD 8.1) |
| `ImageCheck` | EPIC-SEC-01 | 006-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `UnitOfWorkService` | EPIC-SEC-01 | 006-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-006-BE-04 | J01, P01, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-006-BE-05 | S01 | The test file itself (see Test first). |
| 3 | ST-API07-006-BE-02 | J01, P01 | `photo_staging_port.py` (PhotoStagingPort, EnrollmentService) |
| 4 | ST-API07-006-BE-03 | J01, P01 | `photo_staging_fakes.py` (InMemoryPhotoStaging, PIPELINE_STAND_INS=true) |
| 5 | ST-API07-006-BE-01 | J01, P01 | `enrollment_service.py` (EnrollmentService, ImageCheck.verify_content) |

## 5. The sub-tasks

### ST-API07-006-BE-01 EnrollmentService (enrollment_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/enrollment_service.py` - Extend (file is created by EPIC-API-01 US-API01-001; this epic adds only the two guard calls) |
| Classes and methods | `EnrollmentService`: `enrol_from_photos`. Calls `ImageCheck.verify_content`, then works inside `PhotoBufferService.hold`; stores template, quality figures, id and name only |
| What to do | 1. Open `backend/libs/employees/services/enrollment_service.py` (file is created by EPIC-API-01 US-API01-001; this epic adds only the two guard calls).<br>2. Write: `EnrollmentService`: `enrol_from_photos`.<br>3. Rule from the LLD: Calls `ImageCheck.verify_content`, then works inside `PhotoBufferService.hold`; stores template, quality figures, id and name only.<br>4. Follow these method steps (LLD steps table of `EnrollmentService.enrol_from_photos (guard calls added here)`):<br>&nbsp;&nbsp;1. Check each photo by content, not by file name or declared type (control A03). Uses: ImageCheck.verify_content.<br>&nbsp;&nbsp;2. Open `PhotoBufferService.hold` around decode and embed (control A02). Uses: ImageDecoderService.decode_in_memory.<br>&nbsp;&nbsp;3. Store template (with model version), quality figures, id and name; roll back on failure. Uses: FaceTemplateRepository.add_versioned, UnitOfWorkService.<br>&nbsp;&nbsp;4. Bulk job: a photo that must wait goes through `BulkPhotoHoldPort` and is purged when taken or after its short life. Uses: BulkPhotoHoldPort (stand-in: in-request).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-006-BE-04 (the story's tests are written first); ST-API07-005-BE-01; ST-API07-005-BE-02; Reuse UnitOfWorkService (EPIC-SEC-01); Reuse ImageCheck (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-006-BE-04 (`backend/tests/api/test_enrol_memory_only.py`): TC-API07-006-J01, TC-API07-006-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / steps table of `EnrollmentService.enrol_from_photos (guard calls added here)` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: make the second write fail and show the first is undone (`test_rollback_on_each_failing_step` or the case of the LLD for this card). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-006-BE-02 PhotoStagingPort (photo_staging_port.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/ports/photo_staging_port.py` - Reuse (owned by EPIC-TEN-03; no new file here) |
| Classes and methods | `PhotoStagingPort`: `put`, `take`, `delete`. Owned by EPIC-TEN-03. This card wires the bulk path of `EnrollmentService` to the port: an encrypted slot with a time limit; the image never touches disk (FR-028) |
| What to do | 1. Use `backend/libs/employees/ports/photo_staging_port.py` (owned by EPIC-TEN-03; no new file here).<br>2. Write: `PhotoStagingPort`: `put`, `take`, `delete`.<br>3. Rule from the LLD: Owned by EPIC-TEN-03. This card wires the bulk path of `EnrollmentService` to the port: an encrypted slot with a time limit; the image never touches disk (FR-028).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-006-BE-04 (the story's tests are written first); ST-API07-006-BE-01; Reuse EnrollmentService (EPIC-API-01); Reuse PhotoStagingPort (EPIC-TEN-03) |
| Test first | Write first, from ST-API07-006-BE-04 (`backend/tests/api/test_enrol_memory_only.py`): TC-API07-006-J01, TC-API07-006-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-14, DR-01: LLD says new `backend/libs/queues/ports/bulk_photo_hold_port.py` (`BulkPhotoHoldPort`: hold, take, purge); DR-14 gives the encrypted Redis slot behind `PhotoStagingPort` |

### ST-API07-006-BE-03 InMemoryPhotoStaging (photo_staging_fakes.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/ports/photo_staging_fakes.py` - New (only if EPIC-TEN-03 has not published a stand-in) |
| Classes and methods | `InMemoryPhotoStaging`: `put`, `take`, `delete`. Test stand-in: process inside the upload request, nothing is held. Use the stand-in of EPIC-TEN-03 if it has one; stand-ins are bound only when `PIPELINE_STAND_INS=true` and refused by the production profile (DR-17) |
| What to do | 1. Create `backend/libs/employees/ports/photo_staging_fakes.py` (only if EPIC-TEN-03 has not published a stand-in).<br>2. Write: `InMemoryPhotoStaging`: `put`, `take`, `delete`.<br>3. Rule from the LLD: Test stand-in: process inside the upload request, nothing is held. Use the stand-in of EPIC-TEN-03 if it has one; stand-ins are bound only when `PIPELINE_STAND_INS=true` and refused by the production profile (DR-17).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-006-BE-04 (the story's tests are written first); Reuse PhotoStagingPort (EPIC-TEN-03) |
| Test first | Write first, from ST-API07-006-BE-04 (`backend/tests/api/test_enrol_memory_only.py`): TC-API07-006-J01, TC-API07-006-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-14, DR-17: LLD says `backend/libs/queues/ports/bulk_photo_hold_fakes.py` (`InMemoryBulkPhotoHold`); DR-14 renames the port to `PhotoStagingPort` |

### ST-API07-006-BE-04 Tests TestEnrolMemoryOnly

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_enrol_memory_only.py` - New |
| Classes and methods | `TestEnrolMemoryOnly`: `test_single_burst_and_console_upload_keep_template_only` |
| What to do | 1. Create `backend/tests/api/test_enrol_memory_only.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_single_burst_and_console_upload_keep_template_only`: single burst and console upload keep template only.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-006-J01, TC-API07-006-P01, TC-API07-006-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-006-BE-05 Tests TestEnrolImageContent

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_enrol_image_content.py` - New |
| Classes and methods | `TestEnrolImageContent`: `test_not_jpeg_png_webp_refused`, `test_oversize_and_damaged_refused_nothing_stored` |
| What to do | 1. Create `backend/tests/security/test_enrol_image_content.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_not_jpeg_png_webp_refused`: not jpeg png webp refused.<br>3. Write `test_oversize_and_damaged_refused_nothing_stored`: oversize and damaged refused nothing stored.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-006-BE-04 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-006-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| OWASP | A03 · AC-SEC-API-07-11 · Image is checked by content (JPEG, PNG, WebP), size and readability, not by name |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API07-006-S01) of `AC-SEC-API-07-11` passes, and `@owasp A03 AC-SEC-API-07-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-006-BE-01 | AC-API07-006-01 | J01, P01 | `backend/libs/employees/services/enrollment_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.6 |
| ST-API07-006-BE-02 | AC-API07-006-01 | J01, P01 | `backend/libs/employees/ports/photo_staging_port.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.6 |
| ST-API07-006-BE-03 | AC-API07-006-01 | J01, P01 | `backend/libs/employees/ports/photo_staging_fakes.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.6 |
| ST-API07-006-BE-04 | AC-API07-006-01, AC-API07-006-02 | J01, P01, S01 | `backend/tests/api/test_enrol_memory_only.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.6 |
| ST-API07-006-BE-05 | AC-API07-006-02 | S01 | `backend/tests/security/test_enrol_image_content.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-006-BE-04, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-006-01 | TBD-API07-B10: how bulk photos wait for the worker (Appendix B B-10) | Stand-in: `InMemoryBulkPhotoHold`: process inside the upload request. Resolved when: ABC and HLD G.1-04 answered. | Open |
| OP-006-02 | ST-API07-006-BE-02: LLD says new `backend/libs/queues/ports/bulk_photo_hold_port.py` (`BulkPhotoHoldPort`: hold, take, purge); DR-14 gives the encrypted Redis slot behind `PhotoStagingPort`. | {blue}Write the register value (DR-14); LLD v0.2 folds it in.{/blue} | Open |
| OP-006-03 | ST-API07-006-BE-02: LLD says new `backend/libs/queues/ports/bulk_photo_hold_port.py` (`BulkPhotoHoldPort`: hold, take, purge); DR-14 gives the encrypted Redis slot behind `PhotoStagingPort`. | {blue}Write the register value (DR-01); LLD v0.2 folds it in.{/blue} | Open |
| OP-006-04 | ST-API07-006-BE-03: LLD says `backend/libs/queues/ports/bulk_photo_hold_fakes.py` (`InMemoryBulkPhotoHold`); DR-14 renames the port to `PhotoStagingPort`. | {blue}Write the register value (DR-14); LLD v0.2 folds it in.{/blue} | Open |
| OP-006-05 | ST-API07-006-BE-03: LLD says `backend/libs/queues/ports/bulk_photo_hold_fakes.py` (`InMemoryBulkPhotoHold`); DR-14 renames the port to `PhotoStagingPort`. | {blue}Write the register value (DR-17); LLD v0.2 folds it in.{/blue} | Open |
| OP-006-06 | ST-API07-006-BE-01: the LLD uses `ImageCheck.verify_content`. | EPIC-SEC-01 LLD names `ImageCheckService.check(data, declared_name)`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
