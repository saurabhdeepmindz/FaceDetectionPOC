# Sub-tasks US-API07-003: Deletion service: all-or-nothing removal and deletion record

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-003. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-003 Deletion service: all-or-nothing removal and deletion record (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.3), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 14 |
| Criteria | 5 (1 functional, 4 security) |
| Register decisions applied | DR-09, DR-11 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-003-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-003-01 | AC-API-07-01 | Delete at once | Given an employee enrolled in tenant T and a key (or Tenant Admin session) of tenant T, when `DELETE /v1/faces/{external_user_id}` is called with the employee's id and group, then the template and the employee record are removed, the reply is the standard envelope with the deletion record id, and the employee is no longer recognised from that moment. (server rule of this story; the call itself is story 001 or 002). | TC-API07-003-J01 and TC-API07-003-P01 | `test_delete_employee_data_service.py` `TestDeleteEmployeeDataService` (003-BE-13) and `test_deletion_atomic.py` `TestDeletionAtomic` (003-BE-14) | ST-API07-003-BE-01, ST-API07-003-BE-04, ST-API07-003-BE-05, ST-API07-003-BE-07, ST-API07-003-BE-09, ST-API07-003-BE-12 |
| AC-API07-003-02 | AC-SEC-API-07-06 | All-or-nothing deletion | Given a failure while the deletion runs, when the call ends, then every earlier write of that deletion is undone, the caller gets the standard failure body and no deletion record is left as if it had worked. | TC-API07-003-S01 | `test_deletion_atomic.py` `TestDeletionAtomic` (003-BE-14) | ST-API07-003-BE-01 |
| AC-API07-003-03 | AC-SEC-API-07-07 | {blue}Repeat call has no second effect | Given the same delete is sent twice (retry or double click), when the second arrives, then the answer is `NOT_FOUND` and no second deletion record is written. | TC-API07-003-S02 | `test_deletion_atomic.py` `TestDeletionAtomic` (003-BE-14) | ST-API07-003-BE-01 |
| AC-API07-003-04 | AC-SEC-API-07-08 | Deleted data is gone from the live store and the search | Given a completed deletion, when the live database, the vector index and the cache are read, then no template or key of that employee remains; backups lose it when they expire (7 days). | TC-API07-003-S03 | `test_deletion_atomic.py` `TestDeletionAtomic` (003-BE-14) | ST-API07-003-BE-05 |
| AC-API07-003-05 | AC-SEC-API-07-10 | Deletion record holds no personal detail beyond the id | Given a deletion record, when it is read, then it holds only the employee id, who asked, when it completed and the scope; no name, no template. | TC-API07-003-S04 | `test_deletion_atomic.py` `TestDeletionAtomic` (003-BE-14) | ST-API07-003-BE-09 |

The test-pack card of the story is **ST-API07-003-BE-14** (`backend/tests/security/test_deletion_atomic.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `CacheKeyService` | EPIC-API-08 | 003-BE-05 | Fakes in `*_fakes.py` (LLD 8.1) |
| `TenantScopeService` | EPIC-SEC-01 | 003-BE-01, 003-BE-09 | Fakes in `*_fakes.py` (LLD 8.1) |
| `UnitOfWorkService` | EPIC-SEC-01 | 003-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

- Migration 0004 `row_level_security` (EPIC-SEC-01, DR-11) must be applied before any test that reads tenant rows.
- Migration 0019 `privacy_deletion_records` (this story, DR-11) comes after 0004 and 0011 (`biometrics`, EPIC-API-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-003-BE-14 | J01, P01, S01, S02, S03, S04 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-003-BE-13 | J01 | The test file itself (see Test first). |
| 3 | ST-API07-003-BE-12 | J01, P01 | `0019_privacy_deletion_records.py` |
| 4 | ST-API07-003-BE-02 | - | `employee_erasure_port.py` (EmployeeErasurePort) |
| 5 | ST-API07-003-BE-03 | - | `employee_erasure_fakes.py` (InMemoryEmployeeErasure) |
| 6 | ST-API07-003-BE-06 | - | `employee_not_found_exception.py` (EmployeeNotFoundException, NOT_FOUND) |
| 7 | ST-API07-003-BE-07 | J01, P01 | `deletion_record_model.py` (DeletionRecordModel) |
| 8 | ST-API07-003-BE-08 | - | `contract.py` (DeletionRecordRepository) |
| 9 | ST-API07-003-BE-09 | J01, P01, S04 | `database.py` (DatabaseDeletionRecordRepository, TenantScopeService) |
| 10 | ST-API07-003-BE-10 | - | `__init__.py` |
| 11 | ST-API07-003-BE-01 | J01, P01, S01, S02 | `delete_employee_data_service.py` (DeleteEmployeeDataService) |
| 12 | ST-API07-003-BE-04 | J01, P01 | `employee_erasure_adapter_service.py` (EmployeeErasureAdapter) |
| 13 | ST-API07-003-BE-05 | J01, P01, S03 | `employee_erasure_service.py` (EmployeeErasureService, CacheKeyService.build_key) |
| 14 | ST-API07-003-BE-11 | - | `__init__.py` (DeleteEmployeeDataService) |

## 5. The sub-tasks

### ST-API07-003-BE-01 DeleteEmployeeDataService (delete_employee_data_service.py)

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/libs/privacy/services/delete_employee_data_service.py` - New |
| Classes and methods | `DeleteEmployeeDataService`: `execute`, `_find_employee`, `_remove_data`, `_write_record`, `_fail`. Under 120 lines; each method under 30 |
| What to do | 1. Create `backend/libs/privacy/services/delete_employee_data_service.py`.<br>2. Write: `DeleteEmployeeDataService`: `execute`, `_find_employee`, `_remove_data`, `_write_record`, `_fail`.<br>3. Rule from the LLD: Under 120 lines; each method under 30.<br>4. Follow these method steps (LLD steps table of `DeleteEmployeeDataService.execute`):<br>&nbsp;&nbsp;1. Open one unit of work with the tenant set for row-level security (control A01, A04). Uses: UnitOfWorkService.run, TenantScopeService.apply_tenant (EPIC-SEC-01).<br>&nbsp;&nbsp;2. `_find_employee`: look up by tenant, id and group through the port; none gives `EmployeeNotFoundException` (the same for unknown, other tenant, already deleted; control A04 repeat has no second effect). Uses: EmployeeErasurePort.find.<br>&nbsp;&nbsp;3. `_remove_data`: delete templates, the employee row and the cache entry; the vector index entry goes with the row (control A02: no template remains in live store, index or cache). Uses: EmployeeErasurePort.remove_all, EmployeeErasureService.remove_all.<br>&nbsp;&nbsp;4. `_write_record`: insert the deletion record with id, requester, completion time and scope; no name, no template (control A02 minimisation). Uses: DeletionRecordRepository.add.<br>&nbsp;&nbsp;5. Write the audit entry inside the same unit (C-API07-04); if the log store cannot be written the whole deletion fails (control A09). Uses: DeletionAuditService.record_done.<br>&nbsp;&nbsp;6. Commit; return the deletion record id. Uses: UnitOfWorkService.<br>&nbsp;&nbsp;7. `_fail`: on any error roll back every earlier write, leave no record, write the failed entry in a new short transaction, raise `SERVICE_UNAVAILABLE` (control A04). Uses: DeletionAuditService.record_failed, base exception (EPIC-SEC-01).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first); ST-API07-003-BE-02; ST-API07-003-BE-05; ST-API07-003-BE-06; ST-API07-003-BE-08; ST-API07-004-BE-01; Reuse TenantScopeService (EPIC-SEC-01); Reuse UnitOfWorkService (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`): TC-API07-003-J01, TC-API07-003-P01, TC-API07-003-S01, TC-API07-003-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / steps table of `DeleteEmployeeDataService.execute` |
| OWASP | A04 · AC-SEC-API-07-06 · All-or-nothing deletion: every earlier write undone on failure; no record left; A04 · AC-SEC-API-07-07 · {blue}A repeated delete answers NOT_FOUND and writes no second record{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API07-003-S01) of `AC-SEC-API-07-06` passes, and `@owasp A04 AC-SEC-API-07-06` is in the class block of the pseudo-code; the security test `S02` (TC-API07-003-S02) of `AC-SEC-API-07-07` passes, and `@owasp A04 AC-SEC-API-07-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: make the second write fail and show the first is undone (`test_rollback_on_each_failing_step` or the case of the LLD for this card). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-003-BE-02 EmployeeErasurePort (employee_erasure_port.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/privacy/ports/employee_erasure_port.py` - New |
| Classes and methods | `EmployeeErasurePort`: `find`, `remove_all`. Protocol; what `privacy` needs from `employees` |
| What to do | 1. Create `backend/libs/privacy/ports/employee_erasure_port.py`.<br>2. Write: `EmployeeErasurePort`: `find`, `remove_all`.<br>3. Rule from the LLD: Protocol; what `privacy` needs from `employees`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-03 InMemoryEmployeeErasure (employee_erasure_fakes.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/ports/employee_erasure_fakes.py` - New |
| Classes and methods | `InMemoryEmployeeErasure`: `find`, `remove_all`. Test stand-in (rule B9) |
| What to do | 1. Create `backend/libs/privacy/ports/employee_erasure_fakes.py`.<br>2. Write: `InMemoryEmployeeErasure`: `find`, `remove_all`.<br>3. Rule from the LLD: Test stand-in (rule B9).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-04 EmployeeErasureAdapter (employee_erasure_adapter_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/services/employee_erasure_adapter_service.py` - New |
| Classes and methods | `EmployeeErasureAdapter`: `find`, `remove_all`. Fills the port by calling `libs.employees` through its door |
| What to do | 1. Create `backend/libs/pipeline/services/employee_erasure_adapter_service.py`.<br>2. Write: `EmployeeErasureAdapter`: `find`, `remove_all`.<br>3. Rule from the LLD: Fills the port by calling `libs.employees` through its door.<br>4. Per DR-09: {blue}Suggested{/blue}: the adapter in `libs/pipeline` also fills `PrivacyDeletionPort` of EPIC-TEN-02 (`delete_face_data(scope, employee_id)`) by one call to `DeleteEmployeeDataService.execute`, so the console side reaches the service through the port named in the register.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Write first, from ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`): TC-API07-003-J01, TC-API07-003-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-09: {blue}Suggested{/blue}: the adapter in `libs/pipeline` also fills `PrivacyDeletionPort` of EPIC-TEN-02 (`delete_face_data(scope, employee_id)`) by one call to `DeleteEmployeeDataService.execute`, so the console side reaches the service through the port named in the register. |

### ST-API07-003-BE-05 EmployeeErasureService (employee_erasure_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/employee_erasure_service.py` - New |
| Classes and methods | `EmployeeErasureService`: `find_for_erasure`, `remove_all`, `_drop_cache_entry`. Removes `face_templates` rows, the `employees` row and the cache entry in the caller's transaction. The index entry goes with the row (HNSW). Cache key: `CacheKeyService.build_key` (EPIC-API-08, stand-in below) |
| What to do | 1. Create `backend/libs/employees/services/employee_erasure_service.py`.<br>2. Write: `EmployeeErasureService`: `find_for_erasure`, `remove_all`, `_drop_cache_entry`.<br>3. Rule from the LLD: Removes `face_templates` rows, the `employees` row and the cache entry in the caller's transaction. The index entry goes with the row (HNSW). Cache key: `CacheKeyService.build_key` (EPIC-API-08, stand-in below).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first); Reuse CacheKeyService (EPIC-API-08) |
| Test first | Write first, from ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`): TC-API07-003-J01, TC-API07-003-P01, TC-API07-003-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-08 · Deletion leaves no template or key in live store, index or cache; backups expire in 7 days |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S03` (TC-API07-003-S03) of `AC-SEC-API-07-08` passes, and `@owasp A02 AC-SEC-API-07-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-06 EmployeeNotFoundException (employee_not_found_exception.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/employee_not_found_exception.py` - New (the epic says 'existing in the proof of concept'; the skeleton has no `errors/` folder in `libs/employees`) |
| Classes and methods | `EmployeeNotFoundException`. Reason `NOT_FOUND`; same answer for unknown, other tenant's and already-deleted id (rule B7) |
| What to do | 1. Create `backend/libs/employees/errors/employee_not_found_exception.py` (the epic says 'existing in the proof of concept'; the skeleton has no `errors/` folder in `libs/employees`).<br>2. Write: `EmployeeNotFoundException`.<br>3. Rule from the LLD: Reason `NOT_FOUND`; same answer for unknown, other tenant's and already-deleted id (rule B7).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-07 DeletionRecordModel (deletion_record_model.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/models/deletion_record_model.py` - New |
| Classes and methods | `DeletionRecordModel`. Table `deletion_records`: id, tenant_id, external_user_id, requested_by, completed_at, scope; {blue}suggested{/blue} column `requested_by_type` (user or key, TBD-API07-B06) |
| What to do | 1. Create `backend/libs/privacy/models/deletion_record_model.py`.<br>2. Write: `DeletionRecordModel`.<br>3. Rule from the LLD: Table `deletion_records`: id, tenant_id, external_user_id, requested_by, completed_at, scope; {blue}suggested{/blue} column `requested_by_type` (user or key, TBD-API07-B06).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Write first, from ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`): TC-API07-003-J01, TC-API07-003-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: time comes from the shared UTC clock (`ClockService.now_utc`, EPIC-SEC-01); one test with the clock at 23:00 local time. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-003-BE-08 DeletionRecordRepository (contract.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/repositories/deletion_record/contract.py` - New |
| Classes and methods | `DeletionRecordRepository`: `add`. Protocol (rule B5) |
| What to do | 1. Create `backend/libs/privacy/repositories/deletion_record/contract.py`.<br>2. Write: `DeletionRecordRepository`: `add`.<br>3. Rule from the LLD: Protocol (rule B5).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-09 DatabaseDeletionRecordRepository (database.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/repositories/deletion_record/database.py` - New |
| Classes and methods | `DatabaseDeletionRecordRepository`: `add`. The only code that touches `deletion_records`; tenant filter from `TenantScopeService` |
| What to do | 1. Create `backend/libs/privacy/repositories/deletion_record/database.py`.<br>2. Write: `DatabaseDeletionRecordRepository`: `add`.<br>3. Rule from the LLD: The only code that touches `deletion_records`; tenant filter from `TenantScopeService`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first); Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`): TC-API07-003-J01, TC-API07-003-P01, TC-API07-003-S04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-10 · The deletion record holds only id, requester, time and scope |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S04` (TC-API07-003-S04) of `AC-SEC-API-07-10` passes, and `@owasp A02 AC-SEC-API-07-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-10 __init__.py

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/repositories/deletion_record/__init__.py` - New |
| Classes and methods | Folder door of the entity |
| What to do | 1. Create `backend/libs/privacy/repositories/deletion_record/__init__.py`.<br>2. Write: Folder door of the entity.<br>3. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-11 DeleteEmployeeDataService (__init__.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/__init__.py` - Extend (keep: skeleton with empty `__all__`) |
| Classes and methods | Exports `DeleteEmployeeDataService` only (rule B17) |
| What to do | 1. Open `backend/libs/privacy/__init__.py` (keep: skeleton with empty `__all__`).<br>2. Write: Exports `DeleteEmployeeDataService` only (rule B17).<br>3. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first); ST-API07-003-BE-01 |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-003-BE-12 0019_privacy_deletion_records.py

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0019_privacy_deletion_records.py` - New (the folder holds `.gitkeep` only; revision number 0019 per DR-11) |
| Classes and methods | Functions `upgrade` and `downgrade`: create `deletion_records`, index `(tenant_id, completed_at)`, row-level security policy of migration 0004 (row_level_security). Built in Phase 1 (TBD-API07-B09) |
| What to do | 1. Create `backend/migrations/versions/0019_privacy_deletion_records.py` (the folder holds `.gitkeep` only; revision number 0019 per DR-11).<br>2. Write: Functions `upgrade` and `downgrade`: create `deletion_records`, index `(tenant_id, completed_at)`, row-level security policy of migration 0004 (row_level_security).<br>3. Rule from the LLD: Built in Phase 1 (TBD-API07-B09). |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | Write first, from ST-API07-003-BE-14 (`backend/tests/security/test_deletion_atomic.py`): TC-API07-003-J01, TC-API07-003-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: time comes from the shared UTC clock (`ClockService.now_utc`, EPIC-SEC-01); one test with the clock at 23:00 local time. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |
| Register | DR-11: LLD says migration `0009_privacy_deletion_records.py` and RLS of migration 0006; the register gives 0019 and 0004 |

### ST-API07-003-BE-13 Tests TestDeleteEmployeeDataService

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/privacy/services/test_delete_employee_data_service.py` - New |
| Classes and methods | `TestDeleteEmployeeDataService`: `test_removes_all_and_writes_record`, `test_rollback_on_each_failing_step`, `test_second_call_not_found`, `test_deactivated_is_not_deleted` |
| What to do | 1. Create `backend/libs/privacy/services/test_delete_employee_data_service.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_removes_all_and_writes_record`: removes all and writes record.<br>3. Write `test_rollback_on_each_failing_step`: rollback on each failing step.<br>4. Write `test_second_call_not_found`: second call not found.<br>5. Write `test_deactivated_is_not_deleted`: deactivated is not deleted.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-003-BE-14 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-003-J01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: make the second write fail and show the first is undone (`test_rollback_on_each_failing_step` or the case of the LLD for this card). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-003-BE-14 Tests TestDeletionAtomic

| Row | Content |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_deletion_atomic.py` - New |
| Classes and methods | `TestDeletionAtomic`: `test_failure_leaves_no_partial_record`, `test_repeat_writes_no_second_record`, `test_live_store_search_and_cache_clean`, `test_record_holds_no_name_or_template` |
| What to do | 1. Create `backend/tests/security/test_deletion_atomic.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_failure_leaves_no_partial_record`: failure leaves no partial record.<br>3. Write `test_repeat_writes_no_second_record`: repeat writes no second record.<br>4. Write `test_live_store_search_and_cache_clean`: live store search and cache clean.<br>5. Write `test_record_holds_no_name_or_template`: record holds no name or template.<br>6. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01, S02, S03, S04) as a placeholder, so each other card starts from it.<br>7. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-003-J01, TC-API07-003-P01, TC-API07-003-S01, TC-API07-003-S02, TC-API07-003-S03, TC-API07-003-S04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-003-BE-01 | AC-API07-003-01, AC-API07-003-02, AC-API07-003-03 | J01, P01, S01, S02 | `backend/libs/privacy/services/delete_employee_data_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-02 | supports the story | - | `backend/libs/privacy/ports/employee_erasure_port.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-03 | supports the story | - | `backend/libs/privacy/ports/employee_erasure_fakes.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-04 | AC-API07-003-01 | J01, P01 | `backend/libs/pipeline/services/employee_erasure_adapter_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-05 | AC-API07-003-01, AC-API07-003-04 | J01, P01, S03 | `backend/libs/employees/services/employee_erasure_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-06 | supports the story | - | `backend/libs/employees/errors/employee_not_found_exception.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-07 | AC-API07-003-01 | J01, P01 | `backend/libs/privacy/models/deletion_record_model.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-08 | supports the story | - | `backend/libs/privacy/repositories/deletion_record/contract.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-09 | AC-API07-003-01, AC-API07-003-05 | J01, P01, S04 | `backend/libs/privacy/repositories/deletion_record/database.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-10 | supports the story | - | `backend/libs/privacy/repositories/deletion_record/__init__.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-11 | supports the story | - | `backend/libs/privacy/__init__.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-12 | AC-API07-003-01 | J01, P01 | `backend/migrations/versions/0019_privacy_deletion_records.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-13 | AC-API07-003-01 | J01 | `backend/libs/privacy/services/test_delete_employee_data_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |
| ST-API07-003-BE-14 | AC-API07-003-01, AC-API07-003-02, AC-API07-003-03, AC-API07-003-04, AC-API07-003-05 | J01, P01, S01, S02, S03, S04 | `backend/tests/security/test_deletion_atomic.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-003-BE-14, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-003-01 | TBD-API07-B08: erasure of log rows by this call (Appendix B B-08) | Stand-in: Request carries no `scope`; value is stored as 'templates'; logs keep id by value. Resolved when: ABC decides Annex C open point 3. | Open |
| OP-003-02 | TBD-API07-B09: `deletion_records` built in Phase 1 (Appendix B B-09) | Stand-in: Built in Phase 1 (the HLD list says Phase 3). Resolved when: Structure and HLD list corrected. | Open |
| OP-003-03 | ST-API07-003-BE-04: DR-09 adds a duty to this card: {blue}Suggested{/blue}: the adapter in `libs/pipeline` also fills `PrivacyDeletionPort` of EPIC-TEN-02 (`delete_face_data(scope, employee_id)`) by one call to `DeleteEmployeeDataService.execute`, so the console side reaches the service through the port named in the register. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-003-04 | ST-API07-003-BE-12: LLD says migration `0009_privacy_deletion_records.py` and RLS of migration 0006; the register gives 0019 and 0004. | {blue}Write the register value (DR-11); LLD v0.2 folds it in.{/blue} | Open |
| OP-003-05 | ST-API07-003-BE-01: the LLD uses `TenantScopeService.apply_tenant`. | EPIC-SEC-01 LLD names `TenantContextService.bind`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
