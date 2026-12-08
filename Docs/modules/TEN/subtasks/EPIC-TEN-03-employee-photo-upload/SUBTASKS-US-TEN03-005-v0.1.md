# Sub-tasks US-TEN03-005 Tenant Admin enrols one employee with a photo (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-005 Tenant Admin enrols one employee with a photo (FE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.0, 6.5); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 11 |
| Criteria | 8 (5 functional, 3 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-005-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-005-A1 | AC-TEN-10-01 | Given a Tenant Admin opens Employee Photo Upload, when the page loads, then the tabs 'One employee' and 'Many employees' are offered, and the One employee tab asks for Employee ID, Name and Group (all required) and a photo. | TC-TEN03-005-J01, TC-TEN03-005-E01 | ST-TEN03-005-FE-05, ST-TEN03-005-FE-01 |
| TEN03-005-A2 | AC-TEN-10-02 | Given valid employee ID, name, group and a photo that passes the check, when the admin chooses Enrol employee, then a confirmation is shown and the employee appears in Employee List. | TC-TEN03-005-J02, TC-TEN03-005-E02 | ST-TEN03-005-FE-05, ST-TEN03-005-FE-08 |
| TEN03-005-A3 | AC-TEN-10-03 | Given a single photo that is refused by the quality or live-person check, when the admin enrols it, then the page shows the reason code and a hint (for example move the camera closer) and no employee is created. | TC-TEN03-005-J03, TC-TEN03-005-E03 | ST-TEN03-005-FE-05, ST-TEN03-005-FE-08 |
| TEN03-005-A4 | AC-TEN-10-04 | Given a file that is not a JPEG or PNG picture, when it is dropped, then the page refuses it with a clear message and nothing is sent. | TC-TEN03-005-J04, TC-TEN03-005-E04 | ST-TEN03-005-FE-05, ST-TEN03-005-FE-08 |
| TEN03-005-A5 | AC-TEN-10-12 | {blue}Given an employee ID that already exists in the group, when the admin enrols it, then the page says so and does not create a second employee.{/blue} | TC-TEN03-005-J05, TC-TEN03-005-E05 | ST-TEN03-005-FE-05, ST-TEN03-005-FE-08 |
| TEN03-005-A6 | AC-SEC-TEN-10-03 | Given an expired session, when the admin chooses Enrol employee, then the page takes the user to sign-in and the photo is not sent again without a new sign-in. | TC-TEN03-005-S01 | ST-TEN03-005-FE-08 |
| TEN03-005-A7 | AC-SEC-TEN-10-04 | Given a file that is not a JPEG or PNG, is damaged or is too large, when it is dropped or the server refuses it, then the page shows the reason and the file is not processed. | TC-TEN03-005-S02 | ST-TEN03-005-FE-05 |
| TEN03-005-A8 | AC-SEC-TEN-10-07 | Given Enrol employee is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one employee is created. | TC-TEN03-005-S03 | ST-TEN03-005-FE-08 |

Test files. J: ST-TEN03-005-FE-11 (file named on the card).
E: {blue}`frontend/tests/e2e/employees/us-ten03-005.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/employees/us-ten03-005-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten10-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Group list and group state | EPIC-TEN-04 | INTERNAL-CONFIRMED; used in 6.1, 6.3, 6.5; reached by GroupDirectoryPort (declared by EPIC-TEN-02); useActiveGroups | InMemoryGroupDirectory; fixture list |
| Employee model, face template model, enrolment_jobs | EPIC-API-01 (migration 0004) | INTERNAL-CONFIRMED; used in 6.0, 6.3; reached by Shared model files | This epic creates the model files if absent |
| Foundation cards of this story (slice 6.0): ST-TEN03-005-FE-01, ST-TEN03-005-FE-02 | This story | Shared by the slices of the epic | - |
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN03-01 | EPIC-TEN-03 back-end stories | The screen calls them | Mock service with the contract examples |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-005-FE-11 | all: J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, S01, S02, S03 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-005-FE-09 | none of its own | enrollmentService: enrolEmployee, startBulk, getJob, replacePhoto |
| 3 | ST-TEN03-005-FE-02 | none of its own | ROUTES.tenant.employees.photoUpload = /tenant/employees/photoupload (F18) |
| 4 | ST-TEN03-005-FE-10 | none of its own | newIdempotencyKey; EnrolResult, JobReport types; MAX_PHOTOS = 500, MAX_PICTURE_BYTES = 12 MB |
| 5 | ST-TEN03-005-FE-07 | none of its own | enrollSchema (zod): id, name, group, photo type JPEG or PNG, 12 MB |
| 6 | ST-TEN03-005-FE-08 | J02, E02, J03, E03, J04, E04, J05, E05, S01, S03 | useEnrollEmployee: one idempotency key per attempt, reused on retry |
| 7 | ST-TEN03-005-FE-01 | J01, E01 | Tabs: 'One employee' and 'Many employees' (class tabs of the HF set) |
| 8 | ST-TEN03-005-FE-04 | none of its own | PhotoUploadPage: heading, Tabs, role-aware (US-TEN03-008) |
| 9 | ST-TEN03-005-FE-05 | J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, S02 | SinglePhotoForm: Employee ID*, Name*, Group*, drop area, Enrol employee; states empty, filled, sending, accepted, refused, error |
| 10 | ST-TEN03-005-FE-06 | none of its own | PhotoDropZone: 'Drop a photo here or choose a file'; type and size check (comfort) |
| 11 | ST-TEN03-005-FE-03 | none of its own | page: renders PhotoUploadPage; reads ?job= for the report |

## 5. The sub-tasks

### ST-TEN03-005-FE-01 Tabs: 'One employee' and 'Many employees' (class tabs of the HF set)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Tabs/Tabs.tsx` (New) |
| Classes and methods | Tabs: 'One employee' and 'Many employees' (class tabs of the HF set) |
| What to do | Build the component: Tabs: 'One employee' and 'Many employees' (class tabs of the HF set). Use the ported HF classes of the LLD 6.0 HF table; draw every state of the story.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first); Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN03-005-J01, TC-TEN03-005-E01. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws them with the HF classes of the LLD 6.0 HF table · UX-TEN10-01, UX-TEN10-05. |
| Done when | tests J01, E01 pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-02 ROUTES.tenant.employees.photoUpload = /tenant/employees/photoupload (F18)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | ROUTES.tenant.employees.photoUpload = /tenant/employees/photoupload (F18) |
| What to do | Add the route constant: ROUTES.tenant.employees.photoUpload = /tenant/employees/photoupload (F18).<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws nothing itself; the screen states UX-TEN10-01, UX-TEN10-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-03 page: renders PhotoUploadPage; reads ?job= for the report

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/app/(tenant)/employees/photoupload/page.tsx` (New) |
| Classes and methods | page: renders PhotoUploadPage; reads ?job= for the report |
| What to do | Add the thin page file: page: renders PhotoUploadPage; reads ?job= for the report. It only renders the feature page component.<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first); ST-TEN03-005-FE-01; ST-TEN03-005-FE-04; ST-TEN03-005-FE-05; ST-TEN03-005-FE-06; ST-TEN03-005-FE-08; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws them with the HF classes of the LLD 6.5 HF table · UX-TEN10-01, UX-TEN10-05. |
| Done when | the unit tests that touch this file pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-04 PhotoUploadPage: heading, Tabs, role-aware (US-TEN03-008)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/PhotoUploadPage/PhotoUploadPage.tsx` (New) |
| Classes and methods | PhotoUploadPage: heading, Tabs, role-aware (US-TEN03-008) |
| What to do | Build the component: PhotoUploadPage: heading, Tabs, role-aware (US-TEN03-008). Use the ported HF classes of the LLD 6.5 HF table; draw every state of the story.<br>DR-06: TenantShell and ViewerNote are built by EPIC-TEN-01; stylesheet port, ApiClient and address map by EPIC-LGN-01 (LLD says EPIC-TEN-02).<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first); ST-TEN03-005-FE-08; ST-TEN03-005-FE-07; ST-TEN03-005-FE-10; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws them with the HF classes of the LLD 6.5 HF table · UX-TEN10-01, UX-TEN10-05. |
| Done when | the unit tests that touch this file pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-05 SinglePhotoForm: Employee ID*, Name*, Group*, drop area, Enrol employee; states 

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/SinglePhotoForm/SinglePhotoForm.tsx` (New) |
| Classes and methods | SinglePhotoForm: Employee ID*, Name*, Group*, drop area, Enrol employee; states empty, filled, sending, accepted, refused, error |
| What to do | Build the component: SinglePhotoForm: Employee ID*, Name*, Group*, drop area, Enrol employee; states empty, filled, sending, accepted, refused, error. Use the ported HF classes of the LLD 6.5 HF table; draw every state of the story.<br>Steps, in order:<br>1. Check fields and the photo type and size with `enrollSchema` for comfort; a wrong type is refused on the page and nothing is sent.<br>2. On Enrol make one idempotency key and keep it for a retry; the button is off while the call runs, so a double click sends once (AC-SEC-TEN-10-07).<br>3. 201: show the confirmation and a link to Employee List.<br>4. 422: show reason code and hint; the details stay filled so a new photo can be dropped.<br>5. 409: say the id exists.<br>6. 413 or INVALID_IMAGE: show the reason; the file is not processed.<br>7. 401: go to sign-in; the photo is not sent again without a new sign-in (AC-SEC-TEN-10-03). The photo travels only in the body of the POST; it is never put in the address. |
| Depends on | ST-TEN03-005-FE-11 (tests first); ST-TEN03-005-FE-08; ST-TEN03-005-FE-07; ST-TEN03-005-FE-10; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN03-005-J01, TC-TEN03-005-E01, TC-TEN03-005-J02, TC-TEN03-005-E02, TC-TEN03-005-J03, TC-TEN03-005-E03, TC-TEN03-005-J04, TC-TEN03-005-E04, TC-TEN03-005-J05, TC-TEN03-005-E05, TC-TEN03-005-S02. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Steps paragraph |
| OWASP | A03, A04 · AC-SEC-TEN-10-04 · Given a file that is not a JPEG or PNG, is damaged or is too large, when it is dropped or the server refuses it, then the page shows the reason and the file is not processed. The control class is built in ST-TEN03-001-BE-02, ST-TEN03-001-BE-17; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws them with the HF classes of the LLD 6.5 HF table · UX-TEN10-01, UX-TEN10-05. |
| Done when | tests J01, E01, J02, E02, J03, E03, J04, E04, J05, E05 pass; the security test S02 of AC-SEC-TEN-10-04 passes, and `@owasp A03 AC-SEC-TEN-10-04` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries no password, code or e-mail address (ids, names, files only)<br>Not applicable: branch table, rollback test, date rule, identifiers in the path, late call. |

### ST-TEN03-005-FE-06 PhotoDropZone: 'Drop a photo here or choose a file'; type and size check (comfor

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/PhotoDropZone/PhotoDropZone.tsx` (New) |
| Classes and methods | PhotoDropZone: 'Drop a photo here or choose a file'; type and size check (comfort) |
| What to do | Build the component: PhotoDropZone: 'Drop a photo here or choose a file'; type and size check (comfort). Use the ported HF classes of the LLD 6.5 HF table; draw every state of the story.<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first); ST-TEN03-005-FE-08; ST-TEN03-005-FE-07; ST-TEN03-005-FE-10; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws them with the HF classes of the LLD 6.5 HF table · UX-TEN10-01, UX-TEN10-05. |
| Done when | the unit tests that touch this file pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-07 enrollSchema (zod): id, name, group, photo type JPEG or PNG, 12 MB

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/schemas/enrollSchema.ts` (New) |
| Classes and methods | enrollSchema (zod): id, name, group, photo type JPEG or PNG, 12 MB |
| What to do | Write the form schema: enrollSchema (zod): id, name, group, photo type JPEG or PNG, 12 MB. It is a comfort check; the server repeats every check.<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws nothing itself; the screen states UX-TEN10-01, UX-TEN10-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-08 useEnrollEmployee: one idempotency key per attempt, reused on retry

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/hooks/useEnrollEmployee.ts` (New) |
| Classes and methods | useEnrollEmployee: one idempotency key per attempt, reused on retry |
| What to do | Write the hook: useEnrollEmployee: one idempotency key per attempt, reused on retry.<br>Steps, in order:<br>1. Check fields and the photo type and size with `enrollSchema` for comfort; a wrong type is refused on the page and nothing is sent.<br>2. On Enrol make one idempotency key and keep it for a retry; the button is off while the call runs, so a double click sends once (AC-SEC-TEN-10-07).<br>3. 201: show the confirmation and a link to Employee List.<br>4. 422: show reason code and hint; the details stay filled so a new photo can be dropped.<br>5. 409: say the id exists.<br>6. 413 or INVALID_IMAGE: show the reason; the file is not processed.<br>7. 401: go to sign-in; the photo is not sent again without a new sign-in (AC-SEC-TEN-10-03). The photo travels only in the body of the POST; it is never put in the address. |
| Depends on | ST-TEN03-005-FE-11 (tests first); ST-TEN03-005-FE-10; Reuse ApiClient (EPIC-LGN-01) |
| Test first | TC-TEN03-005-J02, TC-TEN03-005-E02, TC-TEN03-005-J03, TC-TEN03-005-E03, TC-TEN03-005-J04, TC-TEN03-005-E04, TC-TEN03-005-J05, TC-TEN03-005-E05, TC-TEN03-005-S01, TC-TEN03-005-S03. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 Steps paragraph |
| OWASP | A01, A07 · AC-SEC-TEN-10-03 · Given an expired session, when the admin chooses Enrol employee, then the page takes the user to sign-in and the photo is not sent again without a new sign-in. The control class is built in ST-TEN03-001-BE-13, ST-TEN03-004-BE-05; this card keeps it true on this story's route or screen.<br>A04 · AC-SEC-TEN-10-07 · Given Enrol employee is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one employee is created. The control class is built in ST-TEN03-001-BE-13; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws nothing itself; the screen states UX-TEN10-01, UX-TEN10-05 cannot pass without it. |
| Done when | tests J02, E02, J03, E03, J04, E04, J05, E05 pass; the security test S01, S03 of AC-SEC-TEN-10-03, AC-SEC-TEN-10-07 passes, and `@owasp A01 AC-SEC-TEN-10-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S01; 409: J05; 422: J03; 400: J04, S02; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Late call: a reply that arrives after sign-out or after the page is left is dropped (tests S01)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question. |

### ST-TEN03-005-FE-09 enrollmentService: enrolEmployee, startBulk, getJob, replacePhoto

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/services/enrollment.service.ts` (New) |
| Classes and methods | enrollmentService: enrolEmployee, startBulk, getJob, replacePhoto |
| What to do | Write the service: enrollmentService: enrolEmployee, startBulk, getJob, replacePhoto. Keep each method under 30 lines and the class under 250.<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws nothing itself; the screen states UX-TEN10-01, UX-TEN10-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (the rollback case named in ST-TEN03-005-FE-11)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-10 newIdempotencyKey; EnrolResult, JobReport types; MAX_PHOTOS = 500, MAX_PICTURE_B

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/utils/newIdempotencyKey.ts` (New)<br>`types/enrollment.types.ts` (New)<br>`constants/enrollment.constants.ts` (New) |
| Classes and methods | newIdempotencyKey; EnrolResult, JobReport types; MAX_PHOTOS = 500, MAX_PICTURE_BYTES = 12 MB |
| What to do | Write the helper, types and constants: newIdempotencyKey; EnrolResult, JobReport types; MAX_PHOTOS = 500, MAX_PICTURE_BYTES = 12 MB.<br>Behaviour: as the LLD 6.5 class row says. |
| Depends on | ST-TEN03-005-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-005-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card draws nothing itself; the screen states UX-TEN10-01, UX-TEN10-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-005-FE-11 SinglePhotoFormTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/SinglePhotoForm/SinglePhotoForm.test.tsx` (New) |
| Classes and methods | SinglePhotoFormTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: SinglePhotoFormTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the E file `frontend/tests/e2e/employees/us-ten03-005.spec.ts`, the S file `frontend/tests/e2e/employees/us-ten03-005-security.spec.ts` and the UX specs in `frontend/tests/ux/` (suggested names) for section 2 and the UX ids UX-TEN10-01, UX-TEN10-05. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, S01, S02, S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (One employee tab) · This card owns the UX spec: one check per state (UX-TEN10-01, UX-TEN10-05) in `frontend/tests/ux/` (Suggested path). |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-005-FE-01 | TEN03-005-A1 | J01, E01 | frontend/src/components/ui/Tabs/Tabs.tsx (+ index.ts) | 6.0 |
| ST-TEN03-005-FE-02 | - | - | frontend/src/constants/addressMap.ts | 6.0 |
| ST-TEN03-005-FE-03 | - | - | frontend/src/app/(tenant)/employees/photoupload/page.tsx | 6.5 |
| ST-TEN03-005-FE-04 | - | - | frontend/src/features/employees/components/PhotoUploadPage/PhotoUploadPage.tsx (+ index.ts) | 6.5 |
| ST-TEN03-005-FE-05 | TEN03-005-A1, TEN03-005-A2, TEN03-005-A3, TEN03-005-A4, TEN03-005-A5, TEN03-005-A7 | J01, E01, J02, E02, J03, E03, J04, E04, J05, E05, S02 | frontend/src/features/employees/components/SinglePhotoForm/SinglePhotoForm.tsx (+ index.ts) | 6.5 |
| ST-TEN03-005-FE-06 | - | - | frontend/src/features/employees/components/PhotoDropZone/PhotoDropZone.tsx (+ index.ts) | 6.5 |
| ST-TEN03-005-FE-07 | - | - | frontend/src/features/employees/schemas/enrollSchema.ts | 6.5 |
| ST-TEN03-005-FE-08 | TEN03-005-A2, TEN03-005-A3, TEN03-005-A4, TEN03-005-A5, TEN03-005-A6, TEN03-005-A8 | J02, E02, J03, E03, J04, E04, J05, E05, S01, S03 | frontend/src/features/employees/hooks/useEnrollEmployee.ts | 6.5 |
| ST-TEN03-005-FE-09 | - | - | frontend/src/features/employees/services/enrollment.service.ts | 6.5 |
| ST-TEN03-005-FE-10 | - | - | frontend/src/features/employees/utils/newIdempotencyKey.ts and types/enrollment.types.ts and constants/enrollment.constants.ts | 6.5 |
| ST-TEN03-005-FE-11 | - | - | frontend/src/features/employees/components/SinglePhotoForm/SinglePhotoForm.test.tsx | 6.5 |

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
| B-09 | Console and device enrolment are two routes to one pipeline | {blue}Confirm both call the same pipeline service through QualityGatePort{/blue} | Decided by the register: DR-17 |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
