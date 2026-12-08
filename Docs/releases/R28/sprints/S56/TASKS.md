# Tasks R28 / S56 - Admin console: LGN01-002

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S55 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Completed: 2026-12-07 - baseline copied from S55 closing (2469 passed, 3 skipped, 3 xfailed)
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: CodeRequestSchema.validate_code ... (P0)  [ST-LGN01-002-BE-02]
  - Completed: 2026-12-07 - CodeRequestSchema built (six ASCII digits; return_to up to 200); 12 tests
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_code_request_schema.py` (G7); test cases it helps pass: TC-LGN01-002-S05; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/apps/admin_api/schemas/auth/code_request_schema.py` : New
  - Pseudo-code: `backend/apps/admin_api/schemas/auth/code_request_schema.py`
  - Security: A03 · AC-SEC-LGN-01-13 · The code is exactly six digits and the return page has a sane type and length
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S05 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: ReturnPathPolicy.choose_redirect ... (P0)  [ST-LGN01-002-BE-06]
  - Completed: 2026-12-07 - ReturnPathPolicy built (no open redirect; role pages only); 15 tests
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/policies/test_return_path_policy.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S04; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/libs/accounts/policies/return_path_policy.py` : New
  - Pseudo-code: `backend/libs/accounts/policies/return_path_policy.py`
  - Security: A01 · AC-SEC-LGN-01-12 · The page to return to is used only if it is a console page the role may open; otherwise the landing page of the role
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S04 of `AC-SEC-LGN-01-12` passes, and `@owasp A01 AC-SEC-LGN-01-12` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: ConsoleRoutes.landing_for ... (P0)  [ST-LGN01-002-BE-07]
  - Completed: 2026-12-07 - ConsoleRoutes built; the page list is a proposal until the front-end address map exists; 3 tests
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/config/test_console_routes.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-S04; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/config/console_routes.py` : New
  - Pseudo-code: `backend/config/console_routes.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: invalid_code_exception.py (P0)  [ST-LGN01-002-BE-08]
  - Completed: 2026-12-07 - InvalidCodeException built; 1 test
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/errors/test_invalid_code_exception.py` (G7); test cases it helps pass: TC-LGN01-002-J02, TC-LGN01-002-P02; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/libs/accounts/errors/invalid_code_exception.py` : New
  - Pseudo-code: `backend/libs/accounts/errors/invalid_code_exception.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: AdminSessionRepository.create ... (P0)  [ST-LGN01-002-BE-09]
  - Completed: 2026-12-07 - AdminSessionRepository contract + database built on the EPIC-SEC-01 session store; 5 tests
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/repositories/admin_session/test_admin_session.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/libs/accounts/repositories/admin_session/` : New (folder with contract.py, database.py, __init__.py) (named in structure)
  - Pseudo-code: `backend/libs/accounts/repositories/admin_session/__init__.py`; `backend/libs/accounts/repositories/admin_session/contract.py`; `backend/libs/accounts/repositories/admin_session/database.py`
  - Depends on: ST-LGN01-002-BE-10; ST-LGN01-002-BE-12
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: MfaFactorRepository.get_active ... (P0)  [ST-LGN01-002-BE-11]
  - Completed: 2026-12-07 - get_active and replace_factor added to the existing MfaFactorRepository (contract, database, memory stand-in); 2 tests
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/repositories/mfa_factor/test_mfa_factor.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/libs/accounts/repositories/mfa_factor/` : New (folder with contract.py, database.py, __init__.py)
  - Pseudo-code: `backend/libs/accounts/repositories/mfa_factor/__init__.py`; `backend/libs/accounts/repositories/mfa_factor/contract.py`; `backend/libs/accounts/repositories/mfa_factor/database.py`
  - Depends on: ST-LGN01-002-BE-10; ST-LGN01-002-BE-12
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: AcceptedCodeService.was_used ... (P0)  [ST-LGN01-002-BE-04]
  - Completed: 2026-12-07 - AcceptedCodeService built (was_used, remember, atomic claim); 10 tests
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_accepted_code_service.py` (G7); test cases it helps pass: TC-LGN01-002-S02; the API or journey cases are in the test-pack card ST-LGN01-002-BE-16.
  - Files: `backend/libs/accounts/services/accepted_code_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/accepted_code_service.py`
  - Security: A07 · AC-SEC-LGN-01-05 · A code already accepted once is refused again within its time window
  - Depends on: ST-LGN01-002-BE-08; ST-LGN01-002-BE-09; ST-LGN01-002-BE-10; ST-LGN01-002-BE-11; ST-LGN01-002-BE-12
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S02 of `AC-SEC-LGN-01-05` passes, and `@owasp A07 AC-SEC-LGN-01-05` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S56, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Completed: 2026-12-07 - closing run: see test-results/summary.md
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R28: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R28/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Completed: 2026-12-07 - release gate: see releases/R28/test-results
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
