# Tasks R36 / S71 - Admin console: LGN01-008, LGN01-009

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S70 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline equals the S70 closing: backend 2841 passed, 2 skipped, 3 xfailed.

- [x] Task 2: NoStoreResponseUtil.apply (P0)  [ST-LGN01-008-BE-09]
  - Story: US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/utils/test_no_store_response_util.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-S02; the API or journey cases are in the test-pack card ST-LGN01-008-BE-11.
  - Files: `backend/apps/admin_api/utils/no_store_response_util.py` : New
  - Pseudo-code: `backend/apps/admin_api/utils/no_store_response_util.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - NoStoreResponseUtil (Cache-Control no-store, Pragma no-cache) with unit test.

- [x] Task 3: SetPasswordService.set_password ... (P0)  [ST-LGN01-008-BE-03]
  - Story: US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_set_password_service.py` (G7); test cases it helps pass: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-J02, TC-LGN01-008-P02, TC-LGN01-008-S01, TC-LGN01-008-S02; the API or journey
  - Files: `backend/libs/accounts/services/set_password_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/set_password_service.py`
  - Security: A02 · AC-SEC-LGN-01-14 · A password or link value is in no response, log line or address; the set-password reply is not stored by the browser
  - Depends on: ST-LGN01-007-BE-05; ST-LGN01-008-BE-02; ST-LGN01-008-BE-04; ST-LGN01-008-BE-06; ST-LGN01-008-BE-10; ST-LGN01-008-BE-05; ST-LGN01-007-BE-03; ST-LGN01-008-BE-09; ST-LGN01-008-BE-07; ST-LGN01-008-BE-08
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-008-S02 of `AC-SEC-LGN-01-14` passes, and `@owasp A02 AC-SEC-LGN-01-14` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - SetPasswordService (flow value, rules, link used, hash stored, audit; combined reset keeps its link open). The policy now also needs a letter and a digit (AC-LGN-01-13); a broken rule is PasswordRejectedException 422 naming the rule. `PasswordService` got two public wrappers (`check_new_password`, `store_new_password`); `FlowValueService.mark_password_set`.

- [x] Task 4: test_set_password_api.py (P0)  [ST-LGN01-008-BE-11]
  - Story: US-LGN01-008 Person sets a new password from an invitation or an approved reset (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/api/test_set_password_api.py`: TC-LGN01-008-J01, TC-LGN01-008-P01, TC-LGN01-008-J02, TC-LGN01-008-P02, TC-LGN01-008-S01, TC-LGN01-008-S02, TC-LGN01-008-S03.
  - Files: `backend/tests/api/test_set_password_api.py` : New
  - Pseudo-code: `backend/tests/api/test_set_password_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - 7 API tests (`tests/api/test_set_password_api.py`) and 3 security cases (`tests/security/test_set_password_controls.py`); route `POST /admin/v1/auth/password/set`. The error replies do not carry no-store (the error presenter is shared); only the success reply does.

- [x] Task 5: MfaRegisterRequestSchema.validate_code (P0)  [ST-LGN01-009-BE-02]
  - Story: US-LGN01-009 Person registers the authenticator app and the first code signs them in (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/schemas/auth/test_mfa_register_request_schema.py` (G7); test cases it helps pass: TC-LGN01-009-J01, TC-LGN01-009-P01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06.
  - Files: `backend/apps/admin_api/schemas/auth/mfa_register_request_schema.py` : New
  - Pseudo-code: `backend/apps/admin_api/schemas/auth/mfa_register_request_schema.py`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - MfaRegisterRequestSchema with unit test (six digits only).

- [x] Task 6: MfaSecretCipher.encrypt ... (P0)  [ST-LGN01-009-BE-04]
  - Story: US-LGN01-009 Person registers the authenticator app and the first code signs them in (v0.1)
  - Tests first: Write first: the call test in `backend/libs/accounts/services/test_mfa_secret_cipher_service.py` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-009-S01; the API or journey cases are in the test-pack card 
  - Files: `backend/libs/accounts/services/mfa_secret_cipher_service.py` : Reuse; **Register DR-10:** SecretCipherService belongs to EPIC-SEC-01. The file keeps the LLD path as a thin MfaSecretCipher that only calls SecretCipherService (no cipher code of its own). LLD says New cipher class.
  - Pseudo-code: `backend/libs/accounts/services/mfa_secret_cipher_service.py`
  - Security: A02 · AC-SEC-LGN-01-14 · The app secret is stored encrypted, shown once, and kept out of logs and addresses; set-up replies are not stored by the browser
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-009-S01 of `AC-SEC-LGN-01-14` passes, and `@owasp A02 AC-SEC-LGN-01-14` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - MfaSecretCipher (context `mfa:<user id>`, same as MfaService) with unit tests.

- [x] Task 7: MfaEnrolmentService.start_setup ... (P0)  [ST-LGN01-009-BE-03]
  - Story: US-LGN01-009 Person registers the authenticator app and the first code signs them in (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_mfa_enrolment_service.py` (G7); test cases it helps pass: TC-LGN01-009-J01, TC-LGN01-009-P01, TC-LGN01-009-S01; the API or journey cases are in the test-pack card ST-LGN01-009-BE-06.
  - Files: `backend/libs/accounts/services/mfa_enrolment_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/mfa_enrolment_service.py`
  - Depends on: ST-LGN01-007-BE-06; ST-LGN01-007-BE-05; ST-LGN01-009-BE-02; ST-LGN01-002-BE-15; ST-LGN01-003-BE-01; ST-LGN01-008-BE-10; ST-LGN01-009-BE-04; ST-LGN01-002-BE-11; ST-LGN01-002-BE-05; ST-LGN01-006-BE-01
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - MfaEnrolmentService (start_setup, build_otpauth_uri, register) with `totp_step` shared with MfaService; routes `POST /admin/v1/auth/mfa/setup` and `/mfa/register`. The card asks for a unit of work around the store steps; the repositories take their own sessions here, so the steps run one after another (open point). The API test of this story (S72 Task 2) was written here with the kit.

- [x] Task 8: Who-am-I call of the console: `useCurrentRole` (P0)  [ST-LGN01-021-FE-09, invented for CD-15]
  - Tests first: `frontend/src/features/auth/hooks/useCurrentRole.test.ts`: asks only when the role is unknown, keeps only the role, 401 ends the session, anything odd leaves the role unknown.
  - Files: `frontend/src/features/auth/hooks/useCurrentRole.ts` : New; exported through the auth door
  - Acceptance: tests pass.
  - Completed: 2026-12-07 - built with 12 unit tests.

- [x] Task 9: Create Tenant route asks the role after a load (P0)  [ST-PLT01-010-FE-02, extended for CD-15]
  - Tests first: `CreateTenantRoute.test.tsx` (3 new) and `tenant-create.spec.ts` (3 new browser tests).
  - Files: `frontend/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx`
  - Acceptance: nothing is shown until the lookup answers; viewer sees the sentence; 401 opens Session ended; a server not reached keeps the old behaviour (form, the server decides).
  - Completed: 2026-12-07 - done.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S71, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing: backend 2894 passed, 2 skipped, 3 xfailed; Vitest 305; Playwright 69 passed + 2 known failures + 1 skipped; lint, structure, typecheck, gates, npm audit clean.
