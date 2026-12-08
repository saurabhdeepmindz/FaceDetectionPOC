# Sub-tasks US-TEN03-002 Tenant Admin replaces an employee's photo (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-002 Tenant Admin replaces an employee's photo (server) (BE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.2); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 5 |
| Criteria | 5 (2 functional, 3 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-002-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-002-A1 | AC-TEN-10-11 | {blue}Given an enrolled employee, when the admin replaces the photo and the new photo passes the check, then the earlier face record is superseded (no longer used for recognition), the new one is used, and the change is written to the audit log.{/blue} | TC-TEN03-002-J01, TC-TEN03-002-P01 | ST-TEN03-002-BE-04, ST-TEN03-002-BE-01 |
| TEN03-002-A2 | AC-TEN-10-10 | Given the replacement, when the new face record has been made or the photo refused, then the photo is not kept anywhere; only the face template and quality figures are kept. | TC-TEN03-002-J02, TC-TEN03-002-P02 | ST-TEN03-002-BE-04, ST-TEN03-002-BE-03 |
| TEN03-002-A3 | AC-SEC-TEN-10-01 | Given a Viewer (20002), or any role without the right, when they call photo replacement directly on the API, then the server refuses with the standard error, creates nothing and writes a security-log entry. | TC-TEN03-002-S01 | ST-TEN03-002-BE-01 |
| TEN03-002-A4 | AC-SEC-TEN-10-02 | Given a signed-in user of tenant A, when they send an employee identifier of tenant B to replace a photo, then nothing of tenant B is created, changed or returned. | TC-TEN03-002-S02 | ST-TEN03-002-BE-04 |
| TEN03-002-A5 | AC-SEC-TEN-10-11 | Given a photo replacement or a refusal, when it happens, then an entry with who, what, when and result is written to the audit log without the picture. | TC-TEN03-002-S03 | ST-TEN03-002-BE-04 |

Test files. J: ST-TEN03-002-BE-05 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten03_002.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten03_002.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse RolePermissionPolicy.is_allowed | EPIC-SEC-01 | ST-TEN03-001-BE-09; call it, do not rebuild it | Fake in the unit tests |
| Reuse Idempotency helper IdempotencyService.run_once (Idempotency-Key header, repeat gives the first result) | EPIC-SEC-01 | Single, replace, bulk start; call it, do not rebuild it | Fake in the unit tests |
| Reuse AuditService.record | EPIC-SEC-01 | Single, replace, bulk start and end; call it, do not rebuild it | Fake in the unit tests |
| Quality and live-person gate, template | EPIC-API-01, EPIC-API-03 | INTERNAL-CONFIRMED (shared interface TBD-Future); used in 6.1, 6.2, 6.4; reached by QualityGatePort.assess; adapter wraps EnrollmentPipelineService | FakeQualityGate (tests) with fixed outcomes by file name |
| ST-TEN03-001-BE-13 | this epic | ST-TEN03-002-BE-01 extends the same file | Create the file; the other story adds its part |
| ST-TEN03-001-BE-18 | this epic | ST-TEN03-002-BE-04 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-002-BE-05 | all: J01, P01, J02, P02, S01, S02, S03 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-002-BE-02 | none of its own | ReplacePhotoRequest: validate_photo_base64, forbid unknown fields |
| 3 | ST-TEN03-002-BE-03 | J02, P02 | ReplacePhotoResponse: employee_id, quality, tier |
| 4 | ST-TEN03-002-BE-04 | J01, P01, J02, P02, S02, S03 | EnrollmentService: replace_photo |
| 5 | ST-TEN03-002-BE-01 | J01, P01, S01 | photo_upload_router: replace_photo (POST /admin/v1/employees/{employee_id}/photos) |

## 5. The sub-tasks

### ST-TEN03-002-BE-01 photo_upload_router: replace_photo (POST /admin/v1/employees/{employee_id}/photo

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/photo_upload_router.py` (Extend) (the file is created first by ST-TEN03-001-BE-13) |
| Classes and methods | photo_upload_router: replace_photo (POST /admin/v1/employees/{employee_id}/photos) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: photo_upload_router: replace_photo (POST /admin/v1/employees/{employee_id}/photos).<br>Steps, in order:<br>1. Guard, size, rate, idempotency, photo checks: as 6.1 steps 1 to 5; employee_id in the path is validated before any lookup (RolePermissionPolicy.is_allowed; IdempotencyService.run_once; PhotoValidationService.check_photo).<br>Call the platform class; do not rebuild it: Reuse RolePermissionPolicy (EPIC-SEC-01). |
| Depends on | ST-TEN03-002-BE-05 (tests first); ST-TEN03-002-BE-02; ST-TEN03-002-BE-03; ST-TEN03-002-BE-04; ST-TEN03-001-BE-13 (same file, built first); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01) |
| Test first | TC-TEN03-002-J01, TC-TEN03-002-P01, TC-TEN03-002-S01. Written first in ST-TEN03-002-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| OWASP | A01 · AC-SEC-TEN-10-01 · Same refusal for the replace route |
| Done when | tests J01, P01 pass; the security test S01 of AC-SEC-TEN-10-01 passes, and `@owasp A01 AC-SEC-TEN-10-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 403: S01; 404: S02; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Identifiers in the path: `employee_id` has one stated format and the shared pipe refuses anything else before a lookup; the route is added to the hostile-input sweep and the company-scope manifest<br>Not applicable: rollback test, date rule, credential question, late call. |

### ST-TEN03-002-BE-02 ReplacePhotoRequest: validate_photo_base64, forbid unknown fields

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/replace_photo_request_schema.py` (New) |
| Classes and methods | ReplacePhotoRequest: validate_photo_base64, forbid unknown fields |
| What to do | Write the request or response model: ReplacePhotoRequest: validate_photo_base64, forbid unknown fields. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.2 class row says. |
| Depends on | ST-TEN03-002-BE-05 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-002-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-002-BE-03 ReplacePhotoResponse: employee_id, quality, tier

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/replace_photo_response_schema.py` (New) |
| Classes and methods | ReplacePhotoResponse: employee_id, quality, tier |
| What to do | Write the request or response model: ReplacePhotoResponse: employee_id, quality, tier. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.2 class row says. |
| Depends on | ST-TEN03-002-BE-05 (tests first) |
| Test first | TC-TEN03-002-J02, TC-TEN03-002-P02. Written first in ST-TEN03-002-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 |
| Done when | tests J02, P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-002-BE-04 EnrollmentService: replace_photo

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/enrollment_service.py` (Extend) (the file is created first by ST-TEN03-001-BE-18) |
| Classes and methods | EnrollmentService: replace_photo |
| What to do | Write the service: EnrollmentService: replace_photo. Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard, size, rate, idempotency, photo checks: as 6.1 steps 1 to 5; employee_id in the path is validated before any lookup (RolePermissionPolicy.is_allowed; IdempotencyService.run_once; PhotoValidationService.check_photo).<br>2. Read the employee inside the tenant scope; absent or of another tenant gives the same NOT_FOUND (EmployeeRepository.get).<br>3. Run the gate in memory (QualityGatePort.assess).<br>4. One unit of work: mark the old record not current, add the new current record, write the audit entry (photo_replaced) (FaceTemplateRepository.supersede_current; FaceTemplateRepository.add_current; AuditService.record).<br>5. Reply quality and tier; drop the photo (ReplacePhotoResponse). |
| Depends on | ST-TEN03-002-BE-05 (tests first); ST-TEN03-001-BE-18 (same file, built first); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Port QualityGatePort (EPIC-API-01, EPIC-API-03); stand-in: FakeQualityGate (tests) with fixed outcomes by file name |
| Test first | TC-TEN03-002-J01, TC-TEN03-002-P01, TC-TEN03-002-J02, TC-TEN03-002-P02, TC-TEN03-002-S02, TC-TEN03-002-S03. Written first in ST-TEN03-002-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| OWASP | A01 · AC-SEC-TEN-10-02 · Given a signed-in user of tenant A, when they send an employee identifier of tenant B to replace a photo, then nothing of tenant B is created, changed or returned. The control class is built in ST-TEN03-001-BE-18, ST-TEN03-003-BE-11; this card keeps it true on this story's route or screen.<br>A09 · AC-SEC-TEN-10-11 · Given a photo replacement or a refusal, when it happens, then an entry with who, what, when and result is written to the audit log without the picture. The control class is built in ST-TEN03-001-BE-18, ST-TEN03-003-BE-08; this card keeps it true on this story's route or screen. |
| Done when | tests J01, P01, J02, P02 pass; the security test S02, S03 of AC-SEC-TEN-10-02, AC-SEC-TEN-10-11 passes, and `@owasp A01 AC-SEC-TEN-10-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (the rollback case named in ST-TEN03-002-BE-05)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-002-BE-05 EnrollmentReplaceTests: earlier record stays current on refusal; rollback (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/test_enrollment_replace.py` (New) |
| Classes and methods | EnrollmentReplaceTests: earlier record stays current on refusal; rollback (J) |
| What to do | Write the tests of the story from the criteria in section 2: EnrollmentReplaceTests: earlier record stays current on refusal; rollback (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten03_002.py` and the S file `backend/tests/security/test_us_ten03_002.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, S01, S02, S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-002-BE-01 | TEN03-002-A1, TEN03-002-A3 | J01, P01, S01 | backend/apps/admin_api/routers/employees/photo_upload_router.py | 6.2 |
| ST-TEN03-002-BE-02 | - | - | backend/apps/admin_api/schemas/employees/replace_photo_request_schema.py | 6.2 |
| ST-TEN03-002-BE-03 | TEN03-002-A2 | J02, P02 | backend/apps/admin_api/schemas/employees/replace_photo_response_schema.py | 6.2 |
| ST-TEN03-002-BE-04 | TEN03-002-A1, TEN03-002-A2, TEN03-002-A4, TEN03-002-A5 | J01, P01, J02, P02, S02, S03 | backend/libs/employees/services/enrollment_service.py | 6.2 |
| ST-TEN03-002-BE-05 | - | - | backend/libs/employees/services/test_enrollment_replace.py | 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-01 | Replace a photo has no screen control | {blue}Add a Replace photo action to Employee List and draw it{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
