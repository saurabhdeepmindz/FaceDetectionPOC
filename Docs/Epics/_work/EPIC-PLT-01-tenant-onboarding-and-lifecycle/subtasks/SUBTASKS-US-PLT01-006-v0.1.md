# Sub-tasks US-PLT01-006 Every status change follows the allowed steps and is recorded once (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-006. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-006 - Every status change follows the allowed steps and is recorded once (BE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 11: 006-BE-01 to 006-BE-11 |
| Acceptance criteria | 8 (7 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-006-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-006-01 | AC-PLT-04-12 | Given any status change, when it is saved, then the change is recorded with who made it, when, the reason and the old and new status. | TC-PLT01-006-J01 | TC-PLT01-006-P01 | ST-PLT01-006-BE-02, ST-PLT01-006-BE-10; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-02 | AC-SEC-PLT-04-02 | Given a tenant in any status, when a change that is not an allowed step is requested (Active to Suspended, Suspended to Active, Active or Suspended to Offboarded are allowed), then it is refused and the status is unchanged; an Offboarded tenant cannot be changed. | TC-PLT01-006-S01 (security suite) | - | ST-PLT01-006-BE-01; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-03 | AC-SEC-PLT-04-03 | Given a suspend or offboard sent twice (double click, retry), when the second arrives, then it has no second effect: one status change, one record, one deletion run. | TC-PLT01-006-S02 (security suite) | - | ST-PLT01-006-BE-02; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-04 | AC-SEC-PLT-04-06 | Given a tenant that was suspended or offboarded, when a call arrives with any of its keys, including a key held in the cache, then it is refused with the suspended reply from the next request on, for every key of the tenant. | TC-PLT01-006-S03 (security suite) | - | ST-PLT01-006-BE-09; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-05 | AC-SEC-PLT-04-08 | Given a reason with markup, quote characters or a very long text, when it is sent, then over-long or empty values are refused with the standard error, and what is accepted is shown only as text wherever it appears. | TC-PLT01-006-S04 (security suite) | - | ST-PLT01-006-BE-02; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-06 | AC-SEC-PLT-04-10 | Given a status change, when it happens or is refused, then an entry with who, what, when, the tenant, the old and new status, the reason and the result is written; the entry cannot be changed unseen. | TC-PLT01-006-S05 (security suite) | - | ST-PLT01-006-BE-02; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-07 | AC-SEC-PLT-04-11 | Given a tenant identifier that does not exist, when an action is sent for it, then the reply is the standard not-found error and no status changes. | TC-PLT01-006-S06 (security suite) | - | ST-PLT01-006-BE-02; tests in ST-PLT01-006-BE-11 |
| AC-US-PLT01-006-08 | AC-SEC-PLT-04-12 | Given any failure of an action, when the server answers, then the body is the standard failure body without stack, query or path. | TC-PLT01-006-S07 (security suite) | - | ST-PLT01-006-BE-08; tests in ST-PLT01-006-BE-11 |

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
| 1 | ST-PLT01-006-BE-11 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-006-BE-05 | unit test beside the code | InvalidStatusChangeException |
| 3 | ST-PLT01-006-BE-06 | unit test beside the code | TenantNotFoundException |
| 4 | ST-PLT01-006-BE-07 | unit test beside the code | TenantSuspendedException |
| 5 | ST-PLT01-006-BE-01 | TC-PLT01-006-S01 | TenantStatusPolicy.is_allowed, TenantStatusPolicy.allowed_steps, TenantStatusPolicy.writes_allowed |
| 6 | ST-PLT01-006-BE-04 | unit test beside the code | TenantStatusPort.status_of, TenantStatusPort.require_serving |
| 7 | ST-PLT01-006-BE-02 | TC-PLT01-006-J01, TC-PLT01-006-P01, TC-PLT01-006-S02, TC-PLT01-006-S04, TC-PLT01-006-S05, TC-PLT01-006-S06 | LifecycleService.apply_step, LifecycleService.load_tenant, LifecycleService.write_status_audit |
| 8 | ST-PLT01-006-BE-03 | unit test beside the code | TenantStatusService.status_of, TenantStatusService.require_serving, TenantStatusService.require_writable |
| 9 | ST-PLT01-006-BE-08 | TC-PLT01-006-S07 | main.create_app |
| 10 | ST-PLT01-006-BE-09 | TC-PLT01-006-S03 | KeyCacheService.invalidate_tenant |
| 11 | ST-PLT01-006-BE-10 | TC-PLT01-006-J01, TC-PLT01-006-P01 | AuditService.record_event |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-006-BE-01 TenantStatusPolicy: is_allowed, allowed_steps, writes_allowed

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/policies/tenant_status_policy.py` - New [not on disk yet] |
| Classes and methods | TenantStatusPolicy: is_allowed, allowed_steps, writes_allowed (three steps as data; follows Status tables and transition checks (EPIC-SEC-01)) |
| What to do | 1. Create `backend/libs/tenants/policies/tenant_status_policy.py` with TenantStatusPolicy.is_allowed, TenantStatusPolicy.allowed_steps, TenantStatusPolicy.writes_allowed. The rule lives here as data or one small function, in one place.<br>2. LLD note: three steps as data; follows Status tables and transition checks (EPIC-SEC-01).<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 3: Check the step against the table; refuse every other step, an Offboarded tenant included, and write a refusal record (control step for AC-SEC-PLT-04-02).<br>- LLD S3, steps of TenantStatusService.require_serving, step 2: Read the status; Active is served; Suspended is read-only; Offboarded is refused.<br>- LLD S4, steps of OffboardService.offboard, step 3: The step must be allowed (Active or Suspended to Offboarded). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-006-S01. Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/policies/test_tenant_status_policy.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class); LLD S3, table 'Steps: TenantStatusService.require_serving (used by the key check and by write routes, TBD-PLT01-08, 09)' (steps that call this class); LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-02 · Only the three allowed status steps are possible; an Offboarded tenant cannot be changed |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-006-S01` of `AC-SEC-PLT-04-02` passes, and `@owasp A04 AC-SEC-PLT-04-02` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-02 LifecycleService: apply_step, load_tenant, write_status_audit

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/tenants/services/lifecycle_service.py` - New (named in structure) [not on disk yet] |
| Classes and methods | LifecycleService: apply_step, load_tenant, write_status_audit |
| What to do | 1. Create `backend/libs/tenants/services/lifecycle_service.py` with LifecycleService.apply_step, LifecycleService.load_tenant, LifecycleService.write_status_audit. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 1: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-04-03).<br>- LLD S3, steps of LifecycleService.apply_step, step 2: Load the tenant; an unknown identifier is NotFound and no status changes (control step for AC-SEC-PLT-04-11).<br>- LLD S3, steps of LifecycleService.apply_step, step 3: Check the step against the table; refuse every other step, an Offboarded tenant included, and write a refusal record (control step for AC-SEC-PLT-04-02).<br>- LLD S3, steps of LifecycleService.apply_step, step 4: Validate the reason (5 to 500, plain text) before any change (control step for AC-SEC-PLT-04-08).<br>- LLD S3, steps of LifecycleService.apply_step, step 5: In one unit of work change the status and write the entry with who, what, when, tenant, old and new status, reason and result (control step for AC-SEC-PLT-04-10).<br>- LLD S3, steps of LifecycleService.apply_step, step 6: After the commit clear the key cache for every key of the tenant; calls with any key are refused from the next request (control step for AC-SEC-PLT-04-06).<br>- LLD S3, steps of LifecycleService.apply_step, step 7: Every failure becomes the standard failure body, never a stack, query or path (control step for AC-SEC-PLT-04-12).<br>- LLD S4, steps of OffboardService.offboard, step 4: In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05). |
| Depends on | ST-PLT01-002-BE-10 (Reuse IdempotencyGuard (EPIC-SEC-01)); ST-PLT01-006-BE-01 (TenantStatusPolicy); ST-PLT01-004-BE-02 (LifecycleReasonSchema); ST-PLT01-002-BE-11 (Reuse UnitOfWork (EPIC-SEC-01)); ST-PLT01-001-BE-07 (TenantRepository); ST-PLT01-001-BE-11 (KeyCacheAdapter); ST-PLT01-006-BE-09 (Reuse KeyCacheService (EPIC-SEC-01)); Reuse ExceptionHandler (EPIC-SEC-01) |
| Test first | Write first, in the closing card's file: TC-PLT01-006-J01, TC-PLT01-006-P01, TC-PLT01-006-S02, TC-PLT01-006-S04, TC-PLT01-006-S05, TC-PLT01-006-S06. Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/services/test_lifecycle_service.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)'. When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-04-11 · An unknown tenant identifier gives the standard not-found and changes nothing<br>A09 · AC-SEC-PLT-04-10 · Every status change or refusal is recorded with who, what, when, tenant, old and new status, reason and result; the entry cannot be changed unseen<br>A04 · AC-SEC-PLT-04-03 · apply_step looks up the Idempotency-Key first, so a repeat is one change and one record<br>A03 · AC-SEC-PLT-04-08 · apply_step validates the reason before any change |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-006-S06` of `AC-SEC-PLT-04-11` passes, and `@owasp A01 AC-SEC-PLT-04-11` is in the class block of the pseudo-code; the security test `TC-PLT01-006-S05` of `AC-SEC-PLT-04-10` passes, and `@owasp A09 AC-SEC-PLT-04-10` is in the class block of the pseudo-code; the security test `TC-PLT01-006-S02` of `AC-SEC-PLT-04-03` passes, and `@owasp A04 AC-SEC-PLT-04-03` is in the class block of the pseudo-code; the security test `TC-PLT01-006-S04` of `AC-SEC-PLT-04-08` passes, and `@owasp A03 AC-SEC-PLT-04-08` is in the class block of the pseudo-code. |
| Prevention checks | Rollback test: {blue}Suggested{/blue} `test_status_rolled_back_when_audit_fails` makes the audit write fail and shows the status is unchanged (status and audit entry share one unit of work). Others: not applicable. |

### ST-PLT01-006-BE-03 TenantStatusService: status_of, require_serving, require_writable

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/tenant_status_service.py` - New [not on disk yet] |
| Classes and methods | TenantStatusService: status_of, require_serving, require_writable (the one reader of status for the key check and the write routes) |
| What to do | 1. Create `backend/libs/tenants/services/tenant_status_service.py` with TenantStatusService.status_of, TenantStatusService.require_serving, TenantStatusService.require_writable. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. LLD note: the one reader of status for the key check and the write routes.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of TenantStatusService.require_serving, step 1: The key check (EPIC-SEC-01, API-05) or a tenant write route asks with the tenant from the credential.<br>- LLD S3, steps of TenantStatusService.require_serving, step 2: Read the status; Active is served; Suspended is read-only; Offboarded is refused.<br>- LLD S3, steps of TenantStatusService.require_serving, step 3: A refusal raises TenantSuspendedException (code TENANT_SUSPENDED). |
| Depends on | ST-PLT01-006-BE-01 (TenantStatusPolicy) |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/services/test_tenant_status_service.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: TenantStatusService.require_serving (used by the key check and by write routes, TBD-PLT01-08, 09)'. When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-04 TenantStatusPort: status_of, require_serving

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/tenant_status_port.py` - New [not on disk yet] |
| Classes and methods | TenantStatusPort: status_of, require_serving (Protocol for EPIC-SEC-01 and EPIC-API-05) |
| What to do | 1. Create `backend/libs/tenants/ports/tenant_status_port.py` with TenantStatusPort.status_of, TenantStatusPort.require_serving as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: Protocol for EPIC-SEC-01 and EPIC-API-05. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/ports/test_tenant_status_port.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-05 InvalidStatusChangeException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/invalid_status_change_exception.py` - New [not on disk yet] |
| Classes and methods | InvalidStatusChangeException (409 INVALID_STATUS_CHANGE (suggested)) |
| What to do | 1. Create `backend/libs/tenants/errors/invalid_status_change_exception.py` with InvalidStatusChangeException. It carries the code the standard failure body shows; no internal detail in the message.<br>2. LLD note: 409 INVALID_STATUS_CHANGE (suggested).<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 3: Check the step against the table; refuse every other step, an Offboarded tenant included, and write a refusal record (control step for AC-SEC-PLT-04-02). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/errors/test_invalid_status_change_exception.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-06 TenantNotFoundException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/tenant_not_found_exception.py` - New [not on disk yet] |
| Classes and methods | TenantNotFoundException |
| What to do | 1. Create `backend/libs/tenants/errors/tenant_not_found_exception.py` with TenantNotFoundException. It carries the code the standard failure body shows; no internal detail in the message.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 2: Load the tenant; an unknown identifier is NotFound and no status changes (control step for AC-SEC-PLT-04-11). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/errors/test_tenant_not_found_exception.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-07 TenantSuspendedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/errors/tenant_suspended_exception.py` - New [not on disk yet] |
| Classes and methods | TenantSuspendedException (code TENANT_SUSPENDED (Annex D.5)) |
| What to do | 1. Create `backend/libs/tenants/errors/tenant_suspended_exception.py` with TenantSuspendedException. It carries the code the standard failure body shows; no internal detail in the message.<br>2. LLD note: code TENANT_SUSPENDED (Annex D.5). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/libs/tenants/errors/test_tenant_suspended_exception.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-08 main: create_app

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/main.py` - Extend (skeleton) [exists on disk] |
| Classes and methods | main: create_app (include tenants router, register standard exception handler) (reuses ExceptionHandler.handle (EPIC-SEC-01): no stack, query or path in a failure body) |
| What to do | 1. Extend `backend/apps/admin_api/main.py` with main.create_app.<br>2. LLD note: include tenants router, register standard exception handler; reuses ExceptionHandler.handle (EPIC-SEC-01): no stack, query or path in a failure body.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 7: Every failure becomes the standard failure body, never a stack, query or path (control step for AC-SEC-PLT-04-12). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-006-S07. Closing card: ST-PLT01-006-BE-11. Own unit test beside the code: `backend/apps/admin_api/test_main.py` (no TC id of its own; it carries story US-PLT01-006 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A05 · AC-SEC-PLT-04-12 · Every failure is the standard failure body without stack, query or path |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-006-S07` of `AC-SEC-PLT-04-12` passes, and `@owasp A05 AC-SEC-PLT-04-12` is in the class block of the pseudo-code. |
| Prevention checks | Branch table: 400, 401, 403, 404, 409, 500 each become the one standard failure body with no stack, query or path (test TC-PLT01-006-S07 and `test_failure_body_has_no_stack`). Rollback, date rule, path identifier, credential, late call: not applicable. |

### ST-PLT01-006-BE-09 KeyCacheService: invalidate_tenant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/key_cache_service.py` - Reuse (EPIC-SEC-01, EPIC-API-05) - call and test (per DR-05; LLD says Reuse (EPIC-SEC-01, EPIC-API-05)) |
| Classes and methods | KeyCacheService: invalidate_tenant (called through KeyCacheAdapter.clear_tenant) |
| What to do | 1. Do not rebuild KeyCacheService: it is made by EPIC-TEN-05 (DR-05). This card uses KeyCacheService.invalidate_tenant in LifecycleService.apply_step, OffboardService.offboard and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-TEN-05 (DR-05) has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: called through KeyCacheAdapter.clear_tenant.<br>4. Per DR-05: Reuse KeyCacheService (EPIC-TEN-05). Call invalidate_tenant only; never copy the class (DR-01).<br>5. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 6: After the commit clear the key cache for every key of the tenant; calls with any key are refused from the next request (control step for AC-SEC-PLT-04-06).<br>- LLD S4, steps of OffboardService.offboard, step 5: After the commit clear the key cache; templates and keys no longer exist for any role (control step for AC-SEC-PLT-04-07). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-006-S03. Closing card: ST-PLT01-006-BE-11. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class); LLD S4, table 'Steps: OffboardService.offboard (US-PLT01-005)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-04-06 · the cache of every key of the tenant is cleared after the commit, so the next call is refused |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-006-S03` of `AC-SEC-PLT-04-06` passes, and `@owasp A01 AC-SEC-PLT-04-06` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-10 AuditService: record_event

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/services/audit_service.py` - Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | AuditService: record_event |
| What to do | 1. Do not rebuild AuditService: it is made by EPIC-SEC-01. This card uses AuditService.record_event in OnboardingService.create_tenant and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S2, steps of OnboardingService.create_tenant, step 7: Write the audit entry: who, when, tenant, delivery type, starting limits, invitation result (control step for AC-SEC-PLT-05-10). Answer 201 with the presenter shape. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-006-J01, TC-PLT01-006-P01. Closing card: ST-PLT01-006-BE-11. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, table 'Steps: OnboardingService.create_tenant (US-PLT01-002)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-006-BE-11 test_lifecycle_rules_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_lifecycle_rules_api.py` - New [not on disk yet] |
| Classes and methods | test_every_pair_of_steps, test_repeat_is_one_change, test_unknown_tenant_404, test_failure_body_has_no_stack, test_refusal_is_audited |
| What to do | 1. Create `backend/tests/api/test_lifecycle_rules_api.py` with the tests: test_every_pair_of_steps, test_repeat_is_one_change, test_unknown_tenant_404, test_failure_body_has_no_stack, test_refusal_is_audited. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_every_pair_of_steps, test_repeat_is_one_change, test_unknown_tenant_404, test_failure_body_has_no_stack, test_refusal_is_audited. Test cases of the story: TC-PLT01-006-S01, TC-PLT01-006-S02, TC-PLT01-006-S03, TC-PLT01-006-S04, TC-PLT01-006-S05, TC-PLT01-006-S06, TC-PLT01-006-S07, TC-PLT01-006-J01, TC-PLT01-006-P01. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-006-BE-01 | AC-US-PLT01-006-02 | TC-PLT01-006-S01 | `backend/libs/tenants/policies/tenant_status_policy.py` | LLD S3 |
| ST-PLT01-006-BE-02 | AC-US-PLT01-006-01, AC-US-PLT01-006-03, AC-US-PLT01-006-05, AC-US-PLT01-006-06, AC-US-PLT01-006-07 | TC-PLT01-006-J01, TC-PLT01-006-P01, TC-PLT01-006-S02, TC-PLT01-006-S04, TC-PLT01-006-S05, TC-PLT01-006-S06 | `backend/libs/tenants/services/lifecycle_service.py` | LLD S3 |
| ST-PLT01-006-BE-03 | - | - | `backend/libs/tenants/services/tenant_status_service.py` | LLD S3 |
| ST-PLT01-006-BE-04 | - | - | `backend/libs/tenants/ports/tenant_status_port.py` | LLD S3 |
| ST-PLT01-006-BE-05 | - | - | `backend/libs/tenants/errors/invalid_status_change_exception.py` | LLD S3 |
| ST-PLT01-006-BE-06 | - | - | `backend/libs/tenants/errors/tenant_not_found_exception.py` | LLD S3 |
| ST-PLT01-006-BE-07 | - | - | `backend/libs/tenants/errors/tenant_suspended_exception.py` | LLD S3 |
| ST-PLT01-006-BE-08 | AC-US-PLT01-006-08 | TC-PLT01-006-S07 | `backend/apps/admin_api/main.py` | LLD S3 |
| ST-PLT01-006-BE-09 | AC-US-PLT01-006-04 | TC-PLT01-006-S03 | `backend/libs/cache/services/key_cache_service.py` | LLD S3 |
| ST-PLT01-006-BE-10 | AC-US-PLT01-006-01 | TC-PLT01-006-J01, TC-PLT01-006-P01 | `backend/libs/audit/services/audit_service.py` | LLD S3 |
| ST-PLT01-006-BE-11 | - | - | `backend/tests/api/test_lifecycle_rules_api.py` | LLD S3 |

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
| 1 | TBD-PLT01-08: 'At once' and the device reply | {blue}Cache cleared on every change; TENANT_SUSPENDED through `TenantStatusPort`{/blue} |  |
| 2 | TBD-PLT01-12: Allowed status steps | {blue}Three steps in `TenantStatusPolicy`{/blue} |  |
| 3 | ST-PLT01-006-BE-09: register DR-05 differs from the LLD. LLD says Reuse (EPIC-SEC-01, EPIC-API-05) | The register wins: Reuse KeyCacheService (EPIC-TEN-05). Call invalidate_tenant only; never copy the class (DR-01). |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
