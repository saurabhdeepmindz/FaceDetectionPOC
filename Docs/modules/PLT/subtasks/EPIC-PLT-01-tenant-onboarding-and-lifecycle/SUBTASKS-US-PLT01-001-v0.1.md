# Sub-tasks US-PLT01-001 Platform administrator reads the tenant list with search and status filter (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-001. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-001 - Platform administrator reads the tenant list with search and status filter (BE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 13: 001-BE-01 to 001-BE-13 |
| Acceptance criteria | 6 (1 security) |
| Contracts used | C-PLT01-01 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-001-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-001-01 | AC-PLT-04-01 | Given tenants exist, when a platform user calls the list, then every tenant is returned with name, code, delivery type, status (Active, Suspended or Offboarded) and last activity. | TC-PLT01-001-J01 | TC-PLT01-001-P01 | ST-PLT01-001-BE-01, ST-PLT01-001-BE-04, ST-PLT01-001-BE-05, ST-PLT01-001-BE-06, ST-PLT01-001-BE-07, ST-PLT01-001-BE-08, ST-PLT01-001-BE-09; tests in ST-PLT01-001-BE-13 |
| AC-US-PLT01-001-02 | AC-PLT-04-02 | Given the list, when q holds part of a name or code, or status is given, then only matching tenants are returned; when nothing matches, the answer is an empty list. | TC-PLT01-001-J02 | TC-PLT01-001-P02 | ST-PLT01-001-BE-03, ST-PLT01-001-BE-06, ST-PLT01-001-BE-07; tests in ST-PLT01-001-BE-13 |
| AC-US-PLT01-001-03 | AC-PLT-04-13 | Given a View-only Support user, when they call the list, then they can read it; the answer is the same list. | TC-PLT01-001-J03 | TC-PLT01-001-P03 | ST-PLT01-001-BE-02; tests in ST-PLT01-001-BE-13 |
| AC-US-PLT01-001-04 | AC-PLT-04-15 | {blue}Given the Last activity field, when it is returned, then it holds the time of the tenant's most recent check or sign-in. The meaning is not defined in the FRD.{/blue} | TC-PLT01-001-J04 | TC-PLT01-001-P04 | ST-PLT01-001-BE-06, ST-PLT01-001-BE-10, ST-PLT01-001-BE-11; tests in ST-PLT01-001-BE-13 |
| AC-US-PLT01-001-05 | AC-PLT-05-09 | Given a new tenant, when the list is called, then it appears with status Active. | TC-PLT01-001-J05 | TC-PLT01-001-P05 | ST-PLT01-001-BE-07, ST-PLT01-001-BE-09, ST-PLT01-001-BE-12; tests in ST-PLT01-001-BE-13 |
| AC-US-PLT01-001-06 | AC-SEC-PLT-04-09 | Given a search text or a status name that is not on the list, when it is sent, then the status is refused and the search text is treated as plain text (hostile strings do not change the query). | TC-PLT01-001-S01 (security suite) | - | ST-PLT01-001-BE-03; tests in ST-PLT01-001-BE-13 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Session guard `session_dependency.py` | EPIC-LGN-01 over SessionAuthenticationService (EPIC-SEC-01) | Test fixture signing a fake platform session |
| Standard failure body, exception handler, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, TenantScopeService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-001-BE-13 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-001-BE-12 | TC-PLT01-001-J05, TC-PLT01-001-P05 | upgrade.tenants short_code, upgrade.display_no, upgrade.delivery_type ... |
| 3 | ST-PLT01-001-BE-09 | TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J05, TC-PLT01-001-P05 | TenantStatus.ACTIVE, TenantStatus.SUSPENDED, TenantStatus.OFFBOARDED ... |
| 4 | ST-PLT01-001-BE-08 | TC-PLT01-001-J01, TC-PLT01-001-P01 | TenantModel |
| 5 | ST-PLT01-001-BE-10 | TC-PLT01-001-J04, TC-PLT01-001-P04 | LastActivityPort.last_activity_for |
| 6 | ST-PLT01-001-BE-07 | TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J05, TC-PLT01-001-P05 | TenantRepository.list_page, TenantRepository.get_by_id, TenantRepository.get_by_short_code_ci ... |
| 7 | ST-PLT01-001-BE-03 | TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-S01 | TenantListQuerySchema.validate_q, TenantListQuerySchema.validate_status |
| 8 | ST-PLT01-001-BE-04 | TC-PLT01-001-J01, TC-PLT01-001-P01 | TenantListItemSchema.model_validate |
| 9 | ST-PLT01-001-BE-05 | TC-PLT01-001-J01, TC-PLT01-001-P01 | TenantPresenter.present_list_item, TenantPresenter.present_created |
| 10 | ST-PLT01-001-BE-06 | TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J04, TC-PLT01-001-P04 | TenantListService.list_tenants |
| 11 | ST-PLT01-001-BE-11 | TC-PLT01-001-J04, TC-PLT01-001-P04 | LastActivityAdapter.last_activity_for, KeyCacheAdapter.clear_tenant, TenantDataRemovalAdapter.delete_all_for_tenant |
| 12 | ST-PLT01-001-BE-02 | TC-PLT01-001-J03, TC-PLT01-001-P03 | platform_role_dependency.require_platform_read, platform_role_dependency.require_super_admin |
| 13 | ST-PLT01-001-BE-01 | TC-PLT01-001-J01, TC-PLT01-001-P01 | tenants_router.list_tenants |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-001-BE-01 tenants_router: list_tenants

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend (skeleton exists, no route yet) [exists on disk] |
| Classes and methods | tenants_router: list_tenants |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/tenants_router.py` with the route function(s) tenants_router.list_tenants. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 1: Guard has checked a platform session; Super Administrator and View-only Support may read.<br>- LLD S1, steps of TenantListService.list_tenants, step 2: Check q (0 to 100 characters, plain text) and status (one of three); refuse naming the field (control step for AC-SEC-PLT-04-09).<br>- LLD S1, steps of TenantListService.list_tenants, step 3: Read one page with bound parameters: q matches name, display code and short code; the cursor is opaque.<br>- LLD S1, steps of TenantListService.list_tenants, step 4: Join the last activity of each tenant; a missing value is shown as empty until the source exists.<br>- LLD S1, steps of TenantListService.list_tenants, step 5: Shape each item; an Offboarded tenant carries `data_deleted`; internal values are left out. |
| Depends on | ST-PLT01-001-BE-06 (TenantListService); ST-PLT01-001-BE-02 (platform_role_dependency); ST-PLT01-001-BE-03 (TenantListQuerySchema); ST-PLT01-001-BE-05 (TenantPresenter) |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-02 platform_role_dependency: require_platform_read, require_super_admin

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/platform_role_dependency.py` - New (reuses libs/access) [not on disk yet] |
| Classes and methods | platform_role_dependency: require_platform_read, require_super_admin (thin: calls RolePermissionPolicy.authorize (EPIC-SEC-01) and writes the refusal audit entry) |
| What to do | 1. Create `backend/apps/admin_api/dependencies/platform_role_dependency.py` with platform_role_dependency.require_platform_read, platform_role_dependency.require_super_admin. A thin function: call the platform class, return or refuse; no business rule.<br>2. LLD note: thin: calls RolePermissionPolicy.authorize (EPIC-SEC-01) and writes the refusal audit entry.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 1: Guard has checked a platform session; Super Administrator and View-only Support may read.<br>- LLD S2, steps of OnboardingService.create_tenant, step 1: Guard: Super Administrator only; any other caller is refused and logged (control step for AC-SEC-PLT-05-01).<br>- LLD S4, steps of OffboardService.offboard, step 1: Role, identifier format, Idempotency-Key (as in apply_step). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J03, TC-PLT01-001-P03. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/dependencies/test_platform_role_dependency.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)' (steps that call this class); LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class); LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-05-01 · Only a Platform Super Administrator may create, suspend, reactivate or offboard; any other caller is refused on the server and the refusal is written to the audit log<br>A01 · AC-SEC-PLT-04-01 · The same guard on suspend and reactivate; hiding the buttons is not the control |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S01` of `AC-SEC-PLT-05-01` (kept in the document of its own story) passes, and `@owasp A01 AC-SEC-PLT-05-01` is in the class block of the pseudo-code; the security test `TC-PLT01-004-S01` of `AC-SEC-PLT-04-01` (kept in the document of its own story) passes, and `@owasp A01 AC-SEC-PLT-04-01` is in the class block of the pseudo-code. |
| Prevention checks | Branch table: no session -> 401 (test S of AC-SEC-PLT-05-01, case no session); wrong role -> 403 plus audit entry (case View-only Support, case tenant role); lookup error -> 500 standard body; a call that arrives late after the session ended -> refused as 401. Each branch has its own test id in the security pack ST-PLT01-014-IN-03. Date rule, rollback, credential: not applicable. |

### ST-PLT01-001-BE-03 TenantListQuerySchema: validate_q, validate_status

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/tenant_list_query_schema.py` - New [not on disk yet] |
| Classes and methods | TenantListQuerySchema: validate_q, validate_status |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/tenant_list_query_schema.py` with TenantListQuerySchema.validate_q, TenantListQuerySchema.validate_status. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong.<br>2. Refusals use the failure code INVALID_REQUEST (DR-16).<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 2: Check q (0 to 100 characters, plain text) and status (one of three); refuse naming the field (control step for AC-SEC-PLT-04-09). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-S01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_tenant_list_query_schema.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-04-09 · Search text and status are checked; search text is plain text and bound as a parameter |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-001-S01` of `AC-SEC-PLT-04-09` passes, and `@owasp A03 AC-SEC-PLT-04-09` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-04 TenantListItemSchema: model_validate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/tenant_list_response_schema.py` - New [not on disk yet] |
| Classes and methods | TenantListItemSchema: model_validate |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/tenant_list_response_schema.py` with TenantListItemSchema.model_validate. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_tenant_list_response_schema.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-05 TenantPresenter: present_list_item, present_created

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` - New [not on disk yet] |
| Classes and methods | TenantPresenter: present_list_item, present_created (no internal id, no hash; present_created is used by story 002) |
| What to do | 1. Create `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` with TenantPresenter.present_list_item, TenantPresenter.present_created. Shape the answer for the screen; leave out internal values.<br>2. LLD note: no internal id, no hash; present_created is used by story 002.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 5: Shape each item; an Offboarded tenant carries `data_deleted`; internal values are left out.<br>- LLD S2, steps of OnboardingService.create_tenant, step 7: Write the audit entry: who, when, tenant, delivery type, starting limits, invitation result (control step for AC-SEC-PLT-05-10). Answer 201 with the presenter shape. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/presenters/tenants/test_tenant_presenter.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)' (steps that call this class); LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A02 · AC-SEC-PLT-05-07 · The first administrator's name and e-mail are shown only on the platform pages, masked or left out of logs, and the invitation holds no password |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S06` of `AC-SEC-PLT-05-07` (kept in the document of its own story) passes, and `@owasp A02 AC-SEC-PLT-05-07` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-06 TenantListService: list_tenants

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/tenant_list_service.py` - New [not on disk yet] |
| Classes and methods | TenantListService: list_tenants |
| What to do | 1. Create `backend/libs/tenants/services/tenant_list_service.py` with TenantListService.list_tenants. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 1: Guard has checked a platform session; Super Administrator and View-only Support may read.<br>- LLD S1, steps of TenantListService.list_tenants, step 2: Check q (0 to 100 characters, plain text) and status (one of three); refuse naming the field (control step for AC-SEC-PLT-04-09).<br>- LLD S1, steps of TenantListService.list_tenants, step 3: Read one page with bound parameters: q matches name, display code and short code; the cursor is opaque.<br>- LLD S1, steps of TenantListService.list_tenants, step 4: Join the last activity of each tenant; a missing value is shown as empty until the source exists.<br>- LLD S1, steps of TenantListService.list_tenants, step 5: Shape each item; an Offboarded tenant carries `data_deleted`; internal values are left out. |
| Depends on | ST-PLT01-001-BE-02 (platform_role_dependency); ST-PLT01-001-BE-03 (TenantListQuerySchema); ST-PLT01-001-BE-07 (TenantRepository); ST-PLT01-001-BE-10 (LastActivityPort); ST-PLT01-001-BE-05 (TenantPresenter) |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J04, TC-PLT01-001-P04. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/libs/tenants/services/test_tenant_list_service.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)'. When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-07 TenantRepository: list_page, get_by_id, get_by_short_code_ci ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/tenants/repositories/tenant/` - New (named in structure) [not on disk yet] |
| Classes and methods | TenantRepository: list_page, get_by_id, get_by_short_code_ci, insert, update_status (contract.py, database.py, __init__.py; bound parameters only) |
| What to do | 1. Create the repository folder `backend/libs/tenants/repositories/tenant/` (contract.py, database.py, __init__.py) with TenantRepository.list_page, TenantRepository.get_by_id, TenantRepository.get_by_short_code_ci, TenantRepository.insert, TenantRepository.update_status. Bound parameters only; no string-built query.<br>2. LLD note: contract.py, database.py, __init__.py; bound parameters only.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 3: Read one page with bound parameters: q matches name, display code and short code; the cursor is opaque.<br>- LLD S2, steps of OnboardingService.create_tenant, step 4: Check the short code case-insensitively against every tenant, Offboarded ones included; the unique index closes the race of two calls at once (control step for AC-SEC-PLT-05-04).<br>- LLD S2, steps of OnboardingService.create_tenant, step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05).<br>- LLD S3, steps of LifecycleService.apply_step, step 5: In one unit of work change the status and write the entry with who, what, when, tenant, old and new status, reason and result (control step for AC-SEC-PLT-04-10). |
| Depends on | ST-PLT01-001-BE-08 (tenant_model.py); ST-PLT01-001-BE-09 (TenantStatus) |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J05, TC-PLT01-001-P05. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/libs/tenants/repositories/tenant/test_repository.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)' (steps that call this class); LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class); LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-05-03 · Hostile strings are kept as plain text and no query is altered<br>A04 · AC-SEC-PLT-05-04 · Two creates with the same short code arrive together and only one succeeds, because of a unique case-insensitive index |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S03` of `AC-SEC-PLT-05-03` (kept in the document of its own story) passes, and `@owasp A03 AC-SEC-PLT-05-03` is in the class block of the pseudo-code; the security test `TC-PLT01-002-S04` of `AC-SEC-PLT-05-04` (kept in the document of its own story) passes, and `@owasp A04 AC-SEC-PLT-05-04` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-08 TenantModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/models/tenant_model.py` - New (named in structure) [not on disk yet] |
| Classes and methods | TenantModel |
| What to do | 1. Create `backend/libs/tenants/models/tenant_model.py` with TenantModel: the table columns as the data section of the LLD lists them. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/libs/tenants/models/test_tenant_model.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-09 TenantStatus: ACTIVE, SUSPENDED, OFFBOARDED; DeliveryType: CLOUD_HOSTED, ON_PREMISE

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/enums/tenant_status_enum.py` - New [not on disk yet] |
| Classes and methods | TenantStatus: ACTIVE, SUSPENDED, OFFBOARDED; DeliveryType: CLOUD_HOSTED, ON_PREMISE |
| What to do | 1. Create `backend/libs/tenants/enums/tenant_status_enum.py` with TenantStatus.ACTIVE, TenantStatus.SUSPENDED, TenantStatus.OFFBOARDED, DeliveryType.CLOUD_HOSTED, DeliveryType.ON_PREMISE. Values only; no logic. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J05, TC-PLT01-001-P05. Closing card: ST-PLT01-001-BE-13. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-10 LastActivityPort: last_activity_for

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/last_activity_port.py` - New [not on disk yet] |
| Classes and methods | LastActivityPort: last_activity_for (Protocol; adapter reads usage and logs) |
| What to do | 1. Create `backend/libs/tenants/ports/last_activity_port.py` with LastActivityPort.last_activity_for as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: Protocol; adapter reads usage and logs.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of TenantListService.list_tenants, step 4: Join the last activity of each tenant; a missing value is shown as empty until the source exists. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J04, TC-PLT01-001-P04. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/libs/tenants/ports/test_last_activity_port.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: TenantListService.list_tenants (US-PLT01-001)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-11 LastActivityAdapter: last_activity_for; KeyCacheAdapter: clear_tenant; TenantDataRemova...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/utils/tenant_data_adapters_util.py` - New (per DR-05; LLD says KeyCacheService owned by EPIC-SEC-01 and EPIC-API-05; removal through `libs/employees` and `libs/api_keys`) [not on disk yet] |
| Classes and methods | LastActivityAdapter: last_activity_for; KeyCacheAdapter: clear_tenant; TenantDataRemovalAdapter: delete_all_for_tenant (adapters of the ports; the app may import several libs) |
| What to do | 1. Create `backend/apps/admin_api/utils/tenant_data_adapters_util.py` with LastActivityAdapter.last_activity_for, KeyCacheAdapter.clear_tenant, TenantDataRemovalAdapter.delete_all_for_tenant. The app wires the library port to the other library here (the app may import several libs).<br>2. LLD note: adapters of the ports; the app may import several libs.<br>3. Per DR-05: KeyCacheAdapter.clear_tenant calls KeyCacheService, which EPIC-TEN-05 owns (EPIC-SEC-01 supplies only the secure token helper). TenantDataRemovalAdapter calls the deletion service of EPIC-API-07 (DR-09) and the key removal of EPIC-TEN-05 (DR-05).<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 6: After the commit clear the key cache for every key of the tenant; calls with any key are refused from the next request (control step for AC-SEC-PLT-04-06).<br>- LLD S4, steps of OffboardService.offboard, step 5: After the commit clear the key cache; templates and keys no longer exist for any role (control step for AC-SEC-PLT-04-07). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J04, TC-PLT01-001-P04. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/utils/test_tenant_data_adapters_util.py` (no TC id of its own; it carries story US-PLT01-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class); LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-04-06 · A suspended or offboarded tenant's keys are refused from the next request, including a cached key, because the cache is cleared on every status change<br>A02 · AC-SEC-PLT-04-07 · After offboarding the face templates and API keys no longer exist; no role can read them |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-006-S03` of `AC-SEC-PLT-04-06` (kept in the document of its own story) passes, and `@owasp A01 AC-SEC-PLT-04-06` is in the class block of the pseudo-code; the security test `TC-PLT01-005-S03` of `AC-SEC-PLT-04-07` (kept in the document of its own story) passes, and `@owasp A02 AC-SEC-PLT-04-07` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-001-BE-12 0006_tenant_lifecycle_and_limits.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0006_tenant_lifecycle_and_limits.py` - New (Alembic, additive) (per DR-11; LLD says `backend/migrations/versions/{rev}_plt01_tenants.py` (revision `plt01_tenants`, after base revision 0001)) [not on disk yet] |
| Classes and methods | upgrade: tenants short_code (unique, lower-case index), display_no, delivery_type, primary_contact, offboarded_at, usage_retain_until; region nullable; create tables tenant_limits and tenant_features |
| What to do | 1. Create the Alembic file `backend/migrations/versions/0006_tenant_lifecycle_and_limits.py`: upgrade: tenants short_code (unique, lower-case index), display_no, delivery_type, primary_contact, offboarded_at, usage_retain_until; region nullable; create tables tenant_limits and tenant_features (PLT-02 adds its own columns in 0007_limits_extras.py). Additive only; write the downgrade; run it against an empty and a filled database.<br>2. LLD note: unique, lower-case index.<br>3. Per DR-11: Migration number and name come from the register: 0006 tenant_lifecycle_and_limits (EPIC-PLT-01). Decided 5 Dec 2026: the tables `tenant_limits` and `tenant_features` are created here, because creating a tenant writes a limits row (ST-PLT01-002-BE-05) and 0006 runs before 0007. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-001-J05, TC-PLT01-001-P05. Closing card: ST-PLT01-001-BE-13. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | upgrade and downgrade both run on an empty and on a filled database, and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the downgrade runs on a filled database. Others (branch table, date rule, path identifier, credential, late call): not applicable. |

### ST-PLT01-001-BE-13 test_tenant_list_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_tenant_list_api.py` - New [not on disk yet] |
| Classes and methods | test_list_all, test_search_plain_text, test_status_filter, test_bad_status_400, test_support_may_read, test_tenant_role_refused |
| What to do | 1. Create `backend/tests/api/test_tenant_list_api.py` with the tests: test_list_all, test_search_plain_text, test_status_filter, test_bad_status_400, test_support_may_read, test_tenant_role_refused. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_list_all, test_search_plain_text, test_status_filter, test_bad_status_400, test_support_may_read, test_tenant_role_refused. Test cases of the story: TC-PLT01-001-S01, TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J03, TC-PLT01-001-P03, TC-PLT01-001-J04, TC-PLT01-001-P04, TC-PLT01-001-J05, TC-PLT01-001-P05. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-001-BE-01 | AC-US-PLT01-001-01 | TC-PLT01-001-J01, TC-PLT01-001-P01 | `backend/apps/admin_api/routers/tenants/tenants_router.py` | LLD S1 |
| ST-PLT01-001-BE-02 | AC-US-PLT01-001-03 | TC-PLT01-001-J03, TC-PLT01-001-P03 | `backend/apps/admin_api/dependencies/platform_role_dependency.py` | LLD S1 |
| ST-PLT01-001-BE-03 | AC-US-PLT01-001-02, AC-US-PLT01-001-06 | TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-S01 | `backend/apps/admin_api/schemas/tenants/tenant_list_query_schema.py` | LLD S1 |
| ST-PLT01-001-BE-04 | AC-US-PLT01-001-01 | TC-PLT01-001-J01, TC-PLT01-001-P01 | `backend/apps/admin_api/schemas/tenants/tenant_list_response_schema.py` | LLD S1 |
| ST-PLT01-001-BE-05 | AC-US-PLT01-001-01 | TC-PLT01-001-J01, TC-PLT01-001-P01 | `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` | LLD S1 |
| ST-PLT01-001-BE-06 | AC-US-PLT01-001-01, AC-US-PLT01-001-02, AC-US-PLT01-001-04 | TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J04, TC-PLT01-001-P04 | `backend/libs/tenants/services/tenant_list_service.py` | LLD S1 |
| ST-PLT01-001-BE-07 | AC-US-PLT01-001-01, AC-US-PLT01-001-02, AC-US-PLT01-001-05 | TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J05, TC-PLT01-001-P05 | `backend/libs/tenants/repositories/tenant/` | LLD S1 |
| ST-PLT01-001-BE-08 | AC-US-PLT01-001-01 | TC-PLT01-001-J01, TC-PLT01-001-P01 | `backend/libs/tenants/models/tenant_model.py` | LLD S1 |
| ST-PLT01-001-BE-09 | AC-US-PLT01-001-01, AC-US-PLT01-001-05 | TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J05, TC-PLT01-001-P05 | `backend/libs/tenants/enums/tenant_status_enum.py` | LLD S1 |
| ST-PLT01-001-BE-10 | AC-US-PLT01-001-04 | TC-PLT01-001-J04, TC-PLT01-001-P04 | `backend/libs/tenants/ports/last_activity_port.py` | LLD S1 |
| ST-PLT01-001-BE-11 | AC-US-PLT01-001-04 | TC-PLT01-001-J04, TC-PLT01-001-P04 | `backend/apps/admin_api/utils/tenant_data_adapters_util.py` | LLD S1 |
| ST-PLT01-001-BE-12 | AC-US-PLT01-001-05 | TC-PLT01-001-J05, TC-PLT01-001-P05 | `backend/migrations/versions/0006_tenant_lifecycle_and_limits.py` | LLD S1 |
| ST-PLT01-001-BE-13 | - | - | `backend/tests/api/test_tenant_list_api.py` | LLD S1 |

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
| 1 | TBD-PLT01-20: Meaning of Last activity | {blue}Time of the last check or sign-in; empty until the source exists{/blue} |  |
| 2 | ST-PLT01-001-BE-11: register DR-05 differs from the LLD. LLD says KeyCacheService owned by EPIC-SEC-01 and EPIC-API-05; removal through `libs/employees` and `libs/api_keys` | The register wins: KeyCacheAdapter.clear_tenant calls KeyCacheService, which EPIC-TEN-05 owns (EPIC-SEC-01 supplies only the secure token helper). TenantDataRemovalAdapter calls the deletion service of EPIC-API-07 (DR-09) and the key removal of EPIC-TEN-05 (DR-05). |  |
| 3 | ST-PLT01-001-BE-12: register DR-11 differs from the LLD. LLD says `backend/migrations/versions/{rev}_plt01_tenants.py` (revision `plt01_tenants`, after base revision 0001) | The register wins: Migration number and name come from the register: 0006 tenant_lifecycle_and_limits (EPIC-PLT-01). |  |
| 4 | Which migration creates `tenant_limits`? The register gives 0007 tenant_limits_and_features to EPIC-PLT-02 but 0006 (this epic) runs first and creating a tenant writes a limits row (ST-PLT01-002-BE-05). The LLD says base revision 0001 of Annex C. | Decided 5 Dec 2026: `tenant_limits` and `tenant_features` are created in 0006 (this epic, file `0006_tenant_lifecycle_and_limits.py`); 0007 (EPIC-PLT-02, `0007_limits_extras.py`) holds only PLT-02's own extra columns and tables. Alembic order stays 0006 before 0007. |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
