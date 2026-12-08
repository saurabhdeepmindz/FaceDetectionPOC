# Tasks R29 / S58 - Admin console: LGN01-001, LGN01-002, LGN01-003, LGN01-006

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S57 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: AuditFieldFilter.strip_secrets (P0)  [ST-LGN01-006-BE-03]
  - Story: US-LGN01-006 Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/utils/test_audit_field_filter_util.py` (G7); test cases it helps pass: TC-LGN01-006-S01; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07.
  - Files: `backend/libs/accounts/utils/audit_field_filter_util.py` : New
  - Pseudo-code: `backend/libs/accounts/utils/audit_field_filter_util.py`
  - Security: A09 · AC-SEC-LGN-01-16 · Secret fields are stripped before an entry is written
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-006-S01 of `AC-SEC-LGN-01-16` passes, and `@owasp A09 AC-SEC-LGN-01-16` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: FailedSignInAlertRule.threshold ... (P0)  [ST-LGN01-006-BE-06]
  - Story: US-LGN01-006 Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1)
  - Tests first: Write first: `test_alert_fires_over_threshold` in `backend/tests/security/test_auth_audit.py` (and a rule test with promtool beside the rule file, Suggested); test cases it helps pass: TC-LGN01-006-S02; the cases are in the test-pack card ST-LGN01-006-BE-07.
  - Files: `deploy/monitoring/failed_sign_in_alert.rules.yml` : New (location Suggested; SEC-01 owns the monitoring tree); **Register DR-21:** Monitoring rules live in the new top-level folder deploy/monitoring/. LLD says infra/monitoring/.
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A09 · AC-SEC-LGN-01-17 · Failed sign-ins above a threshold in a short time raise an alert to the named operations owner
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-006-S02 of `AC-SEC-LGN-01-17` passes, and `@owasp A09 AC-SEC-LGN-01-17` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: AuthAuditService.record_sign_in ... (P0)  [ST-LGN01-006-BE-01]
  - Story: US-LGN01-006 Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_auth_audit_service.py` (G7); test cases it helps pass: TC-LGN01-006-S01; the API or journey cases are in the test-pack card ST-LGN01-006-BE-07.
  - Files: `backend/libs/accounts/services/auth_audit_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/auth_audit_service.py`
  - Security: A09 · AC-SEC-LGN-01-16 · Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
  - Depends on: ST-LGN01-006-BE-03; ST-LGN01-006-BE-04; ST-LGN01-006-BE-05; ST-LGN01-006-BE-06; ST-LGN01-006-BE-02
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-006-S01 of `AC-SEC-LGN-01-16` passes, and `@owasp A09 AC-SEC-LGN-01-16` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: FailedAttemptService.register_failure ... (P0)  [ST-LGN01-003-BE-01]
  - Story: US-LGN01-003 Account is locked after five wrong attempts and unlocked only by an administrator (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_failed_attempt_service.py` (G7); test cases it helps pass: TC-LGN01-003-J01, TC-LGN01-003-P01, TC-LGN01-003-J02, TC-LGN01-003-P02, TC-LGN01-003-S01; the API or journey cases are in th
  - Files: `backend/libs/accounts/services/failed_attempt_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/failed_attempt_service.py`
  - Security: A07 · AC-SEC-LGN-01-01 · The fifth wrong attempt locks the account until an administrator unlocks it; passwords and codes count together; the right values are refused while locked; the lock is audited
  - Depends on: ST-LGN01-001-BE-08; ST-LGN01-005-BE-02; ST-LGN01-003-BE-02; ST-LGN01-006-BE-01; ST-LGN01-003-BE-08
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-003-S01 of `AC-SEC-LGN-01-01` passes, and `@owasp A07 AC-SEC-LGN-01-01` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: LoginFlowService.start_sign_in ... (P0)  [ST-LGN01-001-BE-04]
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_login_flow_service.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S01; the API or journey cases are in the test-pack card ST-LGN01-001-BE-13.
  - Files: `backend/libs/accounts/services/login_flow_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/login_flow_service.py`
  - Security: A07 · AC-SEC-LGN-01-02 · A wrong username and a wrong password give the same text, status and shape; the attempts-left figure does not show whether the account exists
  - Depends on: ST-LGN01-001-BE-12; ST-LGN01-001-BE-02; ST-LGN01-001-BE-08; ST-LGN01-001-BE-11; ST-LGN01-003-BE-01; ST-LGN01-001-BE-05; ST-LGN01-001-BE-03; ST-LGN01-002-BE-13; ST-LGN01-006-BE-01; ST-LGN01-001-BE-06; ST-LGN01-001-BE-07; ST-LGN01-001-BE-09; ST-LGN01-001-BE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-001-S01 of `AC-SEC-LGN-01-02` passes, and `@owasp A07 AC-SEC-LGN-01-02` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: auth_router.login (P0)  [ST-LGN01-001-BE-01]
  - Story: US-LGN01-001 Administrator's username and password are checked (step 1) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/apps/admin_api/routers/auth/test_auth_router.py` (G7); test cases it helps pass: TC-LGN01-001-J01, TC-LGN01-001-P01, TC-LGN01-001-S02, TC-LGN01-001-S03; the API or journey cases are in the test-pack card ST-LGN0
  - Files: `backend/apps/admin_api/routers/auth/auth_router.py` : New (folder `routers/auth/` named in the epic; no file yet)
  - Pseudo-code: `backend/apps/admin_api/routers/auth/auth_router.py`
  - Depends on: ST-LGN01-001-BE-02; ST-LGN01-001-BE-03; ST-LGN01-001-BE-04; ST-LGN01-001-BE-05; ST-LGN01-001-BE-11; ST-LGN01-001-BE-12
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: CodeStepService.verify_and_sign_in ... (P0)  [ST-LGN01-002-BE-03]
  - Story: US-LGN01-002 Administrator's six-digit code is checked and the session is issued (step 2) (v0.1)
  - Tests first: Write first: unit test beside the code: `backend/libs/accounts/services/test_code_step_service.py` (G7); test cases it helps pass: TC-LGN01-002-J01, TC-LGN01-002-P01, TC-LGN01-002-J02, TC-LGN01-002-P02, TC-LGN01-002-S01; the API or journey cases are in the tes
  - Files: `backend/libs/accounts/services/code_step_service.py` : New
  - Pseudo-code: `backend/libs/accounts/services/code_step_service.py`
  - Security: A07 · AC-SEC-LGN-01-04 · A session is issued only after the right code, for both administrator roles, at every sign-in
  - Depends on: ST-LGN01-001-BE-12; ST-LGN01-001-BE-05; ST-LGN01-002-BE-02; ST-LGN01-001-BE-08; ST-LGN01-002-BE-04; ST-LGN01-002-BE-15; ST-LGN01-003-BE-01; ST-LGN01-002-BE-05; ST-LGN01-002-BE-13; ST-LGN01-002-BE-06; ST-LGN01-002-BE-07; ST-LGN01-006-BE-01; ST-LGN01-002-BE-14; ST-LGN01-002-BE-08; ST-LGN01-002-BE-09; 
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-002-S01 of `AC-SEC-LGN-01-04` passes, and `@owasp A07 AC-SEC-LGN-01-04` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S58, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R29: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R29/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.

Sprint closed 2026-12-07: all tasks done. Closing run 2614 passed, 2 skipped, 3 xfailed; PostgreSQL gate 23 passed (see test-results/summary.md).
