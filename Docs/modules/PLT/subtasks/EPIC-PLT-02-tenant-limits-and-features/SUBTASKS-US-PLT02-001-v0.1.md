# Sub-tasks US-PLT02-001 Platform user reads the limits and capabilities of a tenant (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-001. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-001 - Platform user reads the limits and capabilities of a tenant (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 9: 001-BE-01 to 001-BE-09 |
| Acceptance criteria | 2 (0 security) |
| Contracts used | C-PLT02-01 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-001-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-001-01 | AC-PLT-06-02 | Given a tenant is chosen, when the read call is made, then it returns the current request limit per minute (per API key), the monthly allowance, and the optional capabilities with their on or off state. | TC-PLT02-001-J01 | TC-PLT02-001-P01 | ST-PLT02-001-BE-01, ST-PLT02-001-BE-02, ST-PLT02-001-BE-03, ST-PLT02-001-BE-04, ST-PLT02-001-BE-05, ST-PLT02-001-BE-06, ST-PLT02-001-BE-07, ST-PLT02-001-BE-08; tests in ST-PLT02-001-BE-09 |
| AC-US-PLT02-001-02 | AC-PLT-06-14 | Given a View-only Support user, when they call the read route, then they receive the limits and features; the change route stays closed to them (US-PLT02-003). | TC-PLT02-001-J02 | TC-PLT02-001-P02 | ST-PLT02-001-BE-01, ST-PLT02-001-BE-09; tests in ST-PLT02-001-BE-09 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Session guard `session_dependency.py` and platform role guard `platform_role_dependency.py` | EPIC-LGN-01 and EPIC-PLT-01 over EPIC-SEC-01 classes | Test fixture that signs a fake platform session; no product stand-in |
| `TenantRepository`, `TenantNotFoundException`, `TenantPresenter`, `tenant_limits` folder with `create` | EPIC-PLT-01 | None needed: build order puts PLT-01 first |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-001-BE-09 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-001-BE-08 | TC-PLT02-001-J01, TC-PLT02-001-P01 | Feature.INFRARED, Feature.STANDALONE_LIVENESS |
| 3 | ST-PLT02-001-BE-07 | TC-PLT02-001-J01, TC-PLT02-001-P01 | TenantFeatureModel |
| 4 | ST-PLT02-001-BE-05 | TC-PLT02-001-J01, TC-PLT02-001-P01 | TenantLimitsRepository.get |
| 5 | ST-PLT02-001-BE-06 | TC-PLT02-001-J01, TC-PLT02-001-P01 | TenantFeaturesRepository.list_for_tenant, TenantFeaturesRepository.replace_all |
| 6 | ST-PLT02-001-BE-02 | TC-PLT02-001-J01, TC-PLT02-001-P01 | LimitsResponseSchema.model_validate |
| 7 | ST-PLT02-001-BE-03 | TC-PLT02-001-J01, TC-PLT02-001-P01 | LimitsPresenter.present |
| 8 | ST-PLT02-001-BE-04 | TC-PLT02-001-J01, TC-PLT02-001-P01 | LimitsService.read_limits, LimitsService.list_picker_tenants |
| 9 | ST-PLT02-001-BE-01 | TC-PLT02-001-J01, TC-PLT02-001-P01, TC-PLT02-001-J02, TC-PLT02-001-P02 | limits_router.get_tenant_limits |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-001-BE-01 limits_router: get_tenant_limits

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/limits_router.py` - New (named in structure 4.3) [not on disk yet] |
| Classes and methods | limits_router: get_tenant_limits |
| What to do | 1. Create the router file `backend/apps/admin_api/routers/tenants/limits_router.py` with the route function(s) limits_router.get_tenant_limits. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of LimitsService.read_limits, step 1: The guard has already checked the platform session and role (Super Administrator or View-only Support).<br>- LLD S1, steps of LimitsService.read_limits, step 2: Check that the tenant identifier has the valid format; load the tenant; refuse an unknown or Offboarded tenant with NotFound.<br>- LLD S1, steps of LimitsService.read_limits, step 3: Read limits and the switches of this tenant only.<br>- LLD S1, steps of LimitsService.read_limits, step 4: Answer with the presenter shape: name, code, status, requests_per_minute, monthly_allowance, one entry per Feature, version. |
| Depends on | ST-PLT02-003-BE-03 (Reuse platform_role_dependency (EPIC-PLT-01)); ST-PLT02-001-BE-03 (LimitsPresenter) |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01, TC-PLT02-001-J02, TC-PLT02-001-P02. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_limits_router.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LimitsService.read_limits (US-PLT02-001)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifier in the path: `tenant_id` checked by the shared identifier pipe (format first, then lookup, `test_read_unknown_or_offboarded_404`); route added to the hostile-input sweep and to the company-scope manifest. Others: not applicable. |

### ST-PLT02-001-BE-02 LimitsResponseSchema: model_validate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/limits_response_schema.py` - New [not on disk yet] |
| Classes and methods | LimitsResponseSchema: model_validate |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/limits_response_schema.py` with LimitsResponseSchema.model_validate. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_limits_response_schema.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-03 LimitsPresenter: present

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/tenants/limits_presenter.py` - New [not on disk yet] |
| Classes and methods | LimitsPresenter: present |
| What to do | 1. Create `backend/apps/admin_api/presenters/tenants/limits_presenter.py` with LimitsPresenter.present. Shape the answer for the screen; leave out internal values.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of LimitsService.read_limits, step 4: Answer with the presenter shape: name, code, status, requests_per_minute, monthly_allowance, one entry per Feature, version.<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 6: After the commit ask for the cache refresh (slice S3) and answer with the saved values, the new version and applied_from. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/apps/admin_api/presenters/tenants/test_limits_presenter.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LimitsService.read_limits (US-PLT02-001)' (steps that call this class); LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-04 LimitsService: read_limits, list_picker_tenants

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/limits_service.py` - New (named in structure) [not on disk yet] |
| Classes and methods | LimitsService: read_limits, list_picker_tenants |
| What to do | 1. Create `backend/libs/tenants/services/limits_service.py` with LimitsService.read_limits, LimitsService.list_picker_tenants. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of LimitsService.read_limits, step 1: The guard has already checked the platform session and role (Super Administrator or View-only Support).<br>- LLD S1, steps of LimitsService.read_limits, step 2: Check that the tenant identifier has the valid format; load the tenant; refuse an unknown or Offboarded tenant with NotFound.<br>- LLD S1, steps of LimitsService.read_limits, step 3: Read limits and the switches of this tenant only.<br>- LLD S1, steps of LimitsService.read_limits, step 4: Answer with the presenter shape: name, code, status, requests_per_minute, monthly_allowance, one entry per Feature, version. |
| Depends on | ST-PLT02-003-BE-03 (Reuse platform_role_dependency (EPIC-PLT-01)); ST-PLT02-002-BE-04 (TenantRepository); ST-PLT01-006-BE-06 (TenantNotFoundException, EPIC-PLT-01); ST-PLT01-002-BE-05 (TenantLimitsRepository, EPIC-PLT-01); ST-PLT02-001-BE-06 (TenantFeaturesRepository); ST-PLT02-001-BE-03 (LimitsPresenter); Reuse RolePermissionPolicy (EPIC-SEC-01); ST-PLT02-004-BE-04 (Reuse AuditService (EPIC-SEC-01)); ST-PLT02-003-BE-02 (LimitsSaveSchema); Reuse UnitOfWork (EPIC-SEC-01); ST-PLT02-004-BE-01 (LimitsChangeService) |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/libs/tenants/services/test_limits_service.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LimitsService.read_limits (US-PLT02-001)'; LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)'. When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-05 TenantLimitsRepository: get

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/repositories/tenant_limits/` - Extend (folder made by EPIC-PLT-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | TenantLimitsRepository: get (contract.py, database.py, __init__.py) |
| What to do | 1. Extend the repository folder `backend/libs/tenants/repositories/tenant_limits/` (contract.py, database.py, __init__.py) with TenantLimitsRepository.get. Bound parameters only; no string-built query.<br>2. LLD note: contract.py, database.py, __init__.py.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of LimitsService.read_limits, step 3: Read limits and the switches of this tenant only.<br>- LLD S3, steps of EffectiveLimitService.rate_limit_for, step 2: Read the tenant's requests_per_minute (default 600 when absent, Annex D.1).<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 1: Once a day read each active tenant's limits and its used count of this month. |
| Depends on | ST-PLT02-001-BE-07 (tenant_feature_model.py); ST-PLT02-001-BE-08 (Feature); ST-PLT01-002-BE-05 (TenantLimitsRepository, EPIC-PLT-01) |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/libs/tenants/repositories/tenant_limits/test_repository.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LimitsService.read_limits (US-PLT02-001)' (steps that call this class); LLD S3, table 'Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)' (steps that call this class); LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-06 TenantFeaturesRepository: list_for_tenant, replace_all

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/repositories/tenant_features/` - New [not on disk yet] |
| Classes and methods | TenantFeaturesRepository: list_for_tenant, replace_all (contract.py, database.py, __init__.py) |
| What to do | 1. Create the repository folder `backend/libs/tenants/repositories/tenant_features/` (contract.py, database.py, __init__.py) with TenantFeaturesRepository.list_for_tenant, TenantFeaturesRepository.replace_all. Bound parameters only; no string-built query.<br>2. LLD note: contract.py, database.py, __init__.py.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S1, steps of LimitsService.read_limits, step 3: Read limits and the switches of this tenant only.<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 5: In the same unit of work replace the switches and write the audit entry with old and new values; a failure anywhere undoes both parts (control step for AC-SEC-PLT-06-08).<br>- LLD S3, steps of AllowanceService.decide and FeatureCheckService.require_enabled, step 3: Switch: read the tenant's row for the capability; no row means the default (off, Suggested); off raises FeatureNotEnabledException (control step for AC-SEC-PLT-06-05). |
| Depends on | ST-PLT02-001-BE-07 (tenant_feature_model.py); ST-PLT02-001-BE-08 (Feature) |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/libs/tenants/repositories/tenant_features/test_repository.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LimitsService.read_limits (US-PLT02-001)' (steps that call this class); LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class); LLD S3, table 'Steps: AllowanceService.decide and FeatureCheckService.require_enabled (US-PLT02-006, 007)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-07 TenantFeatureModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/models/tenant_feature_model.py` - New [not on disk yet] |
| Classes and methods | TenantFeatureModel |
| What to do | 1. Create `backend/libs/tenants/models/tenant_feature_model.py` with TenantFeatureModel: the table columns as the data section of the LLD lists them. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. Own unit test beside the code: `backend/libs/tenants/models/test_tenant_feature_model.py` (no TC id of its own; it carries story US-PLT02-001 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-08 Feature: INFRARED, STANDALONE_LIVENESS

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/enums/feature_enum.py` - New [not on disk yet] |
| Classes and methods | Feature: INFRARED, STANDALONE_LIVENESS |
| What to do | 1. Create `backend/libs/tenants/enums/feature_enum.py` with Feature.INFRARED, Feature.STANDALONE_LIVENESS. Values only; no logic. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-001-J01, TC-PLT02-001-P01. Closing card: ST-PLT02-001-BE-09. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-001-BE-09 test_limits_read_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_limits_read_api.py` - New [not on disk yet] |
| Classes and methods | test_read_limits_ok, test_read_limits_tenant_role_refused, test_read_unknown_or_offboarded_404, test_support_may_read |
| What to do | 1. Create `backend/tests/api/test_limits_read_api.py` with the tests: test_read_limits_ok, test_read_limits_tenant_role_refused, test_read_unknown_or_offboarded_404, test_support_may_read. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_read_limits_ok, test_read_limits_tenant_role_refused, test_read_unknown_or_offboarded_404, test_support_may_read. Test cases of the story: TC-PLT02-001-J01, TC-PLT02-001-P01, TC-PLT02-001-J02, TC-PLT02-001-P02. Each is written first as a placeholder from the Given / When / Then of section 2; this story has no security case of its own. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-001-BE-01 | AC-US-PLT02-001-01, AC-US-PLT02-001-02 | TC-PLT02-001-J01, TC-PLT02-001-P01, TC-PLT02-001-J02, TC-PLT02-001-P02 | `backend/apps/admin_api/routers/tenants/limits_router.py` | LLD S1 |
| ST-PLT02-001-BE-02 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/apps/admin_api/schemas/tenants/limits_response_schema.py` | LLD S1 |
| ST-PLT02-001-BE-03 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/apps/admin_api/presenters/tenants/limits_presenter.py` | LLD S1 |
| ST-PLT02-001-BE-04 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/libs/tenants/services/limits_service.py` | LLD S1 |
| ST-PLT02-001-BE-05 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/libs/tenants/repositories/tenant_limits/` | LLD S1 |
| ST-PLT02-001-BE-06 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/libs/tenants/repositories/tenant_features/` | LLD S1 |
| ST-PLT02-001-BE-07 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/libs/tenants/models/tenant_feature_model.py` | LLD S1 |
| ST-PLT02-001-BE-08 | AC-US-PLT02-001-01 | TC-PLT02-001-J01, TC-PLT02-001-P01 | `backend/libs/tenants/enums/feature_enum.py` | LLD S1 |
| ST-PLT02-001-BE-09 | AC-US-PLT02-001-02 | TC-PLT02-001-J02, TC-PLT02-001-P02 | `backend/tests/api/test_limits_read_api.py` | LLD S1 |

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
| 1 | TBD-PLT02-10: Change limits of a Suspended tenant | {blue}Read allowed; change allowed for Suspended, refused for Offboarded{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
