# Sub-tasks US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-002. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-002 - Platform administrator creates a tenant with limits and a first administrator (BE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 12: 002-BE-01 to 002-BE-12 |
| Acceptance criteria | 12 (7 security) |
| Contracts used | C-PLT01-02 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-002-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-002-01 | AC-PLT-05-03 | Given a required field is empty or wrong, when the create call is sent, then the answer is a validation error that names every wrong field, and the tenant is not created. | TC-PLT01-002-J01 | TC-PLT01-002-P01 | ST-PLT01-002-BE-02; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-02 | AC-PLT-05-04 | Given a short code already used by another tenant, when the create call is sent, then the answer names that tenant and asks for another code; nothing is created (workflow W1). | TC-PLT01-002-J02 | TC-PLT01-002-P02 | ST-PLT01-002-BE-03, ST-PLT01-002-BE-08; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-03 | AC-PLT-05-05 | Given valid values, when the create call is sent, then the tenant is created with the limits entered, the server issues a unique tenant identifier, creates the first administrator and sends the one-time invitation (valid 7 days) to the e-mail entered. | TC-PLT01-002-J03 | TC-PLT01-002-P03 | ST-PLT01-002-BE-01, ST-PLT01-002-BE-03, ST-PLT01-002-BE-04, ST-PLT01-002-BE-05, ST-PLT01-002-BE-06, ST-PLT01-002-BE-07, ST-PLT01-002-BE-09; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-04 | AC-PLT-05-10 | Given the starting limits, when they are saved, then they can be changed later on Tenant Limits and Features, and the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT01-002-J04 | TC-PLT01-002-P04 | ST-PLT01-002-BE-04, ST-PLT01-002-BE-05, ST-PLT01-002-BE-09; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-05 | AC-PLT-05-11 | Given a View-only Support user, when they send a create call directly, then it is refused (decision P-D7). | TC-PLT01-002-J05 | TC-PLT01-002-P05 | ST-PLT01-002-BE-01; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-06 | AC-SEC-PLT-05-01 | Given a user who is not a Platform Super Administrator, when they call create tenant directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT01-002-S01 (security suite) | - | ST-PLT01-002-BE-01; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-07 | AC-SEC-PLT-05-02 | Given a company name, contact, e-mail, short code, limits, deployment type or region with a wrong type, length, format or range (short code not letters and digits or longer than 8; limits not whole positive numbers; a region not on the list; a region sent for an on-premise tenant), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-PLT01-002-S02 (security suite) | - | ST-PLT01-002-BE-02; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-08 | AC-SEC-PLT-05-03 | Given hostile strings (quote, comment, markup) in any field, when they are saved, then they are kept as plain text, no query is altered, and they show as text in the list, on the result page and in the invitation. | TC-PLT01-002-S03 (security suite) | - | ST-PLT01-002-BE-02; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-09 | AC-SEC-PLT-05-04 | Given Create tenant sent twice (double click, retry, replay), when the second arrives, then it has no second effect: one tenant, one first administrator, one invitation; and when two requests with the same short code arrive together, only one succeeds. | TC-PLT01-002-S04 (security suite) | - | ST-PLT01-002-BE-10; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-10 | AC-SEC-PLT-05-05 | Given a creation in which a step fails (for example the first administrator cannot be created), when the failure happens, then the tenant and its limits are not left behind half-created and the administrator gets the standard error. | TC-PLT01-002-S05 (security suite) | - | ST-PLT01-002-BE-03; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-11 | AC-SEC-PLT-05-07 | Given the first administrator's name and e-mail, when they are stored, shown or logged, then they are shown only to platform roles and are masked or left out of logs; the invitation e-mail holds no password or secret. | TC-PLT01-002-S06 (security suite) | - | ST-PLT01-002-BE-03; tests in ST-PLT01-002-BE-12 |
| AC-US-PLT01-002-12 | AC-SEC-PLT-05-10 | Given a tenant is created, when the action is complete, then an entry with who, when, the tenant identifier, the delivery type, the starting limits and the invitation result is written. | TC-PLT01-002-S07 (security suite) | - | ST-PLT01-002-BE-03; tests in ST-PLT01-002-BE-12 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Session guard `session_dependency.py` | EPIC-LGN-01 over SessionAuthenticationService (EPIC-SEC-01) | Test fixture signing a fake platform session |
| Standard failure body, exception handler, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, TenantScopeService | EPIC-SEC-01 | In-memory fakes in `tests/` only |
| `UserService.create_invited_user`, `CredentialLinkService.create_invitation`, `InvitationMailService.send_link` | EPIC-LGN-01 | `FakeFirstAdmin` in tests; the port keeps the rest unchanged |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-002-BE-12 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-002-BE-04 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04 | TenantLimitsModel |
| 3 | ST-PLT01-002-BE-08 | TC-PLT01-002-J02, TC-PLT01-002-P02 | ShortCodeInUseException |
| 4 | ST-PLT01-002-BE-09 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04 | TenantSettings.reason_min, TenantSettings.reason_max, TenantSettings.short_code_max ... |
| 5 | ST-PLT01-002-BE-06 | TC-PLT01-002-J03, TC-PLT01-002-P03 | FirstAdminPort.create_first_admin, FirstAdminPort.issue_invitation, FirstAdminPort.cancel_open_invitations ... |
| 6 | ST-PLT01-002-BE-05 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04 | TenantLimitsRepository.create |
| 7 | ST-PLT01-002-BE-02 | TC-PLT01-002-J01, TC-PLT01-002-P01, TC-PLT01-002-S02, TC-PLT01-002-S03 | CreateTenantSchema.validate_short_code, CreateTenantSchema.validate_region_rule, CreateTenantSchema.validate_limits ... |
| 8 | ST-PLT01-002-BE-03 | TC-PLT01-002-J02, TC-PLT01-002-P02, TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-S05, TC-PLT01-002-S06, TC-PLT01-002-S07 | OnboardingService.create_tenant, OnboardingService.write_creation_audit |
| 9 | ST-PLT01-002-BE-07 | TC-PLT01-002-J03, TC-PLT01-002-P03 | FirstAdminAdapter.create_first_admin, FirstAdminAdapter.issue_invitation, FirstAdminAdapter.cancel_open_invitations ... |
| 10 | ST-PLT01-002-BE-01 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J05, TC-PLT01-002-P05, TC-PLT01-002-S01 | tenants_router.create_tenant |
| 11 | ST-PLT01-002-BE-10 | TC-PLT01-002-S04 | IdempotencyGuard.run_once |
| 12 | ST-PLT01-002-BE-11 | unit test beside the code | UnitOfWork.run |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-002-BE-01 tenants_router: create_tenant

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend [exists on disk] |
| Classes and methods | tenants_router: create_tenant |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/tenants_router.py` with the route function(s) tenants_router.create_tenant. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 1: Guard: Super Administrator only; any other caller is refused and logged (control step for AC-SEC-PLT-05-01).<br>- LLD S2, steps of OnboardingService.create_tenant, step 2: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-05-04).<br>- LLD S2, steps of OnboardingService.create_tenant, step 3: Validate every field and return all wrong fields together; region required for cloud-hosted and absent for on-premise; strip line breaks from the e-mail (control steps for AC-SEC-PLT-05-02, 05-03).<br>- LLD S2, steps of OnboardingService.create_tenant, step 4: Check the short code case-insensitively against every tenant, Offboarded ones included; the unique index closes the race of two calls at once (control step for AC-SEC-PLT-05-04).<br>- LLD S2, steps of OnboardingService.create_tenant, step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05).<br>- LLD S2, steps of OnboardingService.create_tenant, step 6: After the commit ask for the invitation; a mail failure does not undo the tenant, `invitation_sent` is false.<br>- LLD S2, steps of OnboardingService.create_tenant, step 7: Write the audit entry: who, when, tenant, delivery type, starting limits, invitation result (control step for AC-SEC-PLT-05-10). Answer 201 with the presenter shape. |
| Depends on | ST-PLT01-002-BE-03 (OnboardingService); ST-PLT01-001-BE-02 (platform_role_dependency); ST-PLT01-002-BE-02 (CreateTenantSchema); ST-PLT01-001-BE-05 (TenantPresenter) |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J05, TC-PLT01-002-P05, TC-PLT01-002-S01. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-05-01 · the create route depends on require_super_admin (built in ST-PLT01-001-BE-02), so any other caller is refused and the refusal is audited |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S01` of `AC-SEC-PLT-05-01` passes, and `@owasp A01 AC-SEC-PLT-05-01` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-02 CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py` - New [not on disk yet] |
| Classes and methods | CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits, validate_admin_email, validate_text |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py` with CreateTenantSchema.validate_short_code, CreateTenantSchema.validate_region_rule, CreateTenantSchema.validate_limits, CreateTenantSchema.validate_admin_email, CreateTenantSchema.validate_text. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong.<br>2. Refusals use the failure code INVALID_REQUEST (DR-16) and name every wrong field.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 3: Validate every field and return all wrong fields together; region required for cloud-hosted and absent for on-premise; strip line breaks from the e-mail (control steps for AC-SEC-PLT-05-02, 05-03). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J01, TC-PLT01-002-P01, TC-PLT01-002-S02, TC-PLT01-002-S03. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_create_tenant_schema.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-05-02 · Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved<br>A03 · AC-SEC-PLT-05-08 · Line breaks are removed from the administrator e-mail before it is used in a header, subject or log line<br>A03 · AC-SEC-PLT-05-03 · validate_text keeps hostile strings (quote, comment, markup) as plain text; the parameterised insert is ST-PLT01-001-BE-07 |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S02` of `AC-SEC-PLT-05-02` passes, and `@owasp A03 AC-SEC-PLT-05-02` is in the class block of the pseudo-code; the security test `TC-PLT01-003-S02` of `AC-SEC-PLT-05-08` (kept in the document of its own story) passes, and `@owasp A03 AC-SEC-PLT-05-08` is in the class block of the pseudo-code; the security test `TC-PLT01-002-S03` of `AC-SEC-PLT-05-03` passes, and `@owasp A03 AC-SEC-PLT-05-03` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-03 OnboardingService: create_tenant, write_creation_audit

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/tenants/services/onboarding_service.py` - New (named in structure) [not on disk yet] |
| Classes and methods | OnboardingService: create_tenant, write_creation_audit |
| What to do | 1. Create `backend/libs/tenants/services/onboarding_service.py` with OnboardingService.create_tenant, OnboardingService.write_creation_audit. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 1: Guard: Super Administrator only; any other caller is refused and logged (control step for AC-SEC-PLT-05-01).<br>- LLD S2, steps of OnboardingService.create_tenant, step 2: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-05-04).<br>- LLD S2, steps of OnboardingService.create_tenant, step 3: Validate every field and return all wrong fields together; region required for cloud-hosted and absent for on-premise; strip line breaks from the e-mail (control steps for AC-SEC-PLT-05-02, 05-03).<br>- LLD S2, steps of OnboardingService.create_tenant, step 4: Check the short code case-insensitively against every tenant, Offboarded ones included; the unique index closes the race of two calls at once (control step for AC-SEC-PLT-05-04).<br>- LLD S2, steps of OnboardingService.create_tenant, step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05).<br>- LLD S2, steps of OnboardingService.create_tenant, step 6: After the commit ask for the invitation; a mail failure does not undo the tenant, `invitation_sent` is false.<br>- LLD S2, steps of OnboardingService.create_tenant, step 7: Write the audit entry: who, when, tenant, delivery type, starting limits, invitation result (control step for AC-SEC-PLT-05-10). Answer 201 with the presenter shape. |
| Depends on | ST-PLT01-001-BE-02 (platform_role_dependency); ST-PLT01-002-BE-10 (Reuse IdempotencyGuard (EPIC-SEC-01)); ST-PLT01-002-BE-02 (CreateTenantSchema); ST-PLT01-001-BE-07 (TenantRepository); ST-PLT01-002-BE-11 (Reuse UnitOfWork (EPIC-SEC-01)); ST-PLT01-002-BE-05 (TenantLimitsRepository); ST-PLT01-002-BE-06 (FirstAdminPort); ST-PLT01-003-BE-01 (InvitationService); ST-PLT01-006-BE-10 (Reuse AuditService (EPIC-SEC-01)); ST-PLT01-001-BE-05 (TenantPresenter) |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J02, TC-PLT01-002-P02, TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-S05, TC-PLT01-002-S06, TC-PLT01-002-S07. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/services/test_onboarding_service.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)'. When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-05-05 · Tenant, limits and first administrator are saved in one unit of work; a failed step leaves nothing behind<br>A09 · AC-SEC-PLT-05-10 · Creation is recorded with who, when, tenant, delivery type, starting limits and invitation result<br>A02 · AC-SEC-PLT-05-07 · the answer is shaped by TenantPresenter.present_created (ST-PLT01-001-BE-05) and the first administrator's name and e-mail stay out of logs |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S05` of `AC-SEC-PLT-05-05` passes, and `@owasp A04 AC-SEC-PLT-05-05` is in the class block of the pseudo-code; the security test `TC-PLT01-002-S07` of `AC-SEC-PLT-05-10` passes, and `@owasp A09 AC-SEC-PLT-05-10` is in the class block of the pseudo-code; the security test `TC-PLT01-002-S06` of `AC-SEC-PLT-05-07` passes, and `@owasp A02 AC-SEC-PLT-05-07` is in the class block of the pseudo-code. |
| Prevention checks | Rollback test: `test_rollback_when_first_admin_fails` makes the first-administrator step fail and shows the tenant and its limits are not left behind (S of AC-SEC-PLT-05-05). Date rule: not applicable (the 7-day expiry belongs to EPIC-LGN-01). Branch table, path identifier, credential, late call: not applicable. |

### ST-PLT01-002-BE-04 TenantLimitsModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/models/tenant_limits_model.py` - New [not on disk yet] |
| Classes and methods | TenantLimitsModel (EPIC-PLT-02 adds the version column) |
| What to do | 1. Create `backend/libs/tenants/models/tenant_limits_model.py` with TenantLimitsModel: the table columns as the data section of the LLD lists them.<br>2. LLD note: EPIC-PLT-02 adds the version column. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/models/test_tenant_limits_model.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-05 TenantLimitsRepository: create

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/repositories/tenant_limits/` - New [not on disk yet] |
| Classes and methods | TenantLimitsRepository: create (contract.py, database.py, __init__.py; EPIC-PLT-02 extends) |
| What to do | 1. Create the repository folder `backend/libs/tenants/repositories/tenant_limits/` (contract.py, database.py, __init__.py) with TenantLimitsRepository.create. Bound parameters only; no string-built query.<br>2. LLD note: contract.py, database.py, __init__.py; EPIC-PLT-02 extends.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05). |
| Depends on | ST-PLT01-002-BE-04 (tenant_limits_model.py) |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/repositories/tenant_limits/test_repository.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-06 FirstAdminPort: create_first_admin, issue_invitation, cancel_open_invitations ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/first_admin_port.py` - New [not on disk yet] |
| Classes and methods | FirstAdminPort: create_first_admin, issue_invitation, cancel_open_invitations, invitation_state |
| What to do | 1. Create `backend/libs/tenants/ports/first_admin_port.py` with FirstAdminPort.create_first_admin, FirstAdminPort.issue_invitation, FirstAdminPort.cancel_open_invitations, FirstAdminPort.invitation_state as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05).<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 1: Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06).<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 4: Resend: refuse with ALREADY_ACCEPTED when the password was already set. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/ports/test_first_admin_port.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class); LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-07 FirstAdminAdapter: create_first_admin, issue_invitation, cancel_open_invitations ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/utils/first_admin_adapter_util.py` - New [not on disk yet] |
| Classes and methods | FirstAdminAdapter: create_first_admin, issue_invitation, cancel_open_invitations, invitation_state (calls UserService.create_invited_user and CredentialLinkService.create_invitation (EPIC-LGN-01)) |
| What to do | 1. Create `backend/apps/admin_api/utils/first_admin_adapter_util.py` with FirstAdminAdapter.create_first_admin, FirstAdminAdapter.issue_invitation, FirstAdminAdapter.cancel_open_invitations, FirstAdminAdapter.invitation_state. The app wires the library port to the other library here (the app may import several libs).<br>2. LLD note: calls UserService.create_invited_user and CredentialLinkService.create_invitation (EPIC-LGN-01).<br>3. The first administrator is a row of `admin_users` with status invited and no password; the `admin_users.status` column is added by the register (DR-12). The link is a row of `auth_links` with purpose invitation (DR-04, EPIC-LGN-01).<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of InvitationService.send_first_admin_invitation and resend, step 1: Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/apps/admin_api/utils/test_first_admin_adapter_util.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: InvitationService.send_first_admin_invitation and resend (US-PLT01-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A02 · AC-SEC-PLT-05-06 · The Super Administrator never sees the invitation link; the account side keeps only its hash |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-003-S01` of `AC-SEC-PLT-05-06` (kept in the document of its own story) passes, and `@owasp A02 AC-SEC-PLT-05-06` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-08 ShortCodeInUseException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/short_code_in_use_exception.py` - New [not on disk yet] |
| Classes and methods | ShortCodeInUseException (409 names the other tenant) |
| What to do | 1. Create `backend/libs/tenants/errors/short_code_in_use_exception.py` with ShortCodeInUseException. It carries the code the standard failure body shows; no internal detail in the message.<br>2. LLD note: 409 names the other tenant.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 4: Check the short code case-insensitively against every tenant, Offboarded ones included; the unique index closes the race of two calls at once (control step for AC-SEC-PLT-05-04). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J02, TC-PLT01-002-P02. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/libs/tenants/errors/test_short_code_in_use_exception.py` (no TC id of its own; it carries story US-PLT01-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-09 TenantSettings: reason_min, reason_max, short_code_max ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/tenants.py` - New (structure 2.3 names config/) [not on disk yet] |
| Classes and methods | TenantSettings: reason_min, reason_max, short_code_max, usage_retention_months, region_values (usage_retention_months 12 is Suggested (P-D5, Q-016)) |
| What to do | 1. Create `backend/config/tenants.py` with TenantSettings.reason_min, TenantSettings.reason_max, TenantSettings.short_code_max, TenantSettings.usage_retention_months, TenantSettings.region_values. Values come from the environment; the defaults named in the LLD are Suggested.<br>2. LLD note: usage_retention_months 12 is Suggested (P-D5, Q-016). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04. Closing card: ST-PLT01-002-BE-12. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-10 IdempotencyGuard: run_once

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/idempotency_service.py` - Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | IdempotencyGuard: run_once (Idempotency-Key header; same key returns the first result) |
| What to do | 1. Do not rebuild IdempotencyGuard: it is made by EPIC-SEC-01. This card uses IdempotencyGuard.run_once in OnboardingService.create_tenant, LifecycleService.apply_step, OffboardService.offboard and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: Idempotency-Key header; same key returns the first result.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 2: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-05-04).<br>- LLD S3, steps of LifecycleService.apply_step, step 1: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-04-03).<br>- LLD S4, steps of OffboardService.offboard, step 1: Role, identifier format, Idempotency-Key (as in apply_step). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-002-S04. Closing card: ST-PLT01-002-BE-12. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class); LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class); LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-05-04 · A repeated create, suspend or offboard has no second effect: one tenant, one status change, one record, one deletion run<br>A04 · AC-SEC-PLT-04-03 · A suspend or offboard sent twice is one change and one record; the dialog also sends one request |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S04` of `AC-SEC-PLT-05-04` passes, and `@owasp A04 AC-SEC-PLT-05-04` is in the class block of the pseudo-code; the security test `TC-PLT01-006-S02` of `AC-SEC-PLT-04-03` (kept in the document of its own story) passes, and `@owasp A04 AC-SEC-PLT-04-03` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-11 UnitOfWork: run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/database/services/unit_of_work_service.py` - Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | UnitOfWork: run (one commit or one rollback) |
| What to do | 1. Do not rebuild UnitOfWork: it is made by EPIC-SEC-01. This card uses UnitOfWork.run in OnboardingService.create_tenant, LifecycleService.apply_step, OffboardService.offboard and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: one commit or one rollback.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05).<br>- LLD S3, steps of LifecycleService.apply_step, step 5: In one unit of work change the status and write the entry with who, what, when, tenant, old and new status, reason and result (control step for AC-SEC-PLT-04-10).<br>- LLD S4, steps of OffboardService.offboard, step 4: In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-002-BE-12. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class); LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class); LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-002-BE-12 test_create_tenant_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_create_tenant_api.py` - New [not on disk yet] |
| Classes and methods | test_create_ok, test_validation_names_every_field, test_duplicate_short_code_409, test_double_send_one_tenant, test_two_same_code_race, test_rollback_when_first_admin_fails, test_view_only_refused, test_hostile_text_is_plain |
| What to do | 1. Create `backend/tests/api/test_create_tenant_api.py` with the tests: test_create_ok, test_validation_names_every_field, test_duplicate_short_code_409, test_double_send_one_tenant, test_two_same_code_race, test_rollback_when_first_admin_fails, test_view_only_refused, test_hostile_text_is_plain. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_create_ok, test_validation_names_every_field, test_duplicate_short_code_409, test_double_send_one_tenant, test_two_same_code_race, test_rollback_when_first_admin_fails, test_view_only_refused, test_hostile_text_is_plain. Test cases of the story: TC-PLT01-002-S01, TC-PLT01-002-S02, TC-PLT01-002-S03, TC-PLT01-002-S04, TC-PLT01-002-S05, TC-PLT01-002-S06, TC-PLT01-002-S07, TC-PLT01-002-J01, TC-PLT01-002-P01, TC-PLT01-002-J02, TC-PLT01-002-P02, TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04, TC-PLT01-002-J05, TC-PLT01-002-P05. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-002-BE-01 | AC-US-PLT01-002-03, AC-US-PLT01-002-05, AC-US-PLT01-002-06 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J05, TC-PLT01-002-P05, TC-PLT01-002-S01 | `backend/apps/admin_api/routers/tenants/tenants_router.py` | LLD S2 |
| ST-PLT01-002-BE-02 | AC-US-PLT01-002-01, AC-US-PLT01-002-07, AC-US-PLT01-002-08 | TC-PLT01-002-J01, TC-PLT01-002-P01, TC-PLT01-002-S02, TC-PLT01-002-S03 | `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py` | LLD S2 |
| ST-PLT01-002-BE-03 | AC-US-PLT01-002-02, AC-US-PLT01-002-03, AC-US-PLT01-002-10, AC-US-PLT01-002-11, AC-US-PLT01-002-12 | TC-PLT01-002-J02, TC-PLT01-002-P02, TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-S05, TC-PLT01-002-S06, TC-PLT01-002-S07 | `backend/libs/tenants/services/onboarding_service.py` | LLD S2 |
| ST-PLT01-002-BE-04 | AC-US-PLT01-002-03, AC-US-PLT01-002-04 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04 | `backend/libs/tenants/models/tenant_limits_model.py` | LLD S2 |
| ST-PLT01-002-BE-05 | AC-US-PLT01-002-03, AC-US-PLT01-002-04 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04 | `backend/libs/tenants/repositories/tenant_limits/` | LLD S2 |
| ST-PLT01-002-BE-06 | AC-US-PLT01-002-03 | TC-PLT01-002-J03, TC-PLT01-002-P03 | `backend/libs/tenants/ports/first_admin_port.py` | LLD S2 |
| ST-PLT01-002-BE-07 | AC-US-PLT01-002-03 | TC-PLT01-002-J03, TC-PLT01-002-P03 | `backend/apps/admin_api/utils/first_admin_adapter_util.py` | LLD S2 |
| ST-PLT01-002-BE-08 | AC-US-PLT01-002-02 | TC-PLT01-002-J02, TC-PLT01-002-P02 | `backend/libs/tenants/errors/short_code_in_use_exception.py` | LLD S2 |
| ST-PLT01-002-BE-09 | AC-US-PLT01-002-03, AC-US-PLT01-002-04 | TC-PLT01-002-J03, TC-PLT01-002-P03, TC-PLT01-002-J04, TC-PLT01-002-P04 | `backend/config/tenants.py` | LLD S2 |
| ST-PLT01-002-BE-10 | AC-US-PLT01-002-09 | TC-PLT01-002-S04 | `backend/libs/common/services/idempotency_service.py` | LLD S2 |
| ST-PLT01-002-BE-11 | - | - | `backend/libs/database/services/unit_of_work_service.py` | LLD S2 |
| ST-PLT01-002-BE-12 | - | - | `backend/tests/api/test_create_tenant_api.py` | LLD S2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT01-03: TEN-nnn display number against internal id | {blue}`display_no` column; internal id non-guessable{/blue} |  |
| 2 | TBD-PLT01-04: Meaning of an on-premise entry | {blue}Record only; no region; decide with EPIC-API-08{/blue} |  |
| 3 | TBD-PLT01-05: Form of primary contact | {blue}One text field, as the HF page{/blue} |  |
| 4 | TBD-PLT01-07: Defaults and range of starting limits | {blue}Range from `TenantSettings`; default 600{/blue} |  |
| 5 | TBD-PLT01-16: Duplicate first administrator e-mail | {blue}Refused by `FirstAdminPort`; unit of work undoes the tenant{/blue} |  |
| 6 | TBD-PLT01-18: Idempotency-Key on create tenant | {blue}Required header; Annex D to change{/blue} |  |
| 7 | The identifier format of `tenant_id` (non-guessable, apart from the TEN-nnn display number) is not stated in the LLD or the stories; the identifier pipe needs it. | {blue}Use the format of the shared identifier pipe (EPIC-SEC-01); confirm.{/blue} |  |
| 8 | The register names the audit table `audit_log` (migration 0003) and the LLD says `admin_audit_log`. | {blue}Write through AuditService only; the table name is the SEC-01 owner's.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
