# Test cases - EPIC-TEN-03 User Stories - EPIC-TEN-03 Employee photo upload (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 11 |
| Acceptance criteria | 76 |
| Criteria with at least one proposed case | 76 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 189 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 12 |
| Functional cases added by S21: error and edge | 53 |
| Functional cases added by S21: contract | 4 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 3, abuse 7, sweep 0, status matrix 0 | 10 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN03-001 - Tenant Admin enrols one employee with a photo (server)

Type BE | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-001-A1 (AC-TEN-10-02) | Given valid employee ID, name, group and a photo that passes the quality and live-person check, when the admin enrols, then the employee is created in that group with a face record and appears in Employee List. The employee, the face record and the audit entry are written together; if one cannot be written, none remains. | TC-TEN03-001-J01 (unit), TC-TEN03-001-P01 (API) | Proposed |
| TEN03-001-A2 (AC-TEN-10-03) | Given a single photo that is refused by the quality or live-person check, when the admin enrols it, then no employee is created and the reply shows the reason code and a hint. | TC-TEN03-001-J02 (unit), TC-TEN03-001-P02 (API) | Proposed |
| TEN03-001-A3 (AC-TEN-10-04) | Given a file that is not a JPEG or PNG picture, when it is sent, then it is refused with a clear message and nothing is sent for processing. | TC-TEN03-001-J03 (unit), TC-TEN03-001-P03 (API) | Proposed |
| TEN03-001-A4 (AC-TEN-10-10) | Given any upload, when the face record has been made or the photo refused, then the photo is not kept anywhere (no file, database field, queue message, log line or report holds the image); only the face template and quality figures are kept. | TC-TEN03-001-J04 (unit), TC-TEN03-001-P04 (API) | Proposed |
| TEN03-001-A5 (AC-TEN-10-12) | Given an employee ID that already exists in the group, when the admin enrols it, then the reply says so and no second employee is created; replacing the photo is done through FR-012.5. | TC-TEN03-001-J05 (unit), TC-TEN03-001-P05 (API) | Proposed |
| TEN03-001-A6 (AC-TEN-10-13) | Given a user with the Viewer role, when they send an enrolment, then the server refuses it and nothing is created. | TC-TEN03-001-J06 (unit), TC-TEN03-001-P06 (API) | Proposed |
| TEN03-001-A7 (AC-TEN-10-14) | Given the tenant is suspended, when an admin tries to enrol, then the action is refused with the tenant-suspended reason and nothing is created (P-D4). | TC-TEN03-001-J07 (unit), TC-TEN03-001-P07 (API) | Proposed |
| TEN03-001-A8 (AC-SEC-TEN-10-01) | Given a Viewer (20002), or any role without the right, when they call single enrolment directly on the API, then the server refuses with the standard error, creates nothing and writes a security-log entry. | TC-TEN03-001-S01 (security) | Proposed |
| TEN03-001-A9 (AC-SEC-TEN-10-02) | Given a signed-in user of tenant A, when they send a group or employee identifier of tenant B, then nothing of tenant B is created, changed or returned. | TC-TEN03-001-S02 (security) | Proposed |
| TEN03-001-A10 (AC-SEC-TEN-10-03) | Given a call with no valid sign-in or an expired session, when it posts a photo, then it is refused and the photo is not read. | TC-TEN03-001-S03 (security) | Proposed |
| TEN03-001-A11 (AC-SEC-TEN-10-04) | Given a file that is not a JPEG or PNG by its content (whatever its name), is damaged, has an unsafe name, is larger than the stated size (12 MB per picture, 413) or has a picture size that would exhaust memory, when it is uploaded, then it is refused with the standard error and a reason code, and nothing is processed. | TC-TEN03-001-S04 (security) | Proposed |
| TEN03-001-A12 (AC-SEC-TEN-10-07) | Given Enrol is sent twice (double click, retry, replay with the same idempotency key), when the second arrives, then it has no second effect: one employee only. | TC-TEN03-001-S05 (security) | Proposed |
| TEN03-001-A13 (AC-SEC-TEN-10-09) | Given the logs, error replies, job results and storage after an upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. | TC-TEN03-001-S06 (security) | Proposed |
| TEN03-001-A14 (AC-SEC-TEN-10-11) | Given a single enrolment or a refusal, when it happens, then an entry with who, what, when and result is written to the audit log without the picture. | TC-TEN03-001-S07 (security) | Proposed |
| TEN03-001-A15 (AC-SEC-TEN-10-13) | Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they try to enrol for a tenant, then it is refused. | TC-TEN03-001-S08 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN03-001-V01 | employee_id: Required, 1 to 64 letters, digits . - _ -> VALIDATION_FAILED naming the field | Proposed |
| TC-TEN03-001-V02 | name: Required, 1 to 100 characters -> VALIDATION_FAILED | Proposed |
| TC-TEN03-001-V03 | group_id: Required, group of the tenant -> VALIDATION_FAILED | Proposed |
| TC-TEN03-001-V04 | photo: JPEG or PNG by content, up to 12 MB -> 413 or INVALID_IMAGE | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-001-P08 | alternative flow | API | Photo refused by the gate (NO_FACE, MULTIPLE_FACES, too small, spoof suspected): no employee, reply with code and hint. |
| TC-TEN03-001-P09 | alternative flow | API | Same Idempotency-Key repeated: the first result is returned. |
| TC-TEN03-001-P10 | alternative flow | API | Group unknown or of another tenant: refused naming `group_id`. |
| TC-TEN03-001-P11 | alternative flow | API | Duplicate employee ID: refused with a message (B-06); no replace. |
| TC-TEN03-001-P12 | alternative flow | API | Tenant suspended: TENANT_SUSPENDED, nothing created. |
| TC-TEN03-001-P13 | named error | API | PHOTO_REFUSED (reason code): Gate refused the photo -> Code and hint, nothing created |
| TC-TEN03-001-P14 | named error | API | DUPLICATE_EMPLOYEE_ID: ID exists in the tenant -> Message, nothing created |
| TC-TEN03-001-P15 | named error | API | TENANT_SUSPENDED: Tenant suspended -> Nothing created |
| TC-TEN03-001-C01 | contract | contract | C-TEN03-01: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN03-002 - Tenant Admin replaces an employee's photo (server)

Type BE | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-002-A1 (AC-TEN-10-11) | Given an enrolled employee, when the admin replaces the photo and the new photo passes the check, then the earlier face record is superseded (no longer used for recognition), the new one is used, and the change is written to the audit log. | TC-TEN03-002-J01 (unit), TC-TEN03-002-P01 (API) | Proposed |
| TEN03-002-A2 (AC-TEN-10-10) | Given the replacement, when the new face record has been made or the photo refused, then the photo is not kept anywhere; only the face template and quality figures are kept. | TC-TEN03-002-J02 (unit), TC-TEN03-002-P02 (API) | Proposed |
| TEN03-002-A3 (AC-SEC-TEN-10-01) | Given a Viewer (20002), or any role without the right, when they call photo replacement directly on the API, then the server refuses with the standard error, creates nothing and writes a security-log entry. | TC-TEN03-002-S01 (security) | Proposed |
| TEN03-002-A4 (AC-SEC-TEN-10-02) | Given a signed-in user of tenant A, when they send an employee identifier of tenant B to replace a photo, then nothing of tenant B is created, changed or returned. | TC-TEN03-002-S02 (security) | Proposed |
| TEN03-002-A5 (AC-SEC-TEN-10-11) | Given a photo replacement or a refusal, when it happens, then an entry with who, what, when and result is written to the audit log without the picture. | TC-TEN03-002-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-002-P03 | alternative flow | API | Photo refused: the earlier face record stays current; nothing changes. |
| TC-TEN03-002-P04 | alternative flow | API | Employee not found in the tenant: NOT_FOUND. |
| TC-TEN03-002-P05 | alternative flow | API | Same Idempotency-Key repeated: the first result is returned. |
| TC-TEN03-002-P06 | named error | API | PHOTO_REFUSED (reason code): Gate refused the photo -> Earlier record stays |
| TC-TEN03-002-P07 | named error | API | NOT_FOUND: Employee not in the tenant -> Standard body |
| TC-TEN03-002-C01 | contract | contract | C-TEN03-02: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN03-003 - Tenant Admin starts a bulk upload of photos and a list (server)

Type BE | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-003-A1 (AC-TEN-10-05) | Given a set of photos and a list of employee ID, name and group, when the admin starts the upload, then one upload job starts and each list row is processed with its photo. | TC-TEN03-003-J01 (unit), TC-TEN03-003-P01 (API) | Proposed |
| TEN03-003-A2 (AC-TEN-10-06) | Given more than 500 photos, when the upload is sent, then the server refuses an upload over 500 photos and no job starts (T-D3, CQ-01). | TC-TEN03-003-J02 (unit), TC-TEN03-003-P02 (API) | Proposed |
| TEN03-003-A3 (AC-TEN-10-10) | Given a bulk upload, when the photos are received, then they are held for processing only and are not kept anywhere after the face record is made or the photo refused. | TC-TEN03-003-J03 (unit), TC-TEN03-003-P03 (API) | Proposed |
| TEN03-003-A4 (AC-TEN-10-13) | Given a user with the Viewer role, when they send a bulk upload, then the server refuses it. | TC-TEN03-003-J04 (unit), TC-TEN03-003-P04 (API) | Proposed |
| TEN03-003-A5 (AC-TEN-10-14) | Given the tenant is suspended, when an admin starts a bulk upload, then it is refused with the tenant-suspended reason and nothing is created (P-D4). | TC-TEN03-003-J05 (unit), TC-TEN03-003-P05 (API) | Proposed |
| TEN03-003-A6 (AC-SEC-TEN-10-01) | Given a Viewer (20002), or any role without the right, when they call bulk upload directly on the API, then the server refuses with the standard error, creates nothing and writes a security-log entry. | TC-TEN03-003-S01 (security) | Proposed |
| TEN03-003-A7 (AC-SEC-TEN-10-02) | Given a signed-in user of tenant A, when they send a group identifier of tenant B in the list, then nothing of tenant B is created, changed or returned. | TC-TEN03-003-S02 (security) | Proposed |
| TEN03-003-A8 (AC-SEC-TEN-10-03) | Given a call with no valid sign-in or an expired session, when it posts photos, then it is refused and the photos are not read. | TC-TEN03-003-S03 (security) | Proposed |
| TEN03-003-A9 (AC-SEC-TEN-10-04) | Given a file that is not a JPEG or PNG by its content, is damaged, has an unsafe name, is larger than 12 MB or has a picture size that would exhaust memory, when it is uploaded, then it is refused with the standard error and a reason code, and nothing is processed. | TC-TEN03-003-S04 (security) | Proposed |
| TEN03-003-A10 (AC-SEC-TEN-10-05) | Given a list with a wrong column, a wrong type, too long a value, a line-break character or text starting with = + - @, when it is uploaded, then the offending rows are refused naming the row and field, and what is kept is shown later as plain text and never as a formula. | TC-TEN03-003-S05 (security) | Proposed |
| TEN03-003-A11 (AC-SEC-TEN-10-06) | Given an upload of more than 500 photos or more than the stated total size, or too many uploads in a short time, when it is sent straight to the API, then it is refused or limited with the standard error, not only on the page. | TC-TEN03-003-S06 (security) | Proposed |
| TEN03-003-A12 (AC-SEC-TEN-10-07) | Given Start upload is sent twice (double click, retry, replay with the same idempotency key), when the second arrives, then it has no second effect: one upload job only. | TC-TEN03-003-S07 (security) | Proposed |
| TEN03-003-A13 (AC-SEC-TEN-10-11) | Given a bulk upload start (and its end with counts), when it happens, then an entry with who, what, when and result is written to the audit log without the pictures. | TC-TEN03-003-S08 (security) | Proposed |
| TEN03-003-A14 (AC-SEC-TEN-10-13) | Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they try to upload for a tenant, then it is refused. | TC-TEN03-003-S09 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN03-003-V01 | photos: At most 500; JPEG or PNG by content; 12 MB each -> TOO_MANY_PHOTOS or INVALID_IMAGE | Proposed |
| TC-TEN03-003-V02 | list row: Employee ID, name, group present, no line break, no leading = + - @ -> Row refused naming row and field | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-003-P06 | alternative flow | API | More than 500 photos: refused, no job. |
| TC-TEN03-003-P07 | alternative flow | API | A list row without a photo, or a photo without a list row: that row is refused in the report (B-03). |
| TC-TEN03-003-P08 | alternative flow | API | The same employee ID twice in one list: the second row is refused as a duplicate. |
| TC-TEN03-003-P09 | alternative flow | API | A group named in the list that does not exist: that row is refused. |
| TC-TEN03-003-P10 | alternative flow | API | Worker down or slow: the job stays queued and the job call says so (suggested). |
| TC-TEN03-003-P11 | named error | API | TOO_MANY_PHOTOS: More than 500 photos -> Refused, no job |
| TC-TEN03-003-P12 | named error | API | LIST_ROW_INVALID: A row is wrong -> Names the row and field |
| TC-TEN03-003-P13 | named error | API | TENANT_SUSPENDED: Tenant suspended -> Nothing created |
| TC-TEN03-003-C01 | contract | contract | C-TEN03-03: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN03-004 - The bulk job runs photo by photo and the result report is served (server)

Type BE | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-004-A1 (AC-TEN-10-07) | Given a bulk upload, when each photo is processed, then it passes the same quality and live-person gate as one made through the API (FR-011), and a refusal of one photo does not stop the others. | TC-TEN03-004-J01 (unit), TC-TEN03-004-P01 (API) | Proposed |
| TEN03-004-A2 (AC-TEN-10-08) | Given a bulk upload is running, when the progress is asked, then the reply gives how many photos are processed, accepted and refused, and the report is still there when the admin returns. | TC-TEN03-004-J02 (unit), TC-TEN03-004-P02 (API) | Proposed |
| TEN03-004-A3 (AC-TEN-10-09) | Given a finished bulk upload, when the report is read, then it lists every employee as Accepted or Refused, with the reason code and hint for each refusal, and the counts agree with the rows. | TC-TEN03-004-J03 (unit), TC-TEN03-004-P03 (API) | Proposed |
| TEN03-004-A4 (AC-TEN-10-10) | Given any bulk photo, when the face record has been made or the photo refused, then the photo is not kept anywhere; only the face template and quality figures are kept. | TC-TEN03-004-J04 (unit), TC-TEN03-004-P04 (API) | Proposed |
| TEN03-004-A5 (AC-SEC-TEN-10-02) | Given a signed-in user of tenant A, when they send an upload job identifier of tenant B, then nothing of tenant B is returned. | TC-TEN03-004-S01 (security) | Proposed |
| TEN03-004-A6 (AC-SEC-TEN-10-03) | Given a call with no valid sign-in or an expired session, when it reads an upload report, then it is refused. | TC-TEN03-004-S02 (security) | Proposed |
| TEN03-004-A7 (AC-SEC-TEN-10-08) | Given one photo of a bulk upload fails inside processing, when the job continues, then that employee is refused with a reason and no half-made record remains (no employee without a face record, no face record without employee); the other employees are not affected. | TC-TEN03-004-S03 (security) | Proposed |
| TEN03-004-A8 (AC-SEC-TEN-10-09) | Given the logs, error replies, job results and storage after an upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. | TC-TEN03-004-S04 (security) | Proposed |
| TEN03-004-A9 (AC-SEC-TEN-10-10) | Given a result report that lists employee IDs and names, when it is returned, then it holds only ID, name, result and reason, and tells browsers and proxies not to store it. | TC-TEN03-004-S05 (security) | Proposed |
| TEN03-004-A10 (AC-SEC-TEN-10-11) | Given a bulk upload, when it ends, then an entry with who, what, when, the counts and the result is written to the audit log without the pictures. | TC-TEN03-004-S06 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-004-P05 | alternative flow | API | One photo fails inside processing: that row is refused with a reason and the job continues. |
| TC-TEN03-004-P06 | alternative flow | API | The browser is closed or the user signs out: the job continues and the report is kept; reading it later needs a new sign-in. |
| TC-TEN03-004-P07 | alternative flow | API | The worker stops: the job stays queued or running and the call says so (suggested). |
| TC-TEN03-004-P08 | alternative flow | API | The job id belongs to another tenant: the standard refusal. |
| TC-TEN03-004-P09 | named error | API | NOT_FOUND: Job not in the tenant -> Standard refusal |
| TC-TEN03-004-P10 | named error | API | UNAUTHORIZED: No sign-in -> Standard error |
| TC-TEN03-004-C01 | contract | contract | C-TEN03-04: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN03-005 - Tenant Admin enrols one employee with a photo

Type FE | workflow W4 | screens TEN-10 Employee Photo Upload (WF-10), One employee tab

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-005-A1 (AC-TEN-10-01) | Given a Tenant Admin opens Employee Photo Upload, when the page loads, then the tabs 'One employee' and 'Many employees' are offered, and the One employee tab asks for Employee ID, Name and Group (all required) and a photo. | TC-TEN03-005-E01 (end-to-end), TC-TEN03-005-J01 (unit) | Proposed |
| TEN03-005-A2 (AC-TEN-10-02) | Given valid employee ID, name, group and a photo that passes the check, when the admin chooses Enrol employee, then a confirmation is shown and the employee appears in Employee List. | TC-TEN03-005-E02 (end-to-end), TC-TEN03-005-J02 (unit) | Proposed |
| TEN03-005-A3 (AC-TEN-10-03) | Given a single photo that is refused by the quality or live-person check, when the admin enrols it, then the page shows the reason code and a hint (for example move the camera closer) and no employee is created. | TC-TEN03-005-E03 (end-to-end), TC-TEN03-005-J03 (unit) | Proposed |
| TEN03-005-A4 (AC-TEN-10-04) | Given a file that is not a JPEG or PNG picture, when it is dropped, then the page refuses it with a clear message and nothing is sent. | TC-TEN03-005-E04 (end-to-end), TC-TEN03-005-J04 (unit) | Proposed |
| TEN03-005-A5 (AC-TEN-10-12) | Given an employee ID that already exists in the group, when the admin enrols it, then the page says so and does not create a second employee. | TC-TEN03-005-E05 (end-to-end), TC-TEN03-005-J05 (unit) | Proposed |
| TEN03-005-A6 (AC-SEC-TEN-10-03) | Given an expired session, when the admin chooses Enrol employee, then the page takes the user to sign-in and the photo is not sent again without a new sign-in. | TC-TEN03-005-S01 (security) | Proposed |
| TEN03-005-A7 (AC-SEC-TEN-10-04) | Given a file that is not a JPEG or PNG, is damaged or is too large, when it is dropped or the server refuses it, then the page shows the reason and the file is not processed. | TC-TEN03-005-S02 (security) | Proposed |
| TEN03-005-A8 (AC-SEC-TEN-10-07) | Given Enrol employee is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one employee is created. | TC-TEN03-005-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN03-005-V01 | Employee ID: Required, 1 to 64 letters, digits . - _ -> Message under the field | Proposed |
| TC-TEN03-005-V02 | Name: Required, 1 to 100 characters -> Message under the field | Proposed |
| TC-TEN03-005-V03 | Group: Required -> Message under the field | Proposed |
| TC-TEN03-005-V04 | Photo: JPEG or PNG, up to 12 MB -> Page refuses with a message | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-005-E06 | alternative flow | end-to-end | Photo refused: the reason code and hint are shown; the details stay filled so a new photo can be dropped. |
| TC-TEN03-005-E07 | alternative flow | end-to-end | File is not JPEG or PNG: refused on the page before sending (comfort only; the server checks again). |
| TC-TEN03-005-E08 | alternative flow | end-to-end | Duplicate ID: a message is shown. |
| TC-TEN03-005-E09 | alternative flow | end-to-end | The server refuses (tenant suspended, Viewer): the message is shown (see US-TEN03-008). |
| TC-TEN03-005-E10 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN03-005-E11 | named error | end-to-end | PHOTO_REFUSED: Gate refused the photo -> Reason code and hint shown |
| TC-TEN03-005-E12 | named error | end-to-end | DUPLICATE_EMPLOYEE_ID: ID exists -> Message |
| TC-TEN03-005-E13 | named error | end-to-end | TENANT_SUSPENDED / FORBIDDEN: Tenant or role -> Message |

## US-TEN03-006 - Tenant Admin starts a bulk upload

Type FE | workflow W4 | screens TEN-10 Employee Photo Upload (WF-10), Many employees tab and large-upload state

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-006-A1 (AC-TEN-10-05) | Given the Many employees tab, a set of photos and a list of employee ID, name and group, when the admin chooses Start upload, then one upload job starts and the page shows the job. | TC-TEN03-006-E01 (end-to-end), TC-TEN03-006-J01 (unit) | Proposed |
| TEN03-006-A2 (AC-TEN-10-06) | Given more than 500 photos are chosen (612 on the page), when the admin tries to start, then the page says 'Too many photos for one upload', suggests splitting the list in two and uploading one after the other, and no job starts. | TC-TEN03-006-E02 (end-to-end), TC-TEN03-006-J02 (unit) | Proposed |
| TEN03-006-A3 (AC-SEC-TEN-10-04) | Given a file that is not a JPEG or PNG, is damaged or is too large, when it is dropped, then the page shows the reason and the file is not sent. | TC-TEN03-006-S01 (security) | Proposed |
| TEN03-006-A4 (AC-SEC-TEN-10-05) | Given a list with a wrong column, a wrong type, too long a value, a line-break character or text starting with = + - @, when the server refuses rows, then the page names the row and field, and the stored text is shown later as plain text and never as a formula. | TC-TEN03-006-S02 (security) | Proposed |
| TEN03-006-A5 (AC-SEC-TEN-10-06) | Given more than 500 photos, when the page stops them, then it says so on the page and the server still refuses the same upload if it is sent straight to the API. | TC-TEN03-006-S03 (security) | Proposed |
| TEN03-006-A6 (AC-SEC-TEN-10-07) | Given Start upload is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one upload job starts. | TC-TEN03-006-S04 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN03-006-V01 | Photos: At most 500, JPEG or PNG, up to 12 MB each -> 'Too many photos for one upload' | Proposed |
| TC-TEN03-006-V02 | List: Employee ID, name, group per row -> Row and field named | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-006-E03 | alternative flow | end-to-end | More than 500 photos: the message 'Too many photos for one upload' with the count, no call is sent. |
| TC-TEN03-006-E04 | alternative flow | end-to-end | Rows refused by the server: the page lists row and field. |
| TC-TEN03-006-E05 | alternative flow | end-to-end | The server refuses (tenant suspended, Viewer): message shown. |
| TC-TEN03-006-E06 | alternative flow | end-to-end | Session ended (401): sign-in. |
| TC-TEN03-006-E07 | named error | end-to-end | TOO_MANY_PHOTOS: More than 500 -> Message, no job |
| TC-TEN03-006-E08 | named error | end-to-end | TENANT_SUSPENDED / FORBIDDEN: Tenant or role -> Message |

## US-TEN03-007 - Tenant Admin follows the upload and reads the result report

Type FE | workflow W4 | screens TEN-10 Employee Photo Upload (WF-10), upload in progress with result report

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-007-A1 (AC-TEN-10-08) | Given a bulk upload is running, when the admin looks at the page, then it shows 'Upload in progress. You can leave this page; the report is kept.' with how many photos are processed, accepted and refused (for example '149 of 240 processed - 141 accepted, 8 refused'), and the report is still there when they return. | TC-TEN03-007-E01 (end-to-end), TC-TEN03-007-J01 (unit) | Proposed |
| TEN03-007-A2 (AC-TEN-10-09) | Given a finished bulk upload, when the report is read, then it lists every employee as Accepted or Refused (columns Employee ID, Name, Result, Reason), with the reason code and hint for each refusal such as 'FACE_TOO_SMALL - move the camera closer', and the counts agree with the rows. | TC-TEN03-007-E02 (end-to-end), TC-TEN03-007-J02 (unit) | Proposed |
| TEN03-007-A3 (AC-SEC-TEN-10-03) | Given an expired session, when the admin returns to the report, then the page takes the user to sign-in and shows no report until the user has signed in again. | TC-TEN03-007-S01 (security) | Proposed |
| TEN03-007-A4 (AC-SEC-TEN-10-05) | Given names and IDs from the list in the report, when they are shown, then they are shown as plain text and never as a formula or markup. | TC-TEN03-007-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-007-E03 | alternative flow | end-to-end | The worker is slow or down: the page says the job is waiting (suggested). |
| TC-TEN03-007-E04 | alternative flow | end-to-end | The job id is unknown: a message says the report was not found. |
| TC-TEN03-007-E05 | alternative flow | end-to-end | The call fails: a message with Retry; the counts shown stay as they were. |
| TC-TEN03-007-E06 | alternative flow | end-to-end | A CSV download of the report is suggested (B-05) and is not built here until agreed. |
| TC-TEN03-007-E07 | named error | end-to-end | NOT_FOUND: Job not in the tenant -> Message |
| TC-TEN03-007-E08 | named error | end-to-end | UNAUTHORIZED: Session ended -> Sign-in |

## US-TEN03-008 - Viewer or suspended tenant is not offered the upload

Type FE | workflow W4 | screens TEN-10 Employee Photo Upload (WF-10), Viewer state (not drawn)

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-008-A1 (AC-TEN-10-13) | Given a user with the Viewer role, when they open Employee Photo Upload, then they are not offered the upload (the page shows a read-only note or leads back). | TC-TEN03-008-E01 (end-to-end), TC-TEN03-008-J01 (unit) | Proposed |
| TEN03-008-A2 (AC-TEN-10-14) | Given the tenant is suspended, when an admin tries to enrol or upload, then the page shows the tenant-suspended message and nothing is created. | TC-TEN03-008-E02 (end-to-end), TC-TEN03-008-J02 (unit) | Proposed |
| TEN03-008-A3 (AC-SEC-TEN-10-01) | Given a Viewer (20002), when a change is tried directly on the API, then the page shows the server's refusal and nothing changes. | TC-TEN03-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-008-E03 | alternative flow | end-to-end | Role changes while the page is open: the next refused call shows the refusal message. |
| TC-TEN03-008-E04 | named error | end-to-end | FORBIDDEN: Role not allowed -> Read-only note |
| TC-TEN03-008-E05 | named error | end-to-end | TENANT_SUSPENDED: Tenant suspended -> Message |

## US-TEN03-009 - Uploads use the same quality and live-person gate as the enrolment API

Type INT | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-009-A1 (AC-TEN-10-03) | Given a single photo that is refused by the quality or live-person check, when the admin enrols it through the console, then it is refused with the same reason code as the same photo sent to the enrolment API. | TC-TEN03-009-E01 (end-to-end), TC-TEN03-009-P01 (API) | Proposed |
| TEN03-009-A2 (AC-TEN-10-07) | Given a bulk upload, when each photo is processed, then it passes the same gate as one made through the API (FR-011), and a refusal of one photo does not stop the others. | TC-TEN03-009-E02 (end-to-end), TC-TEN03-009-P02 (API) | Proposed |
| TEN03-009-A3 (AC-SEC-TEN-10-09) | Given the logs, error replies, job results and storage after a single and a bulk upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. | TC-TEN03-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-009-P03 | alternative flow | API | The page examples FACE_TOO_SMALL and SPOOF_SUSPECTED are not in Annex D.5 (which has ROAMING_TOO_FAR and SPOOF_DETECTED_*): the test fails until the names are aligned. |

## US-TEN03-010 - Picture and list reading libraries are scanned and locked

Type INT | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-010-A1 (AC-SEC-TEN-10-12) | Given the picture and list reading libraries used by this epic, when the build runs, then known critical and high findings with a fix stop the build, and versions are locked. | TC-TEN03-010-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-010-P01 | alternative flow | API | A finding without a fix: it is recorded and reviewed, the build is not stopped (as in the shared rule). |

## US-TEN03-011 - Test pack: bulk upload journey, access rules and limits

Type INT | workflow W4 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN03-011-A1 (AC-TEN-10-06) | Given 501 photos and 500 photos, when each is sent to the API, then 501 is refused and no job starts, and 500 starts one job. | TC-TEN03-011-E01 (end-to-end), TC-TEN03-011-P01 (API) | Proposed |
| TEN03-011-A2 (AC-TEN-10-11) | Given an enrolled employee, when the photo is replaced, then the earlier face record no longer matches and the new one does. | TC-TEN03-011-E02 (end-to-end), TC-TEN03-011-P02 (API) | Proposed |
| TEN03-011-A3 (AC-SEC-TEN-10-01) | Given a Viewer or a role without the right, when single enrolment, bulk upload and photo replacement are called, then each is refused with a security-log entry. | TC-TEN03-011-S01 (security) | Proposed |
| TEN03-011-A4 (AC-SEC-TEN-10-02) | Given a user of tenant A, when identifiers of tenant B are sent (group, employee, job), then nothing of tenant B is created, changed or returned. | TC-TEN03-011-S02 (security) | Proposed |
| TEN03-011-A5 (AC-SEC-TEN-10-06) | Given too many uploads in a short time, when they are sent to the API, then they are limited with the standard error. | TC-TEN03-011-S03 (security) | Proposed |
| TEN03-011-A6 (AC-SEC-TEN-10-08) | Given a bulk job where one photo fails, when the job ends, then no half-made record remains and the others are accepted. | TC-TEN03-011-S04 (security) | Proposed |
| TEN03-011-A7 (AC-SEC-TEN-10-13) | Given a platform user, when they try to enrol or upload for a tenant, then it is refused. | TC-TEN03-011-S05 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN03-011-P03 | alternative flow | API | A role or sample missing in the test data: the pack fails and says which. |

### Journey W4 added by S22 (TC-TEN03-011-E03)

Case TC-TEN03-011-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 9 steps | Proposed

**Journey W4 - Upload employee photos in bulk.** Trigger: HR provides photos and an employee list. Precondition: Sites and groups exist. Outcome: Employees registered; refused photos listed with reasons.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Uploads the photos with the list of IDs, names and groups (person acts) | Employee Photo Upload | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | the FDAPI platform | Checks quality and live person for each photo (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | the FDAPI platform | Photo good enough? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 4; No: go to step 5 |
| 4 | the FDAPI platform | Stores the face record; the photo is discarded (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | the FDAPI platform | Marks the photo refused with the reason (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 6 | the FDAPI platform | Builds the accepted and refused report (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 7 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Reads the report; refused staff are re-photographed and re-uploaded (person acts) | Employee Photo Upload | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 8 | Tenant Admin | Employees can be recognised at the gates (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: A photo is refused (too dark, no face) - it is listed with the reason and can be retaken.

Check in the other module after the last step (dependency rows): reads M2 policy; writes M3 employee.

{blue}Negative steps (suggested, role by role): ACC-P1 (Platform Super Administrator) calls the first tenant step: refused (DR-20: platform roles are refused on tenant data); ACC-T2 (Tenant Viewer) tries each write step: refused; reading and exporting work (DR-20 v0.2); ACC-T3 (Tenant Administrator of DMO02) opens ABC01 data: nothing returned (tenant separation).{/blue}

Data: DS-01, DS-04, DS-05 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN03-011-S06 | A05: N/A |  | `@owasp A05   (N/A)` |
| TC-TEN03-011-S07 | A08: N/A |  | `@owasp A08   (N/A)` |
| TC-TEN03-011-S08 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN03-01 POST /admin/v1/employees; C-TEN03-02 POST /admin/v1/employees/{employee_id}/photos; C-TEN03-03 POST /admin/v1/employees/bulk; C-TEN03-04 GET /admin/v1/jobs/{job_id}

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN03-011-S09 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN03-011-S10 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN03-011-S11 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN03-011-S12 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-TEN03-011-S13 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN03-011-S14 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN03-011-S15 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | A Viewer or any role without employees.enrol cannot enrol, replace or bulk upload; refusal writes a security-log entry | AC-SEC-TEN-10-01 | TC-TEN03-001-S01, TC-TEN03-002-S01, TC-TEN03-003-S01, TC-TEN03-008-S01, TC-TEN03-011-S01 | `@owasp A01 AC-SEC-TEN-10-01  (A Viewer or any role without employees.enrol canno)` |
| A01 | Same refusal for the replace route | AC-SEC-TEN-10-01 | TC-TEN03-001-S01, TC-TEN03-002-S01, TC-TEN03-003-S01, TC-TEN03-008-S01, TC-TEN03-011-S01 | `@owasp A01 AC-SEC-TEN-10-01  (Same refusal for the replace route)` |
| A01 | Same refusal for the bulk route | AC-SEC-TEN-10-01 | TC-TEN03-001-S01, TC-TEN03-002-S01, TC-TEN03-003-S01, TC-TEN03-008-S01, TC-TEN03-011-S01 | `@owasp A01 AC-SEC-TEN-10-01  (Same refusal for the bulk route)` |
| A01 | A group, employee or job of another tenant is never created in, changed or returned; the answer matches 'not found' | AC-SEC-TEN-10-02 | TC-TEN03-001-S02, TC-TEN03-002-S02, TC-TEN03-003-S02, TC-TEN03-004-S01, TC-TEN03-011-S02 | `@owasp A01 AC-SEC-TEN-10-02  (A group, employee or job of another tenant is neve)` |
| A01 | A job id of tenant B returns nothing: the job is read with the tenant filter | AC-SEC-TEN-10-02 | TC-TEN03-001-S02, TC-TEN03-002-S02, TC-TEN03-003-S02, TC-TEN03-004-S01, TC-TEN03-011-S02 | `@owasp A01 AC-SEC-TEN-10-02  (A job id of tenant B returns nothing: the job is r)` |
| A01 | A call with no valid sign-in is refused before the photo is read | AC-SEC-TEN-10-03 | TC-TEN03-001-S03, TC-TEN03-003-S03, TC-TEN03-004-S02, TC-TEN03-005-S01, TC-TEN03-007-S01 | `@owasp A01 AC-SEC-TEN-10-03  (A call with no valid sign-in is refused before the)` |
| A01 | Platform users 10001 and 10002 cannot enrol or upload for a tenant | AC-SEC-TEN-10-13 | TC-TEN03-001-S08, TC-TEN03-003-S09, TC-TEN03-011-S05 | `@owasp A01 AC-SEC-TEN-10-13  (Platform users 10001 and 10002 cannot enrol or upl)` |
| A02 | No photo, face template or vector in any log, error reply, job result or storage; the single photo is dropped after the call | AC-SEC-TEN-10-09 | TC-TEN03-001-S06, TC-TEN03-004-S04, TC-TEN03-009-S01 | `@owasp A02 AC-SEC-TEN-10-09  (No photo, face template or vector in any log, erro)` |
| A02 | Bulk photos wait only in an encrypted slot with a TTL and are deleted on take; the queue message holds ids only | AC-SEC-TEN-10-09 | TC-TEN03-001-S06, TC-TEN03-004-S04, TC-TEN03-009-S01 | `@owasp A02 AC-SEC-TEN-10-09  (Bulk photos wait only in an encrypted slot with a )` |
| A02 | Error bodies for a refused photo carry the reason code and hint only, never the picture | AC-SEC-TEN-10-09 | TC-TEN03-001-S06, TC-TEN03-004-S04, TC-TEN03-009-S01 | `@owasp A02 AC-SEC-TEN-10-09  (Error bodies for a refused photo carry the reason )` |
| A02 | Each row of a bulk job drops its photo as soon as the row is processed | AC-SEC-TEN-10-09 | TC-TEN03-001-S06, TC-TEN03-004-S04, TC-TEN03-009-S01 | `@owasp A02 AC-SEC-TEN-10-09  (Each row of a bulk job drops its photo as soon as )` |
| A02 | The report holds only id, name, result and reason and carries no-store headers | AC-SEC-TEN-10-10 | TC-TEN03-004-S05 | `@owasp A02 AC-SEC-TEN-10-10  (The report holds only id, name, result and reason )` |
| A03 | A file that is not JPEG or PNG by content, is damaged, has an unsafe name or an oversized picture is refused; nothing is processed | AC-SEC-TEN-10-04 | TC-TEN03-001-S04, TC-TEN03-003-S04, TC-TEN03-005-S02, TC-TEN03-006-S01 | `@owasp A03 AC-SEC-TEN-10-04  (A file that is not JPEG or PNG by content, is dama)` |
| A03 | List cells with a wrong column, wrong type, too long, a line break or a leading = + - @ are refused naming row and field; stored as text, never as a formula | AC-SEC-TEN-10-05 | TC-TEN03-003-S05, TC-TEN03-006-S02, TC-TEN03-007-S02 | `@owasp A03 AC-SEC-TEN-10-05  (List cells with a wrong column, wrong type, too lo)` |
| A04 | Picture size over 12 MB (413) and pictures that would exhaust memory are refused | AC-SEC-TEN-10-04 | TC-TEN03-001-S04, TC-TEN03-003-S04, TC-TEN03-005-S02, TC-TEN03-006-S01 | `@owasp A04 AC-SEC-TEN-10-04  (Picture size over 12 MB (413) and pictures that wo)` |
| A04 | More than 500 photos, more than the total size or too many uploads in a short time are refused on the server, not only on the page | AC-SEC-TEN-10-06 | TC-TEN03-003-S06, TC-TEN03-006-S03, TC-TEN03-011-S03 | `@owasp A04 AC-SEC-TEN-10-06  (More than 500 photos, more than the total size or )` |
| A04 | Enrol or Start upload sent twice with the same key has no second effect (one employee, one job) | AC-SEC-TEN-10-07 | TC-TEN03-001-S05, TC-TEN03-003-S07, TC-TEN03-005-S03, TC-TEN03-006-S04 | `@owasp A04 AC-SEC-TEN-10-07  (Enrol or Start upload sent twice with the same key)` |
| A04 | One failing photo of a bulk job is refused with a reason; no half-made record remains; others are not affected | AC-SEC-TEN-10-08 | TC-TEN03-004-S03, TC-TEN03-011-S04 | `@owasp A04 AC-SEC-TEN-10-08  (One failing photo of a bulk job is refused with a )` |
| A05 | N/A |  | TC-TEN03-011-S06 | `@owasp A05   (N/A)` |
| A06 | The picture and list reading libraries are pinned in the lock file and covered by the shared scan; build stops on critical or high findings with a fix | AC-SEC-TEN-10-12 | TC-TEN03-010-S01 | `@owasp A06 AC-SEC-TEN-10-12  (The picture and list reading libraries are pinned )` |
| A07 | An expired session is refused on every route; the page goes to sign-in and the photo is not sent again | AC-SEC-TEN-10-03 | TC-TEN03-001-S03, TC-TEN03-003-S03, TC-TEN03-004-S02, TC-TEN03-005-S01, TC-TEN03-007-S01 | `@owasp A07 AC-SEC-TEN-10-03  (An expired session is refused on every route; the )` |
| A08 | N/A |  | TC-TEN03-011-S07 | `@owasp A08   (N/A)` |
| A09 | Single enrolment, replacement and refusal write who, what, when, result without the picture | AC-SEC-TEN-10-11 | TC-TEN03-001-S07, TC-TEN03-002-S03, TC-TEN03-003-S08, TC-TEN03-004-S06 | `@owasp A09 AC-SEC-TEN-10-11  (Single enrolment, replacement and refusal write wh)` |
| A09 | Bulk start and bulk end (with counts) write audit entries without the pictures | AC-SEC-TEN-10-11 | TC-TEN03-001-S07, TC-TEN03-002-S03, TC-TEN03-003-S08, TC-TEN03-004-S06 | `@owasp A09 AC-SEC-TEN-10-11  (Bulk start and bulk end (with counts) write audit )` |
| A10 | N/A |  | TC-TEN03-011-S08 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

