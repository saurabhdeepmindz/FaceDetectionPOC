# Tasks R29 / S57 - Admin console: LGN01-002, LGN01-003, LGN01-004, LGN01-005, LGN01-006

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S56 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: SessionIssueService.issue_session (P0)  [ST-LGN01-002-BE-05]
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_session_issue_service.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S03; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/libs/accounts/services/session_issue_service.py` : New; **Register DR-15:** The session is opaque and server-side: no signed token, no JWT_SECRET. LLD does not say it.
  - Pseudo-code: `backend/libs/accounts/services/session_issue_service.py`
  - Security: A07 · AC-SEC-LGN-01-08 · A new session value replaces any earlier one; the cookie is HTTP-only, secure and same-site
  - Depends on: ST-LGN01-002-BE-08; ST-LGN01-002-BE-09; ST-LGN01-002-BE-10; ST-LGN01-002-BE-11; ST-LGN01-002-BE-12
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S03 of `AC-SEC-LGN-01-08` passes, and `@owasp A07 AC-SEC-LGN-01-08` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: AuthCookieUtil.set_step_one ... (P0)  [ST-LGN01-002-BE-13]
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/utils/test_auth_cookie_util.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S03; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/apps/admin_api/utils/auth_cookie_util.py` : New
  - Pseudo-code: `backend/apps/admin_api/utils/auth_cookie_util.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: test_code_step_api.py (P0)  [ST-LGN01-002-BE-16]
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/api/test_code_step_api.py`: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-J02, TC-LGN01-002-P02, TC-LGN01-002-S01, TC-LGN01-002-S02, TC-LGN01-002-S03, TC-LGN01-002-S04, TC-LGN01-002-S05.
  - Files: `backend/tests/api/test_code_step_api.py` : New
  - Pseudo-code: `backend/tests/api/test_code_step_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: forbidden_unlock_exception.py (P0)  [ST-LGN01-003-BE-08]
  - Story: US-LGN01-003 Account is locked after five wrong attempts and unlocked only by an administrator (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/errors/test_forbidden_unlock_exception.py` (G7); test cases it helps pass: TC-LGN01-003-J03, TC-LGN01-003-P03; the API or journey cases are in the test-pack card ST-LGN01-003-BE-10.
  - Files: `backend/libs/accounts/errors/forbidden_unlock_exception.py` : New
  - Pseudo-code: `backend/libs/accounts/errors/forbidden_unlock_exception.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: test_refresh_logout_api.py (P0)  [ST-LGN01-004-BE-04]
  - Story: US-LGN01-004 Session is refreshed, ended after idle time and ended at sign-out (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/api/test_refresh_logout_api.py`: TC-LGN01-004-J01, TC-LGN01-004-P01, TC-LGN01-004-S01.
  - Files: `backend/tests/api/test_refresh_logout_api.py` : New
  - Pseudo-code: `backend/tests/api/test_refresh_logout_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: AuthSettingsService.current ... (P0)  [ST-LGN01-005-BE-02]
  - Story: US-LGN01-005 Platform owner changes the lock limit and the idle limit without a code change (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_auth_settings_service.py` (G7); test cases it helps pass: TC-LGN01-005-J01, TC-LGN01-005-P01; the API or journey cases are in the test-pack card ST-LGN01-005-BE-03.
  - Files: `backend/libs/accounts/services/auth_settings_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/auth_settings_service.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: AuthEvent.SIGN_IN_OK ... (P0)  [ST-LGN01-006-BE-02]
  - Story: US-LGN01-006 Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/enums/test_auth_event_enum.py` (G7); test cases it helps pass: TC-LGN01-006-S01, TC-LGN01-006-S02; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07.
  - Files: `backend/libs/accounts/enums/auth_event_enum.py` : New
  - Pseudo-code: `backend/libs/accounts/enums/auth_event_enum.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S57, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

Sprint closed 2026-12-07: all tasks done. Closing run 2554 passed, 8 skipped, 3 xfailed (see test-results/summary.md). Notes: CodeRequestSchema no longer trims spaces (a padded code was being accepted); the early-copied pseudo file public_routes.py was renamed public_routes_dependency.py to fit the structure rule (owner sprint unchanged).
