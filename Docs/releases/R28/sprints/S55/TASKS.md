# Tasks R28 / S55 - Admin console: LGN01-001

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S54 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Completed: 2026-12-07 - baseline copied from S54 closing (2431 passed, 3 xfailed + PG gate 23)
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: LoginRequestSchema.validate_username ... (P0)  [ST-LGN01-001-BE-02]
  - Completed: 2026-12-07 - LoginRequestSchema built; 9 tests; password is not trimmed (StrictRequestModel would trim it)
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_login_request_schema.py` (G7); test cases it helps pass: TC-LGN01-001-S03; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13.
  - Files: `backend/apps/admin_api/schemas/auth/login_request_schema.py` : New
  - Pseudo-code: `backend/apps/admin_api/schemas/auth/login_request_schema.py`
  - Security: A03 · AC-SEC-LGN-01-13 · Username and password are checked for type and length; markup and quotes stay plain text; the field is named in the refusal
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-001-S03 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: AuthPresenter.present_step_one ... (P0)  [ST-LGN01-001-BE-03]
  - Completed: 2026-12-07 - AuthPresenter built; one failure shape; 4 tests
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/presenters/auth/test_auth_presenter.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13.
  - Files: `backend/apps/admin_api/presenters/auth/auth_presenter.py` : New
  - Pseudo-code: `backend/apps/admin_api/presenters/auth/auth_presenter.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: invalid_credentials_exception.py (P0)  [ST-LGN01-001-BE-06]
  - Completed: 2026-12-07 - InvalidCredentialsException built; 2 tests
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/errors/test_invalid_credentials_exception.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01; the API or journey cases are in the test-pack card ST-LGN01-001-B
  - Files: `backend/libs/accounts/errors/invalid_credentials_exception.py` : New
  - Pseudo-code: `backend/libs/accounts/errors/invalid_credentials_exception.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: account_locked_exception.py (internal; no locked reply) (P0)  [ST-LGN01-001-BE-07]
  - Completed: 2026-12-07 - AccountLockedException built (not an API error); 1 test
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/errors/test_account_locked_exception.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-001-01). The full cases are in the test-pack card ST
  - Files: `backend/libs/accounts/errors/account_locked_exception.py` : New
  - Pseudo-code: `backend/libs/accounts/errors/account_locked_exception.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: AdminUserRepository.get_by_username ... (P0)  [ST-LGN01-001-BE-08]
  - Completed: 2026-12-07 - AdminUserRepository contract + database built; 4 tests. Note: duplicates the sign-in part of UserRepository (EPIC-SEC-01), see change-list item 93
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/repositories/admin_user/test_admin_user.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13.
  - Files: `backend/libs/accounts/repositories/admin_user/` : New (folder with contract.py, database.py, __init__.py) (named in structure)
  - Pseudo-code: `backend/libs/accounts/repositories/admin_user/__init__.py`; `backend/libs/accounts/repositories/admin_user/contract.py`; `backend/libs/accounts/repositories/admin_user/database.py`
  - Depends on: ST-LGN01-001-BE-09
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: AdminRole.PLATFORM_SUPER_ADMIN ... (P0)  [ST-LGN01-001-BE-10]
  - Completed: 2026-12-07 - AdminRole (ids equal RoleCode) and AccountState built; 3 tests
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/enums/test_admin_role_enum.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13.
  - Files: `backend/libs/accounts/enums/admin_role_enum.py` : New
  - Pseudo-code: `backend/libs/accounts/enums/admin_role_enum.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: StepOneTokenService.issue ... (P0)  [ST-LGN01-001-BE-05]
  - Completed: 2026-12-07 - StepOneTokenService built on CacheStorePort (single use, 5 minutes); 9 tests
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_step_one_token_service.py` (G7). Supporting test, no case id of its own: it carries the story and the first criterion (AC-US-LGN01-001-01). The full cases are in the test-pack card ST
  - Files: `backend/libs/accounts/services/step_one_token_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/step_one_token_service.py`
  - Depends on: ST-LGN01-001-BE-06; ST-LGN01-001-BE-07; ST-LGN01-001-BE-08; ST-LGN01-001-BE-09; ST-LGN01-001-BE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: test_login_api.py (P0)  [ST-LGN01-001-BE-13]
  - Completed: 2026-12-07 - test pack written: 6 cases run, 3 route cases skipped with owner sprint S58
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/api/test_login_api.py`: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01, TC-LGN01-001-S02, TC-LGN01-001-S03.
  - Files: `backend/tests/api/test_login_api.py` : New
  - Pseudo-code: `backend/tests/api/test_login_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S55, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Completed: 2026-12-07 - closing run: 2469 passed, 3 skipped (S58 route cases), 3 xfailed; gates pass
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
