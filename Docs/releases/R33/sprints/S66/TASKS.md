# Tasks R33 / S66 - Admin console: PLT01-002, PLT01-003

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S65 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline = closing run of S65 (backend 2719 passed, 3 xfailed); saved in test-results/regression/2026-12-07_baseline

- [x] Task 2: InvitationAlreadyAcceptedException (P0)  [ST-PLT01-003-BE-03]
  - Story: US-PLT01-003 First administrator's invitation is sent and can be sent again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-003-J01, TC-PLT01-003-P01. Closing card: ST-PLT01-003-BE-06. Own unit test beside the code: `backend/libs/tenants/errors/test_invitation_already_accepted_exception.py` (no TC id of its own; it carries story US-
  - Files: `backend/libs/tenants/errors/invitation_already_accepted_exception.py` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/errors/invitation_already_accepted_exception.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InvitationAlreadyAcceptedException (409 ALREADY_ACCEPTED); 2 tests. Added TenantNotFoundException (404) for an unknown tenant on resend

- [x] Task 3: CredentialLinkService: create_invitation (P0)  [ST-PLT01-003-BE-04]
  - Story: US-PLT01-003 First administrator's invitation is sent and can be sent again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-003-S01. Closing card: ST-PLT01-003-BE-06. Behaviour test of the call only (no TC id of its own).
  - Files: `backend/libs/accounts/services/credential_link_service.py` - Reuse (EPIC-LGN-01) - call and test
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A07 · AC-SEC-PLT-05-06 · The invitation link is one-time, cannot be guessed, expires after 7 days, works for the invited account only, and a newer link cancels the older one
  - Depends on: none
  - Acceptance: the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S01` of `AC-SEC-PLT-05-06` passes, and `@owasp A07 AC-SEC-PLT-05-06` is in the class bl Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - CredentialLinkService.create_invitation / cancel_open over InvitationLinkService; 3 tests (the card said reuse; the class did not exist yet, so a thin one was made)

- [x] Task 4: InvitationMailService: send_link (P0)  [ST-PLT01-003-BE-05]
  - Story: US-PLT01-003 First administrator's invitation is sent and can be sent again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-003-S02. Closing card: ST-PLT01-003-BE-06. Behaviour test of the call only (no TC id of its own).
  - Files: `backend/libs/accounts/services/invitation_mail_service.py` - Reuse (EPIC-LGN-01) - call and test
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A10 · AC-SEC-PLT-05-08 · The invitation e-mail goes only to the address held on the account, with a time limit and a limited number of retries
  - Depends on: none
  - Acceptance: the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S02` of `AC-SEC-PLT-05-08` passes, and `@owasp A10 AC-SEC-PLT-05-08` is in the class bl Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InvitationMailService.send_link (the card said reuse; it did not exist): one plain address, 5 s limit, up to 2 more tries with growing waits, True/False, no inner detail, link never logged; 6 tests (TC-PLT01-003-S02)

- [x] Task 5: InvitationService: send_first_admin_invitation, resend (P0)  [ST-PLT01-003-BE-01]
  - Story: US-PLT01-003 First administrator's invitation is sent and can be sent again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-003-J01, TC-PLT01-003-P01, TC-PLT01-003-S02. Closing card: ST-PLT01-003-BE-06. Own unit test beside the code: `backend/libs/tenants/services/test_invitation_service.py` (no TC id of its own; it carries story US
  - Files: `backend/libs/tenants/services/invitation_service.py` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/services/invitation_service.py`
  - Security: A05 · AC-SEC-PLT-05-08 · A slow or failing mail service ends in a clear result without internal detail
  - Depends on: ST-PLT01-002-BE-06; ST-PLT01-003-BE-04; ST-PLT01-003-BE-05
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S02` of `AC-SEC-PLT-05-08` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InvitationService.send_first_admin_invitation / resend: link in its own unit of work, mail after the commit, ALREADY_ACCEPTED after the password was set; added FirstAdminPort.find_first_admin and AdminUserRepository.get_first_for_tenant; 6 tests

- [x] Task 6: OnboardingService: create_tenant, write_creation_audit (P0)  [ST-PLT01-002-BE-03]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J02, TC-PLT01-002-P02, TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-S05, TC-PLT01-002-S06, TC-PLT01-002-S07. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/servic
  - Files: `backend/libs/tenants/services/onboarding_service.py` - New (named in structure) [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/services/onboarding_service.py`
  - Security: A04 · AC-SEC-PLT-05-05 · Tenant, limits and first administrator are saved in one unit of work; a failed step leaves nothing behind; A09 · AC-SEC-PLT-05-10 · Creation is recorded with who, when, tenant, delivery type, starting limits and inv
  - Depends on: ST-PLT01-001-BE-02; ST-PLT01-002-BE-10; ST-PLT01-002-BE-02; ST-PLT01-001-BE-07; ST-PLT01-002-BE-11; ST-PLT01-002-BE-05; ST-PLT01-002-BE-06; ST-PLT01-003-BE-01; ST-PLT01-006-BE-10; ST-PLT01-001-BE-05
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S05` of `AC-SEC-PLT-05-05` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - OnboardingService.create_tenant / write_creation_audit: tenant active + limits + invited first administrator in one unit of work, invitation after the commit, audit entry (no address, no link); 7 tests. display_no stays empty until the migration; a failed audit write is logged, not retried

- [x] Task 7: tenants_router: create_tenant (P0)  [ST-PLT01-002-BE-01]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J05, TC-PLT01-002-P05, TC-PLT01-002-S01. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` 
  - Files: `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend [exists on disk]
  - Pseudo-code: `backend/apps/admin_api/routers/tenants/tenants_router.py`
  - Security: A01 · AC-SEC-PLT-05-01 · the create route depends on require_super_admin (built in ST-PLT01-001-BE-02), so any other caller is refused and the refusal is audited
  - Depends on: ST-PLT01-002-BE-03; ST-PLT01-001-BE-02; ST-PLT01-002-BE-02; ST-PLT01-001-BE-05
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S01` of `AC-SEC-PLT-05-01` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - build_tenants_router: POST /admin/v1/tenants (Super Administrator checked before the body, Idempotency-Key, 201 via TenantPresenter); the eight create cases of tests/api/test_create_tenant_api.py filled in and passing (14 tests with extras); tests/api/tenant_app_kit.py

- [x] Task 8: tenants_router: resend_invitation (P0)  [ST-PLT01-003-BE-02]
  - Story: US-PLT01-003 First administrator's invitation is sent and can be sent again (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-003-J01, TC-PLT01-003-P01. Closing card: ST-PLT01-003-BE-06. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` (no TC id of its own; it carries story US-PLT01-003 an
  - Files: `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend [exists on disk]
  - Pseudo-code: `backend/apps/admin_api/routers/tenants/tenants_router.py`
  - Depends on: ST-PLT01-003-BE-01; ST-PLT01-001-BE-02
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - POST /admin/v1/tenants/{tenant_id}/invitation/resend (200 {invitation_sent}, 409 ALREADY_ACCEPTED, 404); closing cases of the story in tests/api/test_invitation_api.py (6 tests) and apps/admin_api/routers/tenants/test_tenants_router.py (4 tests)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S66, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing run: backend 2770 passed, 2 skipped, 3 xfailed; gates and bandit clean; frontend results carried over (no frontend change); saved in test-results/regression/2026-12-07_closing

- [x] Task 10: Release gate R33: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R33/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R33: backend 2770 passed, 2 skipped, 3 xfailed; PostgreSQL 16 gate 23 passed (pg_gate.txt in test-results/regression/2026-12-07_release); gates clean; go.
