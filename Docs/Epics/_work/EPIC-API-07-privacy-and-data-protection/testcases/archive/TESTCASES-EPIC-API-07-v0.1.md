# Test cases - EPIC-API-07 EPIC-API-07 Privacy and data protection - User stories (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 13 |
| Acceptance criteria | 42 |
| Criteria with at least one proposed case | 42 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 64 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 3 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API07-001 - Delete an employee's face data from a device call

Type BE | workflow W9 (Delete an employee's data) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-001-01 (AC-API-07-01) | Delete at once. Given an employee enrolled in tenant T and a key (or Tenant Admin session) of tenant T, when `DELETE /v1/faces/{external_user_id}` is called with the employee's id and group, then the template and the employee record are removed, the reply is the standard envelope with the deletion record id, and the employee is no longer recognised from that moment. | TC-API07-001-J01 (unit), TC-API07-001-P01 (API) | Proposed |
| AC-API07-001-02 (AC-API-07-02) | Tenant only. Given tenant T calls delete for an id that exists only in tenant U (or does not exist), when the call is made, then the reply is `NOT_FOUND`, the same as for an unknown id, and nothing of tenant U changes. | TC-API07-001-J02 (unit), TC-API07-001-P02 (API) | Proposed |
| AC-API07-001-03 (AC-API-07-06) | No certificate in Phase 1. Given a deletion has completed, when the reply and the console are checked, then they carry the deletion record id only; no deletion certificate is produced (it is part of FR-030). | TC-API07-001-J03 (unit), TC-API07-001-P03 (API) | Proposed |
| AC-API07-001-04 (AC-SEC-API-07-01) | Refuse without a valid key. Given a request with no key, a wrong key or a revoked key, when the delete call is made, then the server refuses with `UNAUTHORIZED` in the standard error body, deletes nothing, and writes a security-log entry. | TC-API07-001-S01 (security) | Proposed |
| AC-API07-001-05 (AC-SEC-API-07-02) | Another tenant's record cannot be reached. Given a signed-in or keyed caller of tenant A, when they change the employee id or group in the delete call to one of tenant B, then nothing of tenant B is read or removed and the answer is `NOT_FOUND`. | TC-API07-001-S02 (security) | Proposed |
| AC-API07-001-06 (AC-SEC-API-07-05) | Input checked. Given an employee id or group id that is too long, has the wrong format or holds query or script text, when the call is made, then it is refused with a message naming the field and treated as plain text; nothing is deleted. (field rules of this call: contract C-API07-01). | TC-API07-001-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API07-001-V01 | external_user_id: Present; 1 to 64 characters of letters, digits, - _ . -> Refused naming the field; nothing deleted | Proposed |
| TC-API07-001-V02 | group_id: Same rule -> Refused naming the field; nothing deleted | Proposed |

## US-API07-002 - Delete an employee's face data from the console

Type BE | workflow W9 (Delete an employee's data) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-002-01 (AC-API-07-04) | Console deletion (W9). Given a Tenant Admin on the Employee List, when they confirm Delete face data for an employee, then the same removal happens, a deletion record is written and the screen shows 'Face data deleted'. | TC-API07-002-J01 (unit), TC-API07-002-P01 (API) | Proposed |
| AC-API07-002-02 (AC-SEC-API-07-03) | Viewer cannot delete. Given a Tenant Viewer (20002), when they call the console delete directly (not through the hidden button), then the server refuses with `FORBIDDEN`, nothing is deleted and a refusal is logged. | TC-API07-002-S01 (security) | Proposed |
| AC-API07-002-03 (AC-SEC-API-07-04) | Platform users. Given a Platform Super Admin or Platform Support user, when they call the tenant employee delete, then the server refuses (a platform user works at tenant level only, not on a tenant's employees). | TC-API07-002-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API07-002-V01 | employee_id: Present; within the id rule of contract C-API07-02 -> Refused naming the field | Proposed |

## US-API07-003 - Deletion service: all-or-nothing removal and deletion record

Type BE | workflow W9 (Delete an employee's data) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-003-01 (AC-API-07-01) | Delete at once. Given an employee enrolled in tenant T and a key (or Tenant Admin session) of tenant T, when `DELETE /v1/faces/{external_user_id}` is called with the employee's id and group, then the template and the employee record are removed, the reply is the standard envelope with the deletion record id, and the employee is no longer recognised from that moment. (server rule of this story; the call itself is story 001 or 002). | TC-API07-003-J01 (unit), TC-API07-003-P01 (API) | Proposed |
| AC-API07-003-02 (AC-SEC-API-07-06) | All-or-nothing deletion. Given a failure while the deletion runs, when the call ends, then every earlier write of that deletion is undone, the caller gets the standard failure body and no deletion record is left as if it had worked. | TC-API07-003-S01 (security) | Proposed |
| AC-API07-003-03 (AC-SEC-API-07-07) | Repeat call has no second effect. Given the same delete is sent twice (retry or double click), when the second arrives, then the answer is `NOT_FOUND` and no second deletion record is written. | TC-API07-003-S02 (security) | Proposed |
| AC-API07-003-04 (AC-SEC-API-07-08) | Deleted data is gone from the live store and the search. Given a completed deletion, when the live database, the vector index and the cache are read, then no template or key of that employee remains; backups lose it when they expire (7 days). | TC-API07-003-S03 (security) | Proposed |
| AC-API07-003-05 (AC-SEC-API-07-10) | Deletion record holds no personal detail beyond the id. Given a deletion record, when it is read, then it holds only the employee id, who asked, when it completed and the scope; no name, no template. | TC-API07-003-S04 (security) | Proposed |

## US-API07-004 - Record every deletion in the audit and security logs

Type BE | workflow W9 (Delete an employee's data) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-004-01 (AC-API-07-05) | Audit entry. Given a deletion has completed, when the audit log is read, then it holds an entry with who, what (employee id), when and from where; the entry holds no template and no photo. | TC-API07-004-J01 (unit), TC-API07-004-P01 (API) | Proposed |
| AC-API07-004-02 (AC-SEC-API-07-09) | Deletion and refusal are logged. Given a deletion, a refused deletion or a failed one, when the audit and security logs are read, then each has an entry (who, what, when, result); the log is append-only and a changed entry is detected. | TC-API07-004-S01 (security) | Proposed |

## US-API07-005 - Photos of checks are decoded, scored and discarded in memory

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-005-01 (AC-API-07-07) | Check photos are not kept. Given a verify, identify, live-person or inspect-frame call with photos, when the call has ended, then no image file exists on disk and no image content is in the database, cache, queue or any log. | TC-API07-005-J01 (unit), TC-API07-005-P01 (API) | Proposed |
| AC-API07-005-02 (AC-API-07-08) | Refused or failed calls keep nothing. Given a call refused for quality (`NO_FACE`, `TOO_BLURRY`), for a spoof, or one that fails with an error or timeout, when it ends, then no copy of the photo remains. | TC-API07-005-J02 (unit), TC-API07-005-P02 (API) | Proposed |
| AC-API07-005-03 (AC-SEC-API-07-12) | No image path in the product. Given the code and a test run under full load, when the file system and the stores are watched, then no image bytes are written anywhere (a test proves that no image path exists). | TC-API07-005-S01 (security) | Proposed |
| AC-API07-005-04 (AC-SEC-API-07-13) | No image or template in any log or error. Given any request, error or log line, when it is read, then it holds no image, template, key, password, code or token; the log scan of the pipeline finds none. | TC-API07-005-S02 (security) | Proposed |
| AC-API07-005-05 (AC-SEC-API-07-14) | Photos are not an outside call. Given a photo, when it is processed, then it is not sent to any outside system; the models run inside the service. | TC-API07-005-S03 (security) | Proposed |

## US-API07-006 - Enrolment photos are handled the same way and checked by content

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-006-01 (AC-API-07-09) | Enrolment photos the same way. Given an enrolment (one photo, a burst, or a console upload from EPIC-TEN-03), when it completes, then only the template, the quality figures and the employee's id and name are kept; the photos are discarded. | TC-API07-006-J01 (unit), TC-API07-006-P01 (API) | Proposed |
| AC-API07-006-02 (AC-SEC-API-07-11) | Image content is checked, not the name. Given a file that is not a readable JPEG, PNG or WebP, is too large or is damaged, when it is sent, then it is refused with `INVALID_IMAGE` or the size error and nothing is stored. | TC-API07-006-S01 (security) | Proposed |

## US-API07-007 - Store only versioned templates, protected row by row

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-007-01 (AC-API-07-10) | Template stored with its model version. Given a new enrolment, when the record is read from the database, then it holds a template marked with the model version (for example `auraface-v1-r100-512d`) and no image. | TC-API07-007-J01 (unit), TC-API07-007-P01 (API) | Proposed |
| AC-API07-007-02 (AC-SEC-API-07-20) | Row-level protection of templates. Given a database user other than the service role, when it asks for template rows, then it is refused; row-level security restricts rows to the tenant of the transaction. | TC-API07-007-S01 (security) | Proposed |
| AC-API07-007-03 (AC-SEC-API-07-21) | Model-version control. Given a template with an older model version, when a check runs with a newer model, then the older template is not compared as if it were current; it stays marked with its version. | TC-API07-007-S02 (security) | Proposed |

## US-API07-008 - No call returns a template or a secret

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-008-01 (AC-API-07-11) | A template is never returned. Given any call (enrol, verify, identify, liveness, list, logs, telemetry, reports and every console call), when the reply is read, then it contains no template. | TC-API07-008-J01 (unit), TC-API07-008-P01 (API) | Proposed |
| AC-API07-008-02 (AC-SEC-API-07-15) | Templates are not readable through the platform role. Given a Platform Super Admin or Platform Support user, when they use any platform call or screen, then no template is available to them (a platform role cannot read templates). | TC-API07-008-S01 (security) | Proposed |
| AC-API07-008-03 (AC-SEC-API-07-16) | Presenters leave templates and secrets out. Given every reply shape, when its fields are listed, then no template, key hash, password hash or second-factor secret is among them. | TC-API07-008-S02 (security) | Proposed |

## US-API07-009 - Encryption in transit and at rest

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-009-01 (AC-API-07-12) | Encryption in transit. Given a connection to the service, when it is made over plain HTTP or with a version below the one fixed in Appendix B (the FRD says TLS 1.3), then it is refused; allowed connections are encrypted. | TC-API07-009-J01 (unit), TC-API07-009-P01 (API) | Proposed |
| AC-API07-009-02 (AC-API-07-13) | Encryption at rest. Given the stored data and the backups, when the storage settings are inspected, then AES-256 encryption is on with keys held in a key service. | TC-API07-009-J02 (unit), TC-API07-009-P02 (API) | Proposed |
| AC-API07-009-03 (AC-SEC-API-07-17) | Transport settings. Given a plain HTTP request to the entry point, when it arrives, then it is redirected or refused; database, cache and outside connections use secure transport. | TC-API07-009-S01 (security) | Proposed |
| AC-API07-009-04 (AC-SEC-API-07-18) | Storage encryption settings. Given the production configuration, when it is inspected, then database, backups and object storage are encrypted at rest. | TC-API07-009-S02 (security) | Proposed |

## US-API07-010 - API keys are stored as hashes and compared in constant time

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-010-01 (AC-API-07-14) | Keys stored as hashes. Given an API key was created, when the database is read, then it holds only the SHA-256 hash of the full key, never the key; the key was shown once at creation. | TC-API07-010-J01 (unit), TC-API07-010-P01 (API) | Proposed |
| AC-API07-010-02 (AC-API-07-15) | Constant-time comparison. Given a wrong key that differs from a real key in the first character and another that differs in the last, when both are sent many times, then the time to refuse shows no measurable difference. | TC-API07-010-J02 (unit), TC-API07-010-P02 (API) | Proposed |
| AC-API07-010-03 (AC-SEC-API-07-19) | Hashes and secrets. Given the repository, test files, build images and logs, when they are scanned, then no key, secret or template is found; stored keys are hashes (AC-SEC-PLT-07, 08). | TC-API07-010-S01 (security) | Proposed |

## US-API07-011 - Check the deletion end to end with the Employee List and the audit log

Type INT | workflow W9 (Delete an employee's data) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-011-01 (AC-API-07-03) | No recognition afterwards. Given an employee was deleted, when a verify (1:1) or identify (1:N) is made for or with that face, then verify returns `USER_NOT_ENROLLED` and identify does not return the employee. | TC-API07-011-E01 (end-to-end), TC-API07-011-P01 (API) | Proposed |

## US-API07-012 - State what Phase 1 does not include and keep the compliance questions open

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-012-01 (AC-API-07-17) | Later features are not in Phase 1. Given the Phase 1 release, when the route list and the console are checked, then there is no route or screen for consent recording, retention policy per tenant, deletion certificate, data-access export or a record of data events. | TC-API07-012-E01 (end-to-end), TC-API07-012-P01 (API) | Proposed |
| AC-API07-012-02 (AC-API-07-18) | Phase and scope agreed before work starts. Given the compliance work is to be planned, when planning starts, then ABC's written answer to Q-015 (phase, scope, legal review) is on file. | TC-API07-012-E02 (end-to-end), TC-API07-012-P02 (API) | Proposed |
| AC-API07-012-03 (AC-SEC-API-07-22) | No compliance claim. Given any document, screen or reply of Phase 1, when it is read, then it makes no claim of legal compliance or certification. | TC-API07-012-S01 (security) | Proposed |
| AC-API07-012-04 (AC-SEC-API-07-23) | Consent data does not exist yet. Given the Phase 1 database, when it is inspected, then no consent table is in use; when consent arrives in a later phase, its security criteria are written then. | TC-API07-012-S02 (security) | Proposed |

## US-API07-013 - Privacy demonstration pack for ABC

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API07-013-01 (AC-API-07-16) | What Phase 1 already provides. Given the Phase 1 release, when ABC asks what data protection is in place, then deletion (AC-API-07-01 to 04), memory-only handling (AC-API-07-07 to 09) and template-only storage (AC-API-07-10 to 15) are demonstrated. | TC-API07-013-E01 (end-to-end), TC-API07-013-P01 (API) | Proposed |

