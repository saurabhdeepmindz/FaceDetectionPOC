# Tasks R35 / S70 - Admin console: LGN01-007, LGN01-008

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S69 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline equals the S69 closing: backend 2797 passed, 2 skipped, 3 xfailed.

- [x] Task 2: FlowValueService.issue ... (P0)  [ST-LGN01-007-BE-05]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_flow_value_service.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11.
  - Files: `backend/libs/accounts/services/flow_value_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/flow_value_service.py`
  - Depends on: ST-LGN01-007-BE-07; ST-LGN01-007-BE-08; ST-LGN01-007-BE-09; ST-LGN01-007-BE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FlowValueService with 6 unit tests; also holds and reads the pending app secret.

- [x] Task 3: LinkCheckService.check_link ... (P0)  [ST-LGN01-007-BE-04]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_link_check_service.py` (G7); test cases it helps pass: TC-LGN01-007-J02, TC-LGN01-007-P02, TC-LGN01-007-S01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11.
  - Files: `backend/libs/accounts/services/link_check_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/link_check_service.py`
  - Security: A07 · AC-SEC-LGN-01-07 · A link is one-time, cannot be guessed, expires, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing
  - Depends on: ST-LGN01-001-BE-12; ST-LGN01-007-BE-02; ST-LGN01-007-BE-06; ST-LGN01-007-BE-07; ST-LGN01-001-BE-08; ST-LGN01-007-BE-05; ST-LGN01-007-BE-08; ST-LGN01-007-BE-09; ST-LGN01-007-BE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-007-S01 of `AC-SEC-LGN-01-07` passes, and `@owasp A07 AC-SEC-LGN-01-07` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LinkCheckService with 7 unit tests (limits, one refusal for every bad link, nothing changed).

- [x] Task 4: credential_links_router.check_link (P0)  [ST-LGN01-007-BE-01]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_credential_links_router.py` (G7); test cases it helps pass: TC-LGN01-007-J01, TC-LGN01-007-P01; the API or journey cases are in the test-pack card ST-LGN01-007-BE-11.
  - Files: `backend/apps/admin_api/routers/auth/credential_links_router.py` : New
  - Pseudo-code: `backend/apps/admin_api/routers/auth/credential_links_router.py`
  - Depends on: ST-LGN01-007-BE-02; ST-LGN01-007-BE-03; ST-LGN01-007-BE-04; ST-LGN01-007-BE-05; ST-LGN01-007-BE-06
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - route `POST /admin/v1/auth/link/check`; flow value only in an HttpOnly cookie set through SessionCookiePresenter (cookie security test).

- [x] Task 5: test_link_check_api.py (P0)  [ST-LGN01-007-BE-11]
  - Story: US-LGN01-007 Invitation and reset links are created, checked and used once (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/api/test_link_check_api.py`: TC-LGN01-007-J01, TC-LGN01-007-P01, TC-LGN01-007-J02, TC-LGN01-007-P02, TC-LGN01-007-S01.
  - Files: `backend/tests/api/test_link_check_api.py` : New
  - Pseudo-code: `backend/tests/api/test_link_check_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - 7 API tests plus a security test (TC-LGN01-007-S01) in `tests/security/test_link_check_controls.py`; shared kit `tests/api/link_app_kit.py`.

- [x] Task 6: SetPasswordRequestSchema.validate_lengths ... (P0)  [ST-LGN01-008-BE-02]
  - Story: US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_set_password_request_schema.py` (G7); test cases it helps pass: TC-LGN01-008-S03; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11.
  - Files: `backend/apps/admin_api/schemas/auth/set_password_request_schema.py` : New
  - Pseudo-code: `backend/apps/admin_api/schemas/auth/set_password_request_schema.py`
  - Security: A03 · AC-SEC-LGN-01-13 · New and repeat password are checked for type and length; a very long text is refused and nothing is saved
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-008-S03 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - schema with 7 unit tests (TC-LGN01-008-S03).

- [x] Task 7: PasswordHistoryRepository.last_five ... (P0)  [ST-LGN01-008-BE-06]
  - Story: US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/repositories/password_history/test_password_history.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S01; the API or journey cases are in the test-pack card ST-L
  - Files: `backend/libs/accounts/repositories/password_history/` : New (folder with contract.py, database.py, __init__.py)
  - Pseudo-code: `backend/libs/accounts/repositories/password_history/__init__.py`; `backend/libs/accounts/repositories/password_history/contract.py`; `backend/libs/accounts/repositories/password_history/database.py`
  - Depends on: ST-LGN01-008-BE-07
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - met by the existing `PasswordHistoryRepository.last_hashes(user_id, 5)`; no new repository.

- [x] Task 8: password_rejected_exception.py (P0)  [ST-LGN01-008-BE-08]
  - Story: US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/errors/test_password_rejected_exception.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S01; the API or journey cases are in the test-pack card ST-LGN01-008-BE-
  - Files: `backend/libs/accounts/errors/password_rejected_exception.py` : New
  - Pseudo-code: `backend/libs/accounts/errors/password_rejected_exception.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PasswordRejectedException 422 with the rule; 8 unit tests.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S70, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing: backend 2841 passed, 2 skipped, 3 xfailed; gates clean; front end unchanged (Vitest 290, Playwright 66 + 2 known).

- [x] Task 10: Release gate R35: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R35/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R35: PostgreSQL 16 gate 23 passed; Go.
