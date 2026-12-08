# Sub-tasks US-API01-005: Integrator developer enrols an existing ID again and the face is replaced, all or nothing

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want enrolling an existing employee ID to replace the stored face, and a failed attempt to leave the old face as it was, so that the employee is never left half-changed.*

| Item | Value |
|---|---|
| Story | US-API01-005 Integrator developer enrols an existing ID again and the face is replaced, all or nothing (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 10 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07, BE-08, BE-09, BE-10) |
| Test-pack card | ST-API01-005-BE-09 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-005-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-005-01 | AC-API-01-12 | Given an employee already enrolled in the group under that external_user_id, when the same ID is enrolled again with an accepted photo, then the stored face is replaced (one current template), the number of employees is unchanged, and a later check matches the new face and no longer the old one. | TC-API01-005-J01 (unit, `backend/libs/employees/services/test_enrollment_service.py`); TC-API01-005-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-005-BE-06, ST-API01-005-BE-02, ST-API01-005-BE-05, ST-API01-005-BE-09 |
| {blue}AC-US-API01-005-02{/blue} | {blue}AC-API-01-13{/blue} | {blue}Given an employee already enrolled and a new photo that is refused, when the call returns, then the face stored before is left unchanged and still matches.{/blue} | TC-API01-005-J02 (unit, `backend/libs/employees/services/test_enrollment_service.py`); TC-API01-005-P02 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-005-BE-06, ST-API01-005-BE-02, ST-API01-005-BE-09 |
| AC-US-API01-005-03 | AC-API-01-15 | Given the database is unavailable, when an enrolment is sent, then the reply is HTTP 503 SERVICE_UNAVAILABLE and nothing is half-written (employee and template are written together or not at all). | TC-API01-005-J03 (unit, `backend/libs/employees/services/test_enrollment_service.py`); TC-API01-005-P03 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-005-BE-06, ST-API01-005-BE-03, ST-API01-005-BE-05, ST-API01-005-BE-09 |
| AC-US-API01-005-04 | AC-SEC-API-01-11 | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API01-005-S01 (security test, `backend/tests/security/`) | ST-API01-005-BE-06, ST-API01-005-BE-09 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse UnitOfWork.run (EPIC-SEC-01) | ST-API01-005-BE-06, ST-API01-005-BE-10 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-005-BE-09 | all cases of the story as placeholders: TC-API01-005-J01/TC-API01-005-P01, TC-API01-005-J02/TC-API01-005-P02, TC-API01-005-J03/TC-API01-005-P03, TC-API01-005-S01 | tests of backend/libs/employees/services/test_enrollment_service.py |
| 2 | ST-API01-005-BE-01 | cases of the test-pack card stay green | backend/libs/employees/models/employee_model.py |
| 3 | ST-API01-005-BE-02 | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02 | backend/libs/employees/repositories/employee/contract.py |
| 4 | ST-API01-005-BE-03 | TC-API01-005-J03, TC-API01-005-P03 | backend/libs/employees/repositories/employee/database.py |
| 5 | ST-API01-005-BE-04 | cases of the test-pack card stay green | backend/libs/employees/repositories/employee/__init__.py |
| 6 | ST-API01-005-BE-05 | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J03, TC-API01-005-P03 | backend/libs/employees/ports/enrollment_port.py |
| 7 | ST-API01-005-BE-06 | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02, TC-API01-005-J03, TC-API01-005-P03, TC-API01-005-S01 | backend/libs/employees/services/enrollment_service.py |
| 8 | ST-API01-005-BE-07 | cases of the test-pack card stay green | backend/libs/employees/errors/duplicate_employee_exception.py |
| 9 | ST-API01-005-BE-08 | cases of the test-pack card stay green | backend/libs/employees/errors/employee_deactivated_exception.py |
| 10 | ST-API01-005-BE-10 | cases of the test-pack card stay green | UnitOfWork.run |

## 5. The sub-tasks

### ST-API01-005-BE-01 EmployeeModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/models/employee_model.py` (New) |
| Classes and methods | EmployeeModel (table employees) |
| What to do | Write the SQLAlchemy model of the table with a tenant id column, the keys and indexes the LLD names. No photo column exists.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>**Per DR-08:** The group id is the site id as text (the flat group model); there is no groups table in Phase 1 and no foreign key to one. One group per employee. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-005-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. |

### ST-API01-005-BE-02 EmployeeRepository.get_for_update

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/employee/contract.py` (New) |
| Classes and methods | EmployeeRepository.get_for_update; EmployeeRepository.create; EmployeeRepository.update_details |
| What to do | Write the repository contract (a `typing.Protocol`) with the methods named. Every query carries the tenant id.<br>Steps (from LLD 6.3, EnrollmentService.store (US-API01-004 and 005); idempotency_dependency (US-API01-006)):<br>1. Read the employee by (tenant, group_id, external_user_id) with a row lock (EmployeeRepository.get_for_update)<br>2. Two different keys for the same new ID are still safe: the row lock and the unique key give one employee (EmployeeRepository.get_for_update) |
| Depends on | None (no other card needed) |
| Test first | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02 (written first in ST-API01-005-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 table "Steps: EnrollmentService.store (US-API01-004 and 005)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-03 DatabaseEmployeeRepository.get_for_update

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/employee/database.py` (New) |
| Classes and methods | DatabaseEmployeeRepository.get_for_update; DatabaseEmployeeRepository.create; DatabaseEmployeeRepository.update_details |
| What to do | Write the database class that satisfies the contract. Every query is filtered by the tenant id; use bound parameters only.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>**Per DR-08:** The group id is the site id as text (the flat group model); there is no groups table in Phase 1 and no foreign key to one. One group per employee. |
| Depends on | ST-API01-005-BE-02 |
| Test first | TC-API01-005-J03, TC-API01-005-P03 (written first in ST-API01-005-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. |

### ST-API01-005-BE-04 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/repositories/employee/__init__.py` (New) |
| Classes and methods | door of the employee repository |
| What to do | Write the small door file of this repository folder: it exposes the contract and the database class only.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-005-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-05 EnrollmentPort.store

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/ports/enrollment_port.py` (New) |
| Classes and methods | EnrollmentPort.store; EnrollCommand; EnrollResult |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.3, EnrollmentService.store (US-API01-004 and 005)):<br>1. Return the template version and whether the employee was created or replaced. Images are not an input of this class (EnrollResult) |
| Depends on | None (no other card needed) |
| Test first | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J03, TC-API01-005-P03 (written first in ST-API01-005-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 table "Steps: EnrollmentService.store (US-API01-004 and 005)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-06 EnrollmentService.store

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/enrollment_service.py` (New) |
| Classes and methods | EnrollmentService.store; EnrollmentService._upsert_employee; EnrollmentService._replace_template |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.3, EnrollmentService.store (US-API01-004 and 005)):<br>1. Open a unit of work bound to the tenant of the key (sets `app.tenant_id` for row-level security) (UnitOfWork.run)<br>2. Read the employee by (tenant, group_id, external_user_id) with a row lock (EmployeeRepository.get_for_update)<br>3. If found and deactivated: refuse (stand-in for TBD-API01-03). If found: update name and details. If missing: create (EnrollmentService._upsert_employee)<br>4. Mark the old template not current; write the new template as current with model version and quality figures (EnrollmentService._replace_template)<br>5. Commit. On any failure roll back both rows and raise a 503 error; on a refused photo this method is never reached, so the old face stays (UnitOfWork.run)<br>6. Return the template version and whether the employee was created or replaced. Images are not an input of this class (EnrollResult)<br>Controls built here: Employee and template are written together or not at all; a refused photo leaves the old face |
| Depends on | ST-API01-005-BE-02; ST-API01-005-BE-05; Reuse UnitOfWork.run (EPIC-SEC-01) |
| Test first | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02, TC-API01-005-J03, TC-API01-005-P03, TC-API01-005-S01 (written first in ST-API01-005-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 table "Steps: EnrollmentService.store (US-API01-004 and 005)" |
| OWASP | A04 · AC-SEC-API-01-11 · Employee and template are written together or not at all; a refused photo leaves the old face |
| Prevention checks | Rollback test: make the second write fail (template write) and show the first (employee row) is undone: TestEnrollmentService.test_rollback_on_failure. |
| Done when | the security test `S01` of `AC-SEC-API-01-11` passes, and `@owasp A04 AC-SEC-API-01-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-07 DuplicateEmployeeException.__init__

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/duplicate_employee_exception.py` (New) |
| Classes and methods | DuplicateEmployeeException.__init__ |
| What to do | Write the exception class named. It carries the code and a message that is safe to show.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-005-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-08 EmployeeDeactivatedException.__init__

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/employee_deactivated_exception.py` (New) |
| Classes and methods | EmployeeDeactivatedException.__init__ |
| What to do | Write the exception class named. It carries the code and a message that is safe to show.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-005-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-09 TestEnrollmentService.test_replace_swaps_template

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/test_enrollment_service.py` (New) |
| Classes and methods | TestEnrollmentService.test_replace_swaps_template; TestEnrollmentService.test_rollback_on_failure; TestEnrollmentService.test_refusal_leaves_old_face |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-005-J01/TC-API01-005-P01, TC-API01-005-J02/TC-API01-005-P02, TC-API01-005-J03/TC-API01-005-P03, TC-API01-005-S01; named tests: TestEnrollmentService.test_replace_swaps_template; TestEnrollmentService.test_rollback_on_failure; TestEnrollmentService.test_refusal_leaves_old_face |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-005-BE-10 Wire UnitOfWork.run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/libs/employees/services/enrollment_service.py` (the wiring site, EnrollmentService.store); built in backend/libs/database/services/ (EPIC-SEC-01, repeat-protection and unit-of-work helpers; name suggested) (not changed here) |
| Classes and methods | UnitOfWork.run (platform class; contract -) |
| What to do | Do not rebuild `UnitOfWork.run`. Call it from EnrollmentService.store (built by backend/libs/database/services/ (EPIC-SEC-01, repeat-protection and unit-of-work helpers; name suggested)). The card is the wiring and the test that proves the control. |
| Depends on | Reuse UnitOfWork.run (EPIC-SEC-01) |
| Test first | No case of its own; the cases of ST-API01-005-BE-09 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 reuse table (wiring row of UnitOfWork.run) |
| Prevention checks | Rollback test: make the second write fail and show the first is undone; the reply is 503 and nothing is half-written. |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-005-BE-01 | supporting | covered by ST-API01-005-BE-09 | backend/libs/employees/models/employee_model.py | 6.3 |
| ST-API01-005-BE-02 | AC-US-API01-005-01, AC-US-API01-005-02 | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02 | backend/libs/employees/repositories/employee/contract.py | 6.3 |
| ST-API01-005-BE-03 | AC-US-API01-005-03 | TC-API01-005-J03, TC-API01-005-P03 | backend/libs/employees/repositories/employee/database.py | 6.3 |
| ST-API01-005-BE-04 | supporting | covered by ST-API01-005-BE-09 | backend/libs/employees/repositories/employee/__init__.py | 6.3 |
| ST-API01-005-BE-05 | AC-US-API01-005-01, AC-US-API01-005-03 | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J03, TC-API01-005-P03 | backend/libs/employees/ports/enrollment_port.py | 6.3 |
| ST-API01-005-BE-06 | AC-US-API01-005-01, AC-US-API01-005-02, AC-US-API01-005-03, AC-US-API01-005-04 | TC-API01-005-J01, TC-API01-005-P01, TC-API01-005-J02, TC-API01-005-P02, TC-API01-005-J03, TC-API01-005-P03, TC-API01-005-S01 | backend/libs/employees/services/enrollment_service.py | 6.3 |
| ST-API01-005-BE-07 | supporting | covered by ST-API01-005-BE-09 | backend/libs/employees/errors/duplicate_employee_exception.py | 6.3 |
| ST-API01-005-BE-08 | supporting | covered by ST-API01-005-BE-09 | backend/libs/employees/errors/employee_deactivated_exception.py | 6.3 |
| ST-API01-005-BE-09 | supporting | covered by ST-API01-005-BE-09 | backend/libs/employees/services/test_enrollment_service.py | 6.3 |
| ST-API01-005-BE-10 | supporting | covered by ST-API01-005-BE-09 | UnitOfWork.run | 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-API01-03 (Appendix B items 2 and 10: same ID in another group; deactivated employee) | {blue}Stand-in Update inside the group; refuse the deactivated employee behind settings `same_id_scope`, `deactivated_policy` read by `EnrollmentService` until: Product owner decides{/blue} | |
| 2 | LLD open point 2: Same ID in another group. FR-011.4 says an existing user ID is updated; Annex C C.2 makes the key (tenant, group_id, external_user_id), so the same ID in another group would be a new employee. | {blue}Decide: one ID per tenant (update, even if the group changes), or one ID per group. Say what the reply states.{/blue} | |
| 3 | LLD open point 10: Deactivated employee re-enrolled. FR-013.3 (blue) deactivates an employee; what enrolment does to a deactivated one is not stated. | {blue}Suggested: refuse with a clear code until reactivated, or reactivate with the new photo (decide).{/blue} | |
| 4 | ST-API01-005-BE-01: LLD says (tenant, group_id, external_user_id) after Annex C groups. The register (DR-08) is used on the card. | {blue}Fold DR-08 into LLD v0.2{/blue} | |
| 5 | ST-API01-005-BE-03: LLD says (tenant, group_id, external_user_id) after Annex C groups. The register (DR-08) is used on the card. | {blue}Fold DR-08 into LLD v0.2{/blue} | |
| 6 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
