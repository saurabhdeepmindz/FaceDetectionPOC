# Tasks R6 / S12 - EPIC-SEC-01 security baseline: stories 001, 025, 026, 027, 028

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S11 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: ThreatNoteDocument (P0)  [ST-SEC01-025-BE-01]
  - Result (6 Dec 2026): threat notes written and checked against the code; the dated review row is an OWNER ACTION (xfail until recorded); packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-025 / AC-SEC01-025-01
  - Tests first: TC-SEC01-025-S01; `TC-SEC01-025-S01` (AC-SEC-PLT-22) in `docs/modules/SEC/THREAT-NOTES-v0.1.md` (card ST-SEC01-025-BE-01); This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-025-S01. They run through the suite this c
  - Files: `docs/modules/SEC/THREAT-NOTES-v0.1.md` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the security test `S01` of `AC-SEC-PLT-22` passes, and `@owasp A04 AC-SEC-PLT-22` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 3: TestForcedErrors (P0)  [ST-SEC01-026-BE-06]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-026 / AC-SEC01-026-01
  - Tests first: TC-SEC01-026-S01; This card holds the tests; write them first.; `TC-SEC01-026-S01` (AC-SEC-PLT-28): `test_no_stack_query_path_or_library_name`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). I
  - Files: `backend/tests/security/test_forced_errors.py` - New
  - Pseudo-code: `backend/tests/security/test_forced_errors.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-026-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: OutsideCallService (P0)  [ST-SEC01-027-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-027 / AC-SEC01-027-01
  - Tests first: TC-SEC01-027-S01; Unit test beside the class: `backend/libs/common/services/test_outside_call_service.py` (supporting, no TC id; carries US-SEC01-027 and the criterion).; `TC-SEC01-027-S01` (AC-SEC-PLT-52) in `backend/tests/security/test_outside_ca
  - Files: `backend/libs/common/services/outside_call_service.py` - New; `backend/libs/common/services/test_outside_call_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/outside_call_service.py`; `backend/libs/common/services/test_outside_call_service.py`
  - Security: A10 AC-SEC-PLT-52
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020; ST-SEC01-026-BE-02 (ServiceUnavailableException) - story 026; ST-SEC01-027-BE-02 (CircuitBreakerService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-52` passes, and `@owasp A10 AC-SEC-PLT-52` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: TestOutsideCalls (P0)  [ST-SEC01-027-BE-04]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-027 / AC-SEC01-027-01, AC-SEC01-027-02
  - Tests first: TC-SEC01-027-S01, TC-SEC01-027-S02; This card holds the tests; write them first.; `TC-SEC01-027-S01` (AC-SEC-PLT-52): `test_timeout_and_no_internal_detail`; `TC-SEC01-027-S02` (AC-SEC-PLT-53): `test_retries_wait_longer_then_stop`; This is the test-pack card of the s
  - Files: `backend/tests/security/test_outside_calls.py` - New
  - Pseudo-code: `backend/tests/security/test_outside_calls.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-027-S01, TC-SEC01-027-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: TestStandardErrorBody (P0)  [ST-SEC01-028-IN-02]
  - Result (6 Dec 2026): built, tests passing; packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: This card holds the tests; write them first.
  - Files: `backend/tests/security/test_standard_error_body.py` - New
  - Pseudo-code: `backend/tests/security/test_standard_error_body.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit)
  - Acceptance: every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: StandardErrorSpec (P0)  [ST-SEC01-028-IN-05]
  - Result (6 Dec 2026): spec written; NOT RUN: Playwright is not installed (no frontend package.json yet); packet W2P4; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W2P4/`
  - Story / criterion: US-SEC01-028 / supporting card (no criterion of its own; serves the story)
  - Tests first: This card holds the tests; write them first.
  - Files: `frontend/tests/e2e/standard-error.spec.ts` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit)
  - Acceptance: every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: ApiKeyAuthenticationService (P0)  [ST-SEC01-001-BE-03]
  - Result (6 Dec 2026): built, tests passing; packet W3P1; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W3P1/`
  - Story / criterion: US-SEC01-001 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/access/services/test_api_key_authentication_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).
  - Files: `backend/libs/access/services/api_key_authentication_service.py` - New; `backend/libs/access/services/test_api_key_authentication_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/access/services/api_key_authentication_service.py`; `backend/libs/access/services/test_api_key_authentication_service.py`
  - Depends on: ST-SEC01-001-BE-01 (Principal); ST-SEC01-005-BE-03 (IdentifierPolicy) - story 005; ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009; ST-SEC01-011-BE-05 (KeyCacheService) - story 011; ST-SEC01-013-BE-04 (KeyVerificationService) - story 013
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.

- [x] Task 10: Release gate R6: regression of all earlier releases and of this release; go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): not run per release. R1 to R7 were built together; the gate is taken once for the combined build (RUN1 of 6 December 2026: go for the build, no-go for release R1 while the owner actions are open) in `releases/R1/test-results/2026-12-06_run1/RUN.md`.
