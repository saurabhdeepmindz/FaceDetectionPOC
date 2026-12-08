# Sub-tasks US-PLT01-005 Platform administrator offboards a tenant after a confirmation (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-005. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-005 - Platform administrator offboards a tenant after a confirmation (BE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 7: 005-BE-01 to 005-BE-07 |
| Acceptance criteria | 7 (3 security) |
| Contracts used | C-PLT01-05 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-005-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-005-01 | AC-PLT-04-08 | Given a reason and a confirm code equal to the tenant code, when the offboard call is sent, then the face templates and API keys of the tenant are deleted, the status becomes Offboarded, and the tenant's API calls are refused. | TC-PLT01-005-J01 | TC-PLT01-005-P01 | ST-PLT01-005-BE-01, ST-PLT01-005-BE-03, ST-PLT01-005-BE-04, ST-PLT01-005-BE-06; tests in ST-PLT01-005-BE-07 |
| AC-US-PLT01-005-02 | AC-PLT-04-09 | Given an offboard call whose confirm code does not match, when it is sent, then nothing is deleted and the status does not change (workflow W2). | TC-PLT01-005-J02 | TC-PLT01-005-P02 | ST-PLT01-005-BE-02, ST-PLT01-005-BE-03; tests in ST-PLT01-005-BE-07 |
| AC-US-PLT01-005-03 | AC-PLT-04-10 | Given an Offboarded tenant, when any status call is sent for it, then it is refused: no Suspend, Reactivate or Offboard is possible. | TC-PLT01-005-J03 | TC-PLT01-005-P03 | ST-PLT01-005-BE-03; tests in ST-PLT01-005-BE-07 |
| AC-US-PLT01-005-04 | AC-PLT-04-11 | {blue}Given offboarding, when it completes, then the usage record of the tenant is kept for 12 months after offboarding (decision P-D5; ABC to confirm, Q-016).{/blue} | TC-PLT01-005-J04 | TC-PLT01-005-P04 | ST-PLT01-005-BE-03; tests in ST-PLT01-005-BE-07 |
| AC-US-PLT01-005-05 | AC-SEC-PLT-04-04 | Given an offboard request without a reason or without the matching tenant code, when it reaches the server, then it is refused and nothing is deleted, whatever the screen did. | TC-PLT01-005-S01 (security suite) | - | ST-PLT01-005-BE-02; tests in ST-PLT01-005-BE-07 |
| AC-US-PLT01-005-06 | AC-SEC-PLT-04-05 | Given an offboarding in which one step fails (for example the key deletion), when the failure happens, then every earlier deletion of that action is undone, the status is not changed and the administrator gets the standard error. | TC-PLT01-005-S02 (security suite) | - | ST-PLT01-005-BE-03; tests in ST-PLT01-005-BE-07 |
| AC-US-PLT01-005-07 | AC-SEC-PLT-04-07 | Given an offboarded tenant, when any role calls any route for its templates or keys, then nothing is returned; the face templates and keys no longer exist. | TC-PLT01-005-S03 (security suite) | - | ST-PLT01-005-BE-06; tests in ST-PLT01-005-BE-07 |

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
| 1 | ST-PLT01-005-BE-07 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-005-BE-05 | unit test beside the code | DeletionFailedException |
| 3 | ST-PLT01-005-BE-04 | TC-PLT01-005-J01, TC-PLT01-005-P01 | TenantDataRemovalPort.delete_all_for_tenant |
| 4 | ST-PLT01-005-BE-02 | TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-S01 | OffboardRequestSchema.validate_reason, OffboardRequestSchema.validate_confirm_code |
| 5 | ST-PLT01-005-BE-03 | TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-J03, TC-PLT01-005-P03, TC-PLT01-005-J04, TC-PLT01-005-P04, TC-PLT01-005-S02 | OffboardService.offboard, OffboardService.keep_usage_record |
| 6 | ST-PLT01-005-BE-01 | TC-PLT01-005-J01, TC-PLT01-005-P01 | tenants_router.offboard_tenant |
| 7 | ST-PLT01-005-BE-06 | TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-S03 | FaceTemplateRemoval.delete_for_tenant, ApiKeyRemoval.delete_for_tenant |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-005-BE-01 tenants_router: offboard_tenant

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend [exists on disk] |
| Classes and methods | tenants_router: offboard_tenant |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/tenants_router.py` with the route function(s) tenants_router.offboard_tenant. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of OffboardService.offboard, step 1: Role, identifier format, Idempotency-Key (as in apply_step).<br>- LLD S4, steps of OffboardService.offboard, step 2: Reason present and confirm_code equal to the tenant's code, checked on the server whatever the screen did (control step for AC-SEC-PLT-04-04).<br>- LLD S4, steps of OffboardService.offboard, step 3: The step must be allowed (Active or Suspended to Offboarded).<br>- LLD S4, steps of OffboardService.offboard, step 4: In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05).<br>- LLD S4, steps of OffboardService.offboard, step 5: After the commit clear the key cache; templates and keys no longer exist for any role (control step for AC-SEC-PLT-04-07). |
| Depends on | ST-PLT01-005-BE-03 (OffboardService); ST-PLT01-001-BE-02 (platform_role_dependency); ST-PLT01-005-BE-02 (OffboardRequestSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-005-J01, TC-PLT01-005-P01. Closing card: ST-PLT01-005-BE-07. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` (no TC id of its own; it carries story US-PLT01-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifier in the path: `tenant_id` checked by the shared identifier pipe; route added to the hostile-input sweep and to the company-scope manifest (ST-PLT01-014-IN-03). Rollback test: see ST-PLT01-005-BE-03. Others: not applicable. |

### ST-PLT01-005-BE-02 OffboardRequestSchema: validate_reason, validate_confirm_code

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/offboard_request_schema.py` - New [not on disk yet] |
| Classes and methods | OffboardRequestSchema: validate_reason, validate_confirm_code (confirm_code compared with the tenant code on the server) |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/offboard_request_schema.py` with OffboardRequestSchema.validate_reason, OffboardRequestSchema.validate_confirm_code. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong.<br>2. LLD note: confirm_code compared with the tenant code on the server.<br>3. Refusals use the failure code INVALID_REQUEST (DR-16).<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of OffboardService.offboard, step 2: Reason present and confirm_code equal to the tenant's code, checked on the server whatever the screen did (control step for AC-SEC-PLT-04-04). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-S01. Closing card: ST-PLT01-005-BE-07. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_offboard_request_schema.py` (no TC id of its own; it carries story US-PLT01-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-04 · Offboarding needs a reason and the typed tenant code, checked on the server |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-005-S01` of `AC-SEC-PLT-04-04` passes, and `@owasp A04 AC-SEC-PLT-04-04` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-005-BE-03 OffboardService: offboard, keep_usage_record

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/tenants/services/offboard_service.py` - New [not on disk yet] |
| Classes and methods | OffboardService: offboard, keep_usage_record (split from LifecycleService to stay under 250 lines) |
| What to do | 1. Create `backend/libs/tenants/services/offboard_service.py` with OffboardService.offboard, OffboardService.keep_usage_record. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. LLD note: split from LifecycleService to stay under 250 lines.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of OffboardService.offboard, step 1: Role, identifier format, Idempotency-Key (as in apply_step).<br>- LLD S4, steps of OffboardService.offboard, step 2: Reason present and confirm_code equal to the tenant's code, checked on the server whatever the screen did (control step for AC-SEC-PLT-04-04).<br>- LLD S4, steps of OffboardService.offboard, step 3: The step must be allowed (Active or Suspended to Offboarded).<br>- LLD S4, steps of OffboardService.offboard, step 4: In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05).<br>- LLD S4, steps of OffboardService.offboard, step 5: After the commit clear the key cache; templates and keys no longer exist for any role (control step for AC-SEC-PLT-04-07). |
| Depends on | ST-PLT01-001-BE-02 (platform_role_dependency); ST-PLT01-002-BE-10 (Reuse IdempotencyGuard (EPIC-SEC-01)); ST-PLT01-005-BE-02 (OffboardRequestSchema); ST-PLT01-006-BE-01 (TenantStatusPolicy); ST-PLT01-002-BE-11 (Reuse UnitOfWork (EPIC-SEC-01)); ST-PLT01-005-BE-04 (TenantDataRemovalPort); ST-PLT01-006-BE-02 (LifecycleService); ST-PLT01-001-BE-11 (KeyCacheAdapter) |
| Test first | Write first, in the closing card's file: TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-J03, TC-PLT01-005-P03, TC-PLT01-005-J04, TC-PLT01-005-P04, TC-PLT01-005-S02. Closing card: ST-PLT01-005-BE-07. Own unit test beside the code: `backend/libs/tenants/services/test_offboard_service.py` (no TC id of its own; it carries story US-PLT01-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)'. When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-05 · A failed deletion undoes every earlier deletion of the action and leaves the status unchanged |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-005-S02` of `AC-SEC-PLT-04-05` passes, and `@owasp A04 AC-SEC-PLT-04-05` is in the class block of the pseudo-code. |
| Prevention checks | Rollback test: `test_forced_failure_rolls_back` makes the key deletion fail and shows every earlier deletion is undone and the status is unchanged (S of AC-SEC-PLT-04-05). Date rule: `usage_retain_until` and `offboarded_at` use the shared day helper; test with the clock at 23:00 local time (`test_usage_retained`). Others: not applicable. |

### ST-PLT01-005-BE-04 TenantDataRemovalPort: delete_all_for_tenant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/tenant_data_removal_port.py` - New [not on disk yet] |
| Classes and methods | TenantDataRemovalPort: delete_all_for_tenant (all or nothing inside the caller's unit of work) |
| What to do | 1. Create `backend/libs/tenants/ports/tenant_data_removal_port.py` with TenantDataRemovalPort.delete_all_for_tenant as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: all or nothing inside the caller's unit of work.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of OffboardService.offboard, step 4: In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-005-J01, TC-PLT01-005-P01. Closing card: ST-PLT01-005-BE-07. Own unit test beside the code: `backend/libs/tenants/ports/test_tenant_data_removal_port.py` (no TC id of its own; it carries story US-PLT01-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-005-BE-05 DeletionFailedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/deletion_failed_exception.py` - New [not on disk yet] |
| Classes and methods | DeletionFailedException |
| What to do | 1. Create `backend/libs/tenants/errors/deletion_failed_exception.py` with DeletionFailedException. It carries the code the standard failure body shows; no internal detail in the message. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-005-BE-07. Own unit test beside the code: `backend/libs/tenants/errors/test_deletion_failed_exception.py` (no TC id of its own; it carries story US-PLT01-005 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-005-BE-06 FaceTemplateRemoval: delete_for_tenant; ApiKeyRemoval: delete_for_tenant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/` - Reuse (EPIC-API-07, EPIC-TEN-05) - not yet built; stand-in below (per DR-09; LLD says `backend/libs/employees/services/`: FaceTemplateRemoval, ApiKeyRemoval (EPIC-API-07, EPIC-TEN-05)) |
| Classes and methods | FaceTemplateRemoval: delete_for_tenant; ApiKeyRemoval: delete_for_tenant (behind TenantDataRemovalAdapter.delete_all_for_tenant) |
| What to do | 1. Do not rebuild FaceTemplateRemoval: it is made by EPIC-API-07. This card uses FaceTemplateRemoval.delete_for_tenant, ApiKeyRemoval.delete_for_tenant in the code of this story and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-API-07 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: behind TenantDataRemovalAdapter.delete_all_for_tenant.<br>4. Per DR-09: Per DR-09 the deletion service is built by EPIC-API-07 in `libs/privacy` behind `PrivacyDeletionPort`, with a stand-in function of a fixed name until then; keys are removed by EPIC-TEN-05 (DR-05). This card wires `TenantDataRemovalAdapter` to them and keeps `FakeTemplateStore` and `FakeKeyStore` for the test profile. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-S03. Closing card: ST-PLT01-005-BE-07. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A02 · AC-SEC-PLT-04-07 · after the removal no template or key of the tenant exists, so no role can read them |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-005-S03` of `AC-SEC-PLT-04-07` passes, and `@owasp A02 AC-SEC-PLT-04-07` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-005-BE-07 test_offboard_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_offboard_api.py` - New [not on disk yet] |
| Classes and methods | test_offboard_ok, test_wrong_code_nothing_deleted, test_no_reason_400, test_forced_failure_rolls_back, test_twice_one_run, test_offboarded_refused_again, test_usage_retained |
| What to do | 1. Create `backend/tests/api/test_offboard_api.py` with the tests: test_offboard_ok, test_wrong_code_nothing_deleted, test_no_reason_400, test_forced_failure_rolls_back, test_twice_one_run, test_offboarded_refused_again, test_usage_retained. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_offboard_ok, test_wrong_code_nothing_deleted, test_no_reason_400, test_forced_failure_rolls_back, test_twice_one_run, test_offboarded_refused_again, test_usage_retained. Test cases of the story: TC-PLT01-005-S01, TC-PLT01-005-S02, TC-PLT01-005-S03, TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-J03, TC-PLT01-005-P03, TC-PLT01-005-J04, TC-PLT01-005-P04. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-005-BE-01 | AC-US-PLT01-005-01 | TC-PLT01-005-J01, TC-PLT01-005-P01 | `backend/apps/admin_api/routers/tenants/tenants_router.py` | LLD S4 |
| ST-PLT01-005-BE-02 | AC-US-PLT01-005-02, AC-US-PLT01-005-05 | TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-S01 | `backend/apps/admin_api/schemas/tenants/offboard_request_schema.py` | LLD S4 |
| ST-PLT01-005-BE-03 | AC-US-PLT01-005-01, AC-US-PLT01-005-02, AC-US-PLT01-005-03, AC-US-PLT01-005-04, AC-US-PLT01-005-06 | TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-J02, TC-PLT01-005-P02, TC-PLT01-005-J03, TC-PLT01-005-P03, TC-PLT01-005-J04, TC-PLT01-005-P04, TC-PLT01-005-S02 | `backend/libs/tenants/services/offboard_service.py` | LLD S4 |
| ST-PLT01-005-BE-04 | AC-US-PLT01-005-01 | TC-PLT01-005-J01, TC-PLT01-005-P01 | `backend/libs/tenants/ports/tenant_data_removal_port.py` | LLD S4 |
| ST-PLT01-005-BE-05 | - | - | `backend/libs/tenants/errors/deletion_failed_exception.py` | LLD S4 |
| ST-PLT01-005-BE-06 | AC-US-PLT01-005-01, AC-US-PLT01-005-07 | TC-PLT01-005-J01, TC-PLT01-005-P01, TC-PLT01-005-S03 | `backend/libs/employees/services/` | LLD S4 |
| ST-PLT01-005-BE-07 | - | - | `backend/tests/api/test_offboard_api.py` | LLD S4 |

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
| 1 | TBD-PLT01-01: Retention and what is deleted at offboarding; delete-all call of other epics | {blue}`TenantDataRemovalPort`; `usage_retention_months` = 12 setting{/blue} |  |
| 2 | TBD-PLT01-02: Fate of employee records, logs, sites, tenant users, sessions | {blue}Only templates and keys are deleted; tenant users' access ends because the tenant is not served{/blue} |  |
| 3 | ST-PLT01-005-BE-06: register DR-09 differs from the LLD. LLD says `backend/libs/employees/services/`: FaceTemplateRemoval, ApiKeyRemoval (EPIC-API-07, EPIC-TEN-05) | The register wins: Per DR-09 the deletion service is built by EPIC-API-07 in `libs/privacy` behind `PrivacyDeletionPort`, with a stand-in function of a fixed name until then; keys are removed by EPIC-TEN-05 (DR-05). This card wires `TenantDataRemovalAdapter` to them and keeps `FakeTemplateStore` and `FakeKeyStore` for the test profile. |  |
| 4 | DR-09 puts the deletion service in `libs/privacy` (EPIC-API-07) behind `PrivacyDeletionPort`; the LLD names `TenantDataRemovalPort` with an adapter in the app. Both must meet in one adapter. | {blue}Keep `TenantDataRemovalPort`; its adapter calls `PrivacyDeletionPort` and the key removal of EPIC-TEN-05; confirm names with the API-07 LLD.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
