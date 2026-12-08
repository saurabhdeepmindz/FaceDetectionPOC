# Sub-tasks US-PLT01-004 Platform administrator suspends and reactivates a tenant with a reason (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-004. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-004 - Platform administrator suspends and reactivates a tenant with a reason (BE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 3: 004-BE-01 to 004-BE-03 |
| Acceptance criteria | 5 (1 security) |
| Contracts used | C-PLT01-03, C-PLT01-04 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-004-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-004-01 | AC-PLT-04-03 | Given an Active tenant, when the Super Administrator confirms Suspend with a reason, then the status becomes Suspended and no data is deleted; the tenant's keys are refused at once with TENANT_SUSPENDED (checked end to end in US-PLT01-012). | TC-PLT01-004-J01 | TC-PLT01-004-P01 | ST-PLT01-004-BE-01; tests in ST-PLT01-004-BE-03 |
| AC-US-PLT01-004-02 | AC-PLT-04-05 | Given a Suspended tenant, when the Super Administrator confirms Reactivate with a reason, then the status becomes Active and all employees and data are as they were. | TC-PLT01-004-J02 | TC-PLT01-004-P02 | ST-PLT01-004-BE-01; tests in ST-PLT01-004-BE-03 |
| AC-US-PLT01-004-03 | AC-PLT-04-06 | Given a Suspend or Reactivate call with an empty reason, when it is sent, then it is refused with a validation error naming the reason and nothing changes. | TC-PLT01-004-J03 | TC-PLT01-004-P03 | ST-PLT01-004-BE-02; tests in ST-PLT01-004-BE-03 |
| AC-US-PLT01-004-04 | AC-PLT-04-13 | Given a View-only Support user, when they call Suspend or Reactivate directly, then it is refused (decision P-D7). | TC-PLT01-004-J04 | TC-PLT01-004-P04 | ST-PLT01-004-BE-01; tests in ST-PLT01-004-BE-03 |
| AC-US-PLT01-004-05 | AC-SEC-PLT-04-01 | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call suspend or reactivate directly on the API, then the server refuses with the standard error and writes an audit entry; hiding the buttons is not the control. | TC-PLT01-004-S01 (security suite) | - | ST-PLT01-004-BE-01; tests in ST-PLT01-004-BE-03 |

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
| 1 | ST-PLT01-004-BE-03 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-004-BE-02 | TC-PLT01-004-J03, TC-PLT01-004-P03 | LifecycleReasonSchema.validate_reason |
| 3 | ST-PLT01-004-BE-01 | TC-PLT01-004-J01, TC-PLT01-004-P01, TC-PLT01-004-J02, TC-PLT01-004-P02, TC-PLT01-004-J04, TC-PLT01-004-P04, TC-PLT01-004-S01 | tenants_router.suspend_tenant, tenants_router.reactivate_tenant |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-004-BE-01 tenants_router: suspend_tenant, reactivate_tenant

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/tenants_router.py` - Extend [exists on disk] |
| Classes and methods | tenants_router: suspend_tenant, reactivate_tenant |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/tenants_router.py` with the route function(s) tenants_router.suspend_tenant, tenants_router.reactivate_tenant. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 1: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-04-03).<br>- LLD S3, steps of LifecycleService.apply_step, step 2: Load the tenant; an unknown identifier is NotFound and no status changes (control step for AC-SEC-PLT-04-11).<br>- LLD S3, steps of LifecycleService.apply_step, step 3: Check the step against the table; refuse every other step, an Offboarded tenant included, and write a refusal record (control step for AC-SEC-PLT-04-02).<br>- LLD S3, steps of LifecycleService.apply_step, step 4: Validate the reason (5 to 500, plain text) before any change (control step for AC-SEC-PLT-04-08).<br>- LLD S3, steps of LifecycleService.apply_step, step 5: In one unit of work change the status and write the entry with who, what, when, tenant, old and new status, reason and result (control step for AC-SEC-PLT-04-10).<br>- LLD S3, steps of LifecycleService.apply_step, step 6: After the commit clear the key cache for every key of the tenant; calls with any key are refused from the next request (control step for AC-SEC-PLT-04-06).<br>- LLD S3, steps of LifecycleService.apply_step, step 7: Every failure becomes the standard failure body, never a stack, query or path (control step for AC-SEC-PLT-04-12). |
| Depends on | ST-PLT01-006-BE-02 (LifecycleService); ST-PLT01-004-BE-02 (LifecycleReasonSchema); ST-PLT01-001-BE-02 (platform_role_dependency) |
| Test first | Write first, in the closing card's file: TC-PLT01-004-J01, TC-PLT01-004-P01, TC-PLT01-004-J02, TC-PLT01-004-P02, TC-PLT01-004-J04, TC-PLT01-004-P04, TC-PLT01-004-S01. Closing card: ST-PLT01-004-BE-03. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_tenants_router.py` (no TC id of its own; it carries story US-PLT01-004 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-04-01 · suspend and reactivate depend on require_super_admin (built in ST-PLT01-001-BE-02); View-only Support, tenant roles and no session are refused |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-004-S01` of `AC-SEC-PLT-04-01` passes, and `@owasp A01 AC-SEC-PLT-04-01` is in the class block of the pseudo-code. |
| Prevention checks | Identifier in the path: `tenant_id` is checked by the shared identifier pipe (a bad format gives 400 INVALID_REQUEST before the service runs); add both routes to the hostile-input sweep and to the company-scope manifest (test in ST-PLT01-014-IN-03). Rollback test: see ST-PLT01-006-BE-02. Others: not applicable. |

### ST-PLT01-004-BE-02 LifecycleReasonSchema: validate_reason

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/lifecycle_reason_schema.py` - New [not on disk yet] |
| Classes and methods | LifecycleReasonSchema: validate_reason (5 to 500 characters, plain text) |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/lifecycle_reason_schema.py` with LifecycleReasonSchema.validate_reason. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong.<br>2. LLD note: 5 to 500 characters, plain text.<br>3. Refusals use the failure code INVALID_REQUEST (DR-16).<br>4. Steps from the LLD for these methods (plain words):<br>- LLD S3, steps of LifecycleService.apply_step, step 4: Validate the reason (5 to 500, plain text) before any change (control step for AC-SEC-PLT-04-08). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-004-J03, TC-PLT01-004-P03. Closing card: ST-PLT01-004-BE-03. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_lifecycle_reason_schema.py` (no TC id of its own; it carries story US-PLT01-004 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3, table 'Steps: LifecycleService.apply_step (US-PLT01-004, 006)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-04-08 · A reason with markup, quotes or a very long text is refused when empty or over-long and is shown only as text |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-006-S04` of `AC-SEC-PLT-04-08` (kept in the document of its own story) passes, and `@owasp A03 AC-SEC-PLT-04-08` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-004-BE-03 test_suspend_reactivate_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/test_suspend_reactivate_api.py` - New [not on disk yet] |
| Classes and methods | test_suspend_ok, test_reactivate_ok, test_empty_reason_400, test_already_suspended_409, test_view_only_refused, test_double_click_one_record |
| What to do | 1. Create `backend/tests/api/test_suspend_reactivate_api.py` with the tests: test_suspend_ok, test_reactivate_ok, test_empty_reason_400, test_already_suspended_409, test_view_only_refused, test_double_click_one_record. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_suspend_ok, test_reactivate_ok, test_empty_reason_400, test_already_suspended_409, test_view_only_refused, test_double_click_one_record. Test cases of the story: TC-PLT01-004-S01, TC-PLT01-004-J01, TC-PLT01-004-P01, TC-PLT01-004-J02, TC-PLT01-004-P02, TC-PLT01-004-J03, TC-PLT01-004-P03, TC-PLT01-004-J04, TC-PLT01-004-P04. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-004-BE-01 | AC-US-PLT01-004-01, AC-US-PLT01-004-02, AC-US-PLT01-004-04, AC-US-PLT01-004-05 | TC-PLT01-004-J01, TC-PLT01-004-P01, TC-PLT01-004-J02, TC-PLT01-004-P02, TC-PLT01-004-J04, TC-PLT01-004-P04, TC-PLT01-004-S01 | `backend/apps/admin_api/routers/tenants/tenants_router.py` | LLD S3 |
| ST-PLT01-004-BE-02 | AC-US-PLT01-004-03 | TC-PLT01-004-J03, TC-PLT01-004-P03 | `backend/apps/admin_api/schemas/tenants/lifecycle_reason_schema.py` | LLD S3 |
| ST-PLT01-004-BE-03 | - | - | `backend/tests/api/test_suspend_reactivate_api.py` | LLD S3 |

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
| 2 | TBD-PLT01-09: Write refusal for a suspended tenant's administrators | {blue}`TenantStatusService.require_writable`{/blue} |  |
| 3 | TBD-PLT01-11: Reason length | {blue}5 to 500 in `TenantSettings`{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
