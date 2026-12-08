# Sub-tasks US-PLT02-003 Platform administrator saves limits and switches together (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-003. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-003 - Platform administrator saves limits and switches together (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 9: 003-BE-01 to 003-BE-09 |
| Acceptance criteria | 7 (5 security) |
| Contracts used | C-PLT02-03 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-003-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-003-01 | AC-PLT-06-04 | Given valid values, when the save call is sent, then the limits and switches are saved together, and the answer says they apply from the next request. | TC-PLT02-003-J01 | TC-PLT02-003-P01 | ST-PLT02-003-BE-01, ST-PLT02-003-BE-04, ST-PLT02-003-BE-05, ST-PLT02-003-BE-07, ST-PLT02-003-BE-08; tests in ST-PLT02-003-BE-09 |
| AC-US-PLT02-003-02 | AC-PLT-06-05 | {blue}Given a request limit or allowance that is empty, zero, negative, not a whole number or outside the allowed range, when the save call is sent, then the field is named, nothing is saved and the old limits stay in force. The allowed range is not stated.{/blue} | TC-PLT02-003-J02 | TC-PLT02-003-P02 | ST-PLT02-003-BE-02; tests in ST-PLT02-003-BE-09 |
| AC-US-PLT02-003-03 | AC-SEC-PLT-06-01 | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call the limits or features update directly on the API, then the server refuses with the standard error and writes an audit entry; a tenant administrator cannot change the limits of their own tenant. | TC-PLT02-003-S01 (security suite) | - | ST-PLT02-003-BE-03; tests in ST-PLT02-003-BE-09 |
| AC-US-PLT02-003-04 | AC-SEC-PLT-06-02 | Given a limit, allowance or switch with a wrong type or range (text, decimal, negative, zero, very large, a switch that does not exist), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-PLT02-003-S02 (security suite) | - | ST-PLT02-003-BE-02; tests in ST-PLT02-003-BE-09 |
| AC-US-PLT02-003-05 | AC-SEC-PLT-06-03 | Given a tenant identifier in the address that does not exist or belongs to an Offboarded tenant, when a change is sent, then the standard not-found or refusal error is returned and nothing changes. | TC-PLT02-003-S03 (security suite) | - | ST-PLT02-003-BE-04; tests in ST-PLT02-003-BE-09 |
| AC-US-PLT02-003-06 | AC-SEC-PLT-06-07 | {blue}Given two administrators who opened the same tenant, when the second saves after the first, then the second save is refused with a message to reload instead of silently overwriting.{/blue} | TC-PLT02-003-S04 (security suite) | - | ST-PLT02-003-BE-05; tests in ST-PLT02-003-BE-09 |
| AC-US-PLT02-003-07 | AC-SEC-PLT-06-08 | Given a failure while saving limits and switches together, when it happens, then neither is changed and the administrator gets the standard error. | TC-PLT02-003-S05 (security suite) | - | ST-PLT02-003-BE-04; tests in ST-PLT02-003-BE-09 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Session guard `session_dependency.py` and platform role guard `platform_role_dependency.py` | EPIC-LGN-01 and EPIC-PLT-01 over EPIC-SEC-01 classes | Test fixture that signs a fake platform session; no product stand-in |
| `TenantRepository`, `TenantNotFoundException`, `TenantPresenter`, `tenant_limits` folder with `create` | EPIC-PLT-01 | None needed: build order puts PLT-01 first |
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-003-BE-09 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-003-BE-08 | TC-PLT02-003-J01, TC-PLT02-003-P01 | upgrade.add tenant_limits.version int not null default 1 |
| 3 | ST-PLT02-003-BE-07 | TC-PLT02-003-J01, TC-PLT02-003-P01 | TenantLimitsModel.version |
| 4 | ST-PLT02-003-BE-06 | unit test beside the code | StaleVersionException |
| 5 | ST-PLT02-003-BE-05 | TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-S04 | TenantLimitsRepository.update_if_version |
| 6 | ST-PLT02-003-BE-02 | TC-PLT02-003-J02, TC-PLT02-003-P02, TC-PLT02-003-S02 | LimitsSaveSchema.validate_numbers, LimitsSaveSchema.validate_features |
| 7 | ST-PLT02-003-BE-04 | TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-S03, TC-PLT02-003-S05 | LimitsService.save_limits_and_features, LimitsService.load_editable_tenant, LimitsService.compare_version |
| 8 | ST-PLT02-003-BE-01 | TC-PLT02-003-J01, TC-PLT02-003-P01 | limits_router.put_limits_and_features, limits_router.put_limits, limits_router.put_features |
| 9 | ST-PLT02-003-BE-03 | TC-PLT02-003-S01 | platform_role_dependency.require_super_admin |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-003-BE-01 limits_router: put_limits_and_features, put_limits, put_features

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/limits_router.py` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | limits_router: put_limits_and_features, put_limits, put_features (put_limits and put_features are Annex D D.4 wrappers over the same service call) |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/limits_router.py` with the route function(s) limits_router.put_limits_and_features, limits_router.put_limits, limits_router.put_features. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. LLD note: put_limits and put_features are Annex D D.4 wrappers over the same service call.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 1: Guard: only a Platform Super Administrator passes; any other caller is refused and an audit entry is written (control step for AC-SEC-PLT-06-01).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 2: Schema: every number whole and positive within the range, only known switches, true or false (control step for AC-SEC-PLT-06-02). Refuse naming the field.<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 3: Load the tenant; refuse an unknown or Offboarded tenant; a Suspended one is allowed (Suggested, point 10) (control step for AC-SEC-PLT-06-03).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 4: Open one unit of work. Compare the posted version with the stored one while writing; a difference raises StaleVersionException (control step for AC-SEC-PLT-06-07).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 5: In the same unit of work replace the switches and write the audit entry with old and new values; a failure anywhere undoes both parts (control step for AC-SEC-PLT-06-08).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 6: After the commit ask for the cache refresh (slice S3) and answer with the saved values, the new version and applied_from. |
| Depends on | ST-PLT02-003-BE-03 (Reuse platform_role_dependency (EPIC-PLT-01)); ST-PLT02-003-BE-02 (LimitsSaveSchema); ST-PLT02-001-BE-03 (LimitsPresenter); ST-PLT02-001-BE-01 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT02-003-J01, TC-PLT02-003-P01. Closing card: ST-PLT02-003-BE-09. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_limits_router.py` (no TC id of its own; it carries story US-PLT02-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifier in the path: `tenant_id` checked by the shared identifier pipe; the three PUT routes are added to the hostile-input sweep and to the company-scope manifest. Rollback test: see ST-PLT02-003-BE-04. Others: not applicable. |

### ST-PLT02-003-BE-02 LimitsSaveSchema: validate_numbers, validate_features

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/limits_save_schema.py` - New [not on disk yet] |
| Classes and methods | LimitsSaveSchema: validate_numbers, validate_features |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/limits_save_schema.py` with LimitsSaveSchema.validate_numbers, LimitsSaveSchema.validate_features. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong.<br>2. Refusals use the failure code INVALID_REQUEST (DR-16).<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 2: Schema: every number whole and positive within the range, only known switches, true or false (control step for AC-SEC-PLT-06-02). Refuse naming the field. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-003-J02, TC-PLT02-003-P02, TC-PLT02-003-S02. Closing card: ST-PLT02-003-BE-09. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_limits_save_schema.py` (no TC id of its own; it carries story US-PLT02-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-06-02 · Every limit, allowance and switch is checked for type and range on the server; the field is named; nothing is saved |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-003-S02` of `AC-SEC-PLT-06-02` passes, and `@owasp A03 AC-SEC-PLT-06-02` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-003-BE-03 platform_role_dependency: require_super_admin

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/platform_role_dependency.py` - Reuse (EPIC-PLT-01) - wire and test |
| Classes and methods | platform_role_dependency: require_super_admin (behaviour test only: View-only Support, tenant roles and no session refused with an audit entry) |
| What to do | 1. Do not rebuild platform_role_dependency: it is made by EPIC-PLT-01. This card uses platform_role_dependency.require_super_admin in LimitsService.save_limits_and_features and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-PLT-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: behaviour test only: View-only Support, tenant roles and no session refused with an audit entry.<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 1: Guard: only a Platform Super Administrator passes; any other caller is refused and an audit entry is written (control step for AC-SEC-PLT-06-01). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-003-S01. Closing card: ST-PLT02-003-BE-09. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-06-01 · Only a Platform Super Administrator may change limits; any other caller is refused on the server and the refusal is written to the audit log |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-003-S01` of `AC-SEC-PLT-06-01` passes, and `@owasp A01 AC-SEC-PLT-06-01` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-003-BE-04 LimitsService: save_limits_and_features, load_editable_tenant, compare_version

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/tenants/services/limits_service.py` - Extend (same file as S1) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | LimitsService: save_limits_and_features, load_editable_tenant, compare_version |
| What to do | 1. Extend `backend/libs/tenants/services/limits_service.py` with LimitsService.save_limits_and_features, LimitsService.load_editable_tenant, LimitsService.compare_version. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 1: Guard: only a Platform Super Administrator passes; any other caller is refused and an audit entry is written (control step for AC-SEC-PLT-06-01).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 2: Schema: every number whole and positive within the range, only known switches, true or false (control step for AC-SEC-PLT-06-02). Refuse naming the field.<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 3: Load the tenant; refuse an unknown or Offboarded tenant; a Suspended one is allowed (Suggested, point 10) (control step for AC-SEC-PLT-06-03).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 4: Open one unit of work. Compare the posted version with the stored one while writing; a difference raises StaleVersionException (control step for AC-SEC-PLT-06-07).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 5: In the same unit of work replace the switches and write the audit entry with old and new values; a failure anywhere undoes both parts (control step for AC-SEC-PLT-06-08).<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 6: After the commit ask for the cache refresh (slice S3) and answer with the saved values, the new version and applied_from. |
| Depends on | ST-PLT02-003-BE-03 (Reuse platform_role_dependency (EPIC-PLT-01)); ST-PLT02-002-BE-04 (TenantRepository); ST-PLT01-006-BE-06 (TenantNotFoundException, EPIC-PLT-01); ST-PLT01-002-BE-05 (TenantLimitsRepository, EPIC-PLT-01); ST-PLT02-001-BE-06 (TenantFeaturesRepository); ST-PLT02-001-BE-03 (LimitsPresenter); Reuse RolePermissionPolicy (EPIC-SEC-01); ST-PLT02-004-BE-04 (Reuse AuditService (EPIC-SEC-01)); ST-PLT02-003-BE-02 (LimitsSaveSchema); Reuse UnitOfWork (EPIC-SEC-01); ST-PLT02-004-BE-01 (LimitsChangeService); ST-PLT02-001-BE-04 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-S03, TC-PLT02-003-S05. Closing card: ST-PLT02-003-BE-09. Own unit test beside the code: `backend/libs/tenants/services/test_limits_service.py` (no TC id of its own; it carries story US-PLT02-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1, table 'Steps: LimitsService.read_limits (US-PLT02-001)'; LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)'. When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-06-03 · Unknown or Offboarded tenant identifier: standard not-found, nothing changes<br>A04 · AC-SEC-PLT-06-08 · Limits and switches are saved in one unit of work; a failure leaves both unchanged |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-003-S03` of `AC-SEC-PLT-06-03` passes, and `@owasp A01 AC-SEC-PLT-06-03` is in the class block of the pseudo-code; the security test `TC-PLT02-003-S05` of `AC-SEC-PLT-06-08` passes, and `@owasp A04 AC-SEC-PLT-06-08` is in the class block of the pseudo-code. |
| Prevention checks | Rollback test: `test_save_rollback_forced_failure` makes the switch write fail and shows the limits are unchanged (S of AC-SEC-PLT-06-08). Branch table: stale version -> 409 (`test_save_stale_version_409`). Others: not applicable. |

### ST-PLT02-003-BE-05 TenantLimitsRepository: update_if_version

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/repositories/tenant_limits/` - Extend (same folder) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | TenantLimitsRepository: update_if_version (compare-and-set on version, raises StaleVersionException) |
| What to do | 1. Extend the repository folder `backend/libs/tenants/repositories/tenant_limits/` (contract.py, database.py, __init__.py) with TenantLimitsRepository.update_if_version. Bound parameters only; no string-built query.<br>2. LLD note: compare-and-set on version, raises StaleVersionException.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of LimitsService.save_limits_and_features, step 4: Open one unit of work. Compare the posted version with the stored one while writing; a difference raises StaleVersionException (control step for AC-SEC-PLT-06-07). |
| Depends on | ST-PLT02-003-BE-07 (TenantLimitsModel); ST-PLT01-002-BE-05 (TenantLimitsRepository, EPIC-PLT-01) |
| Test first | Write first, in the closing card's file: TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-S04. Closing card: ST-PLT02-003-BE-09. Own unit test beside the code: `backend/libs/tenants/repositories/tenant_limits/test_repository.py` (no TC id of its own; it carries story US-PLT02-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: LimitsService.save_limits_and_features (US-PLT02-003)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-07 · A save with an old version is refused so two administrators never overwrite each other silently |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-003-S04` of `AC-SEC-PLT-06-07` passes, and `@owasp A04 AC-SEC-PLT-06-07` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-003-BE-06 StaleVersionException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/stale_version_exception.py` - New [not on disk yet] |
| Classes and methods | StaleVersionException |
| What to do | 1. Create `backend/libs/tenants/errors/stale_version_exception.py` with StaleVersionException. It carries the code the standard failure body shows; no internal detail in the message. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-003-BE-09. Own unit test beside the code: `backend/libs/tenants/errors/test_stale_version_exception.py` (no TC id of its own; it carries story US-PLT02-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-003-BE-07 TenantLimitsModel: version

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/models/tenant_limits_model.py` - Extend (file made by EPIC-PLT-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | TenantLimitsModel: version |
| What to do | 1. Extend `backend/libs/tenants/models/tenant_limits_model.py` with TenantLimitsModel.version: the table columns as the data section of the LLD lists them. |
| Depends on | ST-PLT01-002-BE-04 (TenantLimitsModel, EPIC-PLT-01) |
| Test first | Write first, in the closing card's file: TC-PLT02-003-J01, TC-PLT02-003-P01. Closing card: ST-PLT02-003-BE-09. Own unit test beside the code: `backend/libs/tenants/models/test_tenant_limits_model.py` (no TC id of its own; it carries story US-PLT02-003 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-003-BE-08 0007_limits_extras.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0007_limits_extras.py` - New (Alembic, additive) (per DR-11; LLD says `backend/migrations/versions/{rev}_plt02_limits_version.py`) [not on disk yet] |
| Classes and methods | upgrade: add tenant_limits.version int not null default 1 (the table is created in 0006, EPIC-PLT-01) |
| What to do | 1. Create the Alembic file `backend/migrations/versions/0007_limits_extras.py`: upgrade: add tenant_limits.version int not null default 1. Additive only; write the downgrade; run it against an empty and a filled database.<br>2. Per DR-11: Migration number and name come from the register: 0007 limits_extras (EPIC-PLT-02). Decided 5 Dec 2026: `tenant_limits` and `tenant_features` are created in 0006 (ST-PLT01-001-BE-12); this file holds only PLT-02's own extras: the `version` column and the `allowance_warnings` table. Alembic order: 0006 before 0007. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-003-J01, TC-PLT02-003-P01. Closing card: ST-PLT02-003-BE-09. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | upgrade and downgrade both run on an empty and on a filled database, and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the downgrade runs on a filled database. Others (branch table, date rule, path identifier, credential, late call): not applicable. |

### ST-PLT02-003-BE-09 test_limits_save_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_limits_save_api.py` - New [not on disk yet] |
| Classes and methods | test_save_ok, test_save_rollback_forced_failure, test_save_stale_version_409, test_save_validation_names_field, test_save_refused_for_non_super_admin, test_save_offboarded_404 |
| What to do | 1. Create `backend/tests/api/test_limits_save_api.py` with the tests: test_save_ok, test_save_rollback_forced_failure, test_save_stale_version_409, test_save_validation_names_field, test_save_refused_for_non_super_admin, test_save_offboarded_404. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_save_ok, test_save_rollback_forced_failure, test_save_stale_version_409, test_save_validation_names_field, test_save_refused_for_non_super_admin, test_save_offboarded_404. Test cases of the story: TC-PLT02-003-S01, TC-PLT02-003-S02, TC-PLT02-003-S03, TC-PLT02-003-S04, TC-PLT02-003-S05, TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-J02, TC-PLT02-003-P02. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-003-BE-01 | AC-US-PLT02-003-01 | TC-PLT02-003-J01, TC-PLT02-003-P01 | `backend/apps/admin_api/routers/tenants/limits_router.py` | LLD S2 |
| ST-PLT02-003-BE-02 | AC-US-PLT02-003-02, AC-US-PLT02-003-04 | TC-PLT02-003-J02, TC-PLT02-003-P02, TC-PLT02-003-S02 | `backend/apps/admin_api/schemas/tenants/limits_save_schema.py` | LLD S2 |
| ST-PLT02-003-BE-03 | AC-US-PLT02-003-03 | TC-PLT02-003-S01 | `backend/apps/admin_api/dependencies/platform_role_dependency.py` | LLD S2 |
| ST-PLT02-003-BE-04 | AC-US-PLT02-003-01, AC-US-PLT02-003-05, AC-US-PLT02-003-07 | TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-S03, TC-PLT02-003-S05 | `backend/libs/tenants/services/limits_service.py` | LLD S2 |
| ST-PLT02-003-BE-05 | AC-US-PLT02-003-01, AC-US-PLT02-003-06 | TC-PLT02-003-J01, TC-PLT02-003-P01, TC-PLT02-003-S04 | `backend/libs/tenants/repositories/tenant_limits/` | LLD S2 |
| ST-PLT02-003-BE-06 | - | - | `backend/libs/tenants/errors/stale_version_exception.py` | LLD S2 |
| ST-PLT02-003-BE-07 | AC-US-PLT02-003-01 | TC-PLT02-003-J01, TC-PLT02-003-P01 | `backend/libs/tenants/models/tenant_limits_model.py` | LLD S2 |
| ST-PLT02-003-BE-08 | AC-US-PLT02-003-01 | TC-PLT02-003-J01, TC-PLT02-003-P01 | `backend/migrations/versions/0007_limits_extras.py` | LLD S2 |
| ST-PLT02-003-BE-09 | - | - | `backend/tests/api/test_limits_save_api.py` | LLD S2 |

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
| 1 | TBD-PLT02-02: Defaults and allowed range of the limits | {blue}Range checks read from `LimitsSettings`; default 600; range {blue}1 to 100000 per minute (Suggested){/blue}{/blue} |  |
| 2 | TBD-PLT02-08: Tenant limit or key limit | {blue}Tenant limit is the ceiling; the lower value wins{/blue} |  |
| 3 | TBD-PLT02-10: Change limits of a Suspended tenant | {blue}Read allowed; change allowed for Suspended, refused for Offboarded{/blue} |  |
| 4 | ST-PLT02-003-BE-08: register DR-11 differs from the LLD. LLD says `backend/migrations/versions/{rev}_plt02_limits_version.py` | The register wins: Migration number and name come from the register: 0007 limits_extras (EPIC-PLT-02). One file holds the `version` column and the `allowance_warnings` table. |  |
| 5 | Which migration creates `tenant_limits` and `tenant_features`? | Decided 5 Dec 2026: 0006 of EPIC-PLT-01 (`0006_tenant_lifecycle_and_limits.py`) creates both tables; this epic's 0007 (`0007_limits_extras.py`) adds `version` to `tenant_limits` and creates `allowance_warnings`. |  |
| 6 | The identifier format of `tenant_id` is not stated. | {blue}Use the shared identifier pipe format; confirm.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
