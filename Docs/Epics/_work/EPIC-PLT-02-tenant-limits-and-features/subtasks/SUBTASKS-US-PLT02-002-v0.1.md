# Sub-tasks US-PLT02-002 Platform user gets the list of tenants for the picker (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-002. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-002 - Platform user gets the list of tenants for the picker (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 5: 002-BE-01 to 002-BE-05 |
| Acceptance criteria | 2 (0 security) |
| Contracts used | C-PLT02-02 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-002-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-002-01 | AC-PLT-06-01 | Given the menu item, when it is chosen, then the picker list is available first and the form stays empty until a tenant is chosen (decision P-D2). | TC-PLT02-002-J01 | TC-PLT02-002-P01 | ST-PLT02-002-BE-01, ST-PLT02-002-BE-02, ST-PLT02-002-BE-03, ST-PLT02-002-BE-04; tests in ST-PLT02-002-BE-05 |
| AC-US-PLT02-002-02 | AC-PLT-06-15 | Given the picker, when it is opened, then Active and Suspended tenants are listed (a suspended one marked) and Offboarded tenants are not. | TC-PLT02-002-J02 | TC-PLT02-002-P02 | ST-PLT02-002-BE-03, ST-PLT02-002-BE-04; tests in ST-PLT02-002-BE-05 |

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
| 1 | ST-PLT02-002-BE-05 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-002-BE-04 | TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02 | TenantRepository.list_selectable |
| 3 | ST-PLT02-002-BE-02 | TC-PLT02-002-J01, TC-PLT02-002-P01 | TenantPickerItemSchema.model_validate |
| 4 | ST-PLT02-002-BE-03 | TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02 | TenantPresenter.present_picker_item |
| 5 | ST-PLT02-002-BE-01 | TC-PLT02-002-J01, TC-PLT02-002-P01 | limits_router.get_tenant_picker |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-002-BE-01 limits_router: get_tenant_picker

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/tenants/limits_router.py` - Extend (same file as above) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | limits_router: get_tenant_picker |
| What to do | 1. Extend the router file `backend/apps/admin_api/routers/tenants/limits_router.py` with the route function(s) limits_router.get_tenant_picker. Each one is a guard, a schema and one service call; no logic in the router (B4). Register the route with the standard failure handler. |
| Depends on | ST-PLT02-003-BE-03 (Reuse platform_role_dependency (EPIC-PLT-01)); ST-PLT02-001-BE-01 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT02-002-J01, TC-PLT02-002-P01. Closing card: ST-PLT02-002-BE-05. Own unit test beside the code: `backend/apps/admin_api/routers/tenants/test_limits_router.py` (no TC id of its own; it carries story US-PLT02-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifier in the path: the word `picker` must be registered before `/tenants/{tenant_id}` and the identifier format is checked as well (design question D1), so `picker` is never read as an identifier; test `test_picker_lists_active_and_suspended` runs through the route order. Others: not applicable. |

### ST-PLT02-002-BE-02 TenantPickerItemSchema: model_validate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/tenants/tenant_picker_schema.py` - New [not on disk yet] |
| Classes and methods | TenantPickerItemSchema: model_validate |
| What to do | 1. Create `backend/apps/admin_api/schemas/tenants/tenant_picker_schema.py` with TenantPickerItemSchema.model_validate. Check every field for type, length, format and range; name each wrong field and return all of them together; nothing is saved when a field is wrong. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-002-J01, TC-PLT02-002-P01. Closing card: ST-PLT02-002-BE-05. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_tenant_picker_schema.py` (no TC id of its own; it carries story US-PLT02-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-002-BE-03 TenantPresenter: present_picker_item

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` - Extend (file made by EPIC-PLT-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | TenantPresenter: present_picker_item |
| What to do | 1. Extend `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` with TenantPresenter.present_picker_item. Shape the answer for the screen; leave out internal values. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02. Closing card: ST-PLT02-002-BE-05. Own unit test beside the code: `backend/apps/admin_api/presenters/tenants/test_tenant_presenter.py` (no TC id of its own; it carries story US-PLT02-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-002-BE-04 TenantRepository: list_selectable

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/repositories/tenant/` - Extend (folder made by EPIC-PLT-01) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | TenantRepository: list_selectable (Active and Suspended only, order by display code) |
| What to do | 1. Extend the repository folder `backend/libs/tenants/repositories/tenant/` (contract.py, database.py, __init__.py) with TenantRepository.list_selectable. Bound parameters only; no string-built query.<br>2. LLD note: Active and Suspended only, order by display code. |
| Depends on | ST-PLT01-001-BE-07 (TenantRepository, EPIC-PLT-01) |
| Test first | Write first, in the closing card's file: TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02. Closing card: ST-PLT02-002-BE-05. Own unit test beside the code: `backend/libs/tenants/repositories/tenant/test_repository.py` (no TC id of its own; it carries story US-PLT02-002 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-002-BE-05 test_tenant_picker_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_tenant_picker_api.py` - New [not on disk yet] |
| Classes and methods | test_picker_lists_active_and_suspended, test_picker_hides_offboarded, test_picker_empty_list |
| What to do | 1. Create `backend/tests/api/test_tenant_picker_api.py` with the tests: test_picker_lists_active_and_suspended, test_picker_hides_offboarded, test_picker_empty_list. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_picker_lists_active_and_suspended, test_picker_hides_offboarded, test_picker_empty_list. Test cases of the story: TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02. Each is written first as a placeholder from the Given / When / Then of section 2; this story has no security case of its own. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-002-BE-01 | AC-US-PLT02-002-01 | TC-PLT02-002-J01, TC-PLT02-002-P01 | `backend/apps/admin_api/routers/tenants/limits_router.py` | LLD S1 |
| ST-PLT02-002-BE-02 | AC-US-PLT02-002-01 | TC-PLT02-002-J01, TC-PLT02-002-P01 | `backend/apps/admin_api/schemas/tenants/tenant_picker_schema.py` | LLD S1 |
| ST-PLT02-002-BE-03 | AC-US-PLT02-002-01, AC-US-PLT02-002-02 | TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02 | `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` | LLD S1 |
| ST-PLT02-002-BE-04 | AC-US-PLT02-002-01, AC-US-PLT02-002-02 | TC-PLT02-002-J01, TC-PLT02-002-P01, TC-PLT02-002-J02, TC-PLT02-002-P02 | `backend/libs/tenants/repositories/tenant/` | LLD S1 |
| ST-PLT02-002-BE-05 | - | - | `backend/tests/api/test_tenant_picker_api.py` | LLD S1 |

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
| 1 | none beyond the LLD | - |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
