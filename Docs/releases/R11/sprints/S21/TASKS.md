# Tasks R11 / S21 - EPIC-SEC-01 security baseline: stories 005, 006, 007, 008, 009

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built, one task partial** (7 December 2026): Task 3 keeps `TC-SEC01-005-S02` open until the list routes exist (S25).

- [x] Task 1: Baseline: run every test of S01 to S20 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 1200 passed, 2 xfailed (Vitest 88), the closing run of S20; `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: ValidationErrorService (P0)  [ST-SEC01-005-BE-04]
  - Result (7 Dec 2026): `ValidationErrorService` built (`issues(errors)`, `to_field_issues(errors)` raising `InvalidRequestException`): field path and rule name only; the value, message and context are never read; a field name chosen by the sender is cut to safe characters and 64 characters; at most 50 issues. Wired into `ErrorBodyService`: a failed request check is now **400 INVALID_REQUEST with `fields`** (it was a 422 VALIDATION_ERROR stand-in from S12); `ErrorBodyModel` gained optional `fields`. Four existing tests were updated for this (change item 32). 14 unit tests, written first.
  - Story / criterion: US-SEC01-005 / AC-SEC01-005-01
  - Tests first: TC-SEC01-005-S01; Unit test beside the class: `backend/libs/common/services/test_validation_error_service.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).; `TC-SEC01-005-S01` (AC-SEC-PLT-12) in `backend/tests/security/test_input_
  - Files: `backend/libs/common/services/validation_error_service.py` - New; `backend/libs/common/services/test_validation_error_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/test_validation_error_service.py`; `backend/libs/common/services/validation_error_service.py`
  - Security: A03 AC-SEC-PLT-12
  - Depends on: ST-SEC01-005-BE-05 (InvalidRequestException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-12` passes, and `@owasp A03 AC-SEC-PLT-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 3: SchemaNegativeCaseHelper, TestInputValidation, TestListContracts (P0)  [ST-SEC01-005-BE-07]
  - Result (7 Dec 2026): PARTIAL. `SchemaNegativeCaseHelper` built (wrong type, too long, too short, bad format, below and above range, not in list, too many items, control character, missing, unknown field; nested fields with a dotted path). `TC-SEC01-005-S01` passes on both apps: every one of the broken bodies is a 400 INVALID_REQUEST naming the field, the value is not echoed, nothing is saved; a body that is not JSON is refused; every built schema file of the apps must extend the strict base. `TC-SEC01-005-S02` (unlisted sort or filter) is an expected failure that names its owner: the list routes and `PageQuerySchema` / `ListQueryModel` are built in S24 and S25; the test runs on every list route as soon as one exists. The mechanism (a closed list in a query model) is shown by a supporting test.
  - Story / criterion: US-SEC01-005 / AC-SEC01-005-01, AC-SEC01-005-02
  - Tests first: TC-SEC01-005-S01, TC-SEC01-005-S02; This card holds the tests; write them first.; `TC-SEC01-005-S01` (AC-SEC-PLT-12): `test_bad_field_refused_and_nothing_saved`; `TC-SEC01-005-S02` (AC-SEC-PLT-16): `test_unlisted_sort_or_filter_refused`; This is the test-pack card o
  - Files: `backend/tests/security/helpers/schema_negative_case_helper.py` - New; `backend/tests/security/test_input_validation.py` - New; `backend/tests/security/test_list_contracts.py` - New
  - Pseudo-code: `backend/tests/security/helpers/schema_negative_case_helper.py`; `backend/tests/security/test_input_validation.py`; `backend/tests/security/test_list_contracts.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-005-S01, TC-SEC01-005-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: TestInjection, TestLineBreaks (P0)  [ST-SEC01-006-BE-04]
  - Result (7 Dec 2026): `tests/data/hostile_strings.json` (26 printable and 4 control-character strings), `TestInjection` and `TestLineBreaks`. `TC-SEC01-006-S01`: each string is kept as the same text by the request base class and reaches the database only as a bound value in every text-taking method of the five repositories (about 20 methods); a control character is refused. `TC-SEC01-006-S02`: with a line break in the value there is no extra response header, the log line stays one line, the mail header has one To and a one-line subject, a second recipient is refused. `TC-SEC01-006-S03`: libs and apps start no process, no shell, no eval or exec.
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-01, AC-SEC01-006-02
  - Tests first: TC-SEC01-006-S01, TC-SEC01-006-S02; This card holds the tests; write them first.; `TC-SEC01-006-S01` (AC-SEC-PLT-13): `test_hostile_string_is_plain_text`; `TC-SEC01-006-S02` (AC-SEC-PLT-17): `test_no_extra_header_log_entry_or_recipient`; This is the test-pack card o
  - Files: `backend/tests/data/hostile_strings.json` - New; `backend/tests/security/test_injection.py` - New; `backend/tests/security/test_line_breaks.py` - New
  - Pseudo-code: `backend/tests/security/test_injection.py`; `backend/tests/security/test_line_breaks.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-006-S01, TC-SEC01-006-S02, TC-SEC01-006-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: ScriptStringsSpec (P0)  [ST-SEC01-007-FE-04]
  - Result (7 Dec 2026): `tests/e2e/script-strings.spec.ts` built (Playwright, real Chromium, trace on): 15 script and markup strings are shown by `SafeText` as text with no script run, no element made and no dialog; 6 script addresses given to `SafeLink` never become a link address. A list FIELDS is ready for each screen epic to add its pages. 2 tests pass. `TC-SEC01-007-S01`.
  - Story / criterion: US-SEC01-007 / AC-SEC01-007-01
  - Tests first: TC-SEC01-007-S01; This card holds the tests; write them first.; `TC-SEC01-007-S01` (AC-SEC-PLT-14): `shows_script_strings_as_text`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started
  - Files: `frontend/tests/e2e/script-strings.spec.ts` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-007-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: ImageCheckService, CheckedImage (P0)  [ST-SEC01-008-BE-02]
  - Result (7 Dec 2026): `CheckedImage` and `ImageCheckService` built: type from the first bytes (JPEG, PNG, WebP), size 12 MB (413), safe name `^[A-Za-z0-9._-]{1,100}$` and not only dots, pixel cap `max_image_pixels` per side (413; decompression-bomb guard from the header), structure read in memory (PNG chunk check sums and end, JPEG segments and end, WebP chunk sizes; data after the end is refused); nothing is written to disk. The pixel read with OpenCV is not in this task: it belongs to the enrolment and recognition epics (change item 33). 61 unit tests, written first.
  - Story / criterion: US-SEC01-008 / AC-SEC01-008-01
  - Tests first: TC-SEC01-008-S01; Unit test beside the class: `backend/libs/ml_runtime/services/test_image_check_service.py` (supporting, no TC id; carries US-SEC01-008 and the criterion).; `TC-SEC01-008-S01` (AC-SEC-PLT-15) in `backend/tests/security/test_image_u
  - Files: `backend/libs/ml_runtime/services/image_check_service.py` - New; `backend/libs/ml_runtime/models/checked_image_model.py` - New; `backend/libs/ml_runtime/services/test_image_check_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/ml_runtime/models/checked_image_model.py`; `backend/libs/ml_runtime/services/image_check_service.py`; `backend/libs/ml_runtime/services/test_image_check_service.py`
  - Security: A03 AC-SEC-PLT-15; A08 AC-SEC-PLT-15
  - Depends on: ST-SEC01-008-BE-03 (PayloadTooLargeException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A03 AC-SEC-PLT-15` is in the class block of the pseudo-code; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A08 AC-SEC-PLT-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: UploadTestSetBuilder, TestImageUpload (P0)  [ST-SEC01-008-BE-04]
  - Result (7 Dec 2026): `UploadTestSetBuilder` (48 cases: valid, wrong type by content, oversize and exactly at the limit, pixel bombs, 15 unsafe names, 14 damaged files) and `TestImageUpload`: `TC-SEC01-008-S01` sends each case as a request to the error handling of both apps and gets 200, 400 INVALID_IMAGE or 413 PAYLOAD_TOO_LARGE as the case says, in the standard error body without the file name; the disk is watched and nothing is written; the service has no file call in its code.
  - Story / criterion: US-SEC01-008 / AC-SEC01-008-01
  - Tests first: TC-SEC01-008-S01; This card holds the tests; write them first.; `TC-SEC01-008-S01` (AC-SEC-PLT-15): `build`, `test_each_case_refused_or_accepted_in_memory`; This is the test-pack card of the story: it closes the story's tests and lists every case (
  - Files: `backend/tests/data/images/make_upload_test_set.py` - New; `backend/tests/security/test_image_upload.py` - New
  - Pseudo-code: `backend/tests/data/images/make_upload_test_set.py`; `backend/tests/security/test_image_upload.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-008-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: StatusTransitionPolicy (P0)  [ST-SEC01-009-BE-01]
  - Result (7 Dec 2026): `StatusTransitionPolicy.assert_allowed(kind, current, target)` built: kinds register their own policy (tenant, key), so the tables stay with their owners and `libs/common` imports no domain library; an unknown kind or a status that is not exact text is a conflict (change item 34). 26 unit tests, written first.
  - Story / criterion: US-SEC01-009 / AC-SEC01-009-01
  - Tests first: TC-SEC01-009-S01; Unit test beside the class: `backend/libs/common/policies/test_status_transition_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).; `TC-SEC01-009-S01` (AC-SEC-PLT-19) in `backend/tests/security/test_status
  - Files: `backend/libs/common/policies/status_transition_policy.py` - New; `backend/libs/common/policies/test_status_transition_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/status_transition_policy.py`; `backend/libs/common/policies/test_status_transition_policy.py`
  - Security: A04 AC-SEC-PLT-19
  - Depends on: ST-SEC01-009-BE-02 (TenantStatusPolicy); ST-SEC01-009-BE-03 (KeyStatusPolicy); ST-SEC01-009-BE-04 (ConflictException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-19` passes, and `@owasp A04 AC-SEC-PLT-19` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: TestStatusTransitions (P0)  [ST-SEC01-009-BE-05]
  - Result (7 Dec 2026): `TestStatusTransitions`: `TC-SEC01-009-S01` tries all 9 tenant pairs and 4 key pairs, 12 odd status names against every real status, and the end states (offboarded, revoked) from every route; only the table moves pass; a refusal is a 409 and the status is unchanged.
  - Story / criterion: US-SEC01-009 / AC-SEC01-009-01
  - Tests first: TC-SEC01-009-S01; This card holds the tests; write them first.; `TC-SEC01-009-S01` (AC-SEC-PLT-19): `test_every_pair`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and cl
  - Files: `backend/tests/security/test_status_transitions.py` - New
  - Pseudo-code: `backend/tests/security/test_status_transitions.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-009-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S21, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 1367 passed, 3 expected xfail (two owner rows and `TC-SEC01-005-S02`), 0 failed; Vitest 88 passed, Playwright 2 passed; 167 new back-end tests, none lost; `test-results/regression/2026-12-07_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
