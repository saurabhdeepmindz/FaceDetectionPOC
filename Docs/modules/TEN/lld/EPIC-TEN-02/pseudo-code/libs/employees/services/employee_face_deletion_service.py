"""
@file     libs/employees/services/employee_face_deletion_service.py
@module   Audit and logging
@description
  Tenant Admin starts the permanent removal of an employee's face data (server entry).
  In plain words: Tenant Admin starts the permanent removal of an employee's face data (server entry). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/services/employee_face_deletion_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-004
@subtask  ST-TEN02-004-BE-04
@contract C-TEN02-04
"""

class EmployeeFaceDeletionService:
    """
    @class EmployeeFaceDeletionService
    @story US-TEN02-004
    @subtask ST-TEN02-004-BE-04
    @contract C-TEN02-04
    @owasp A09 AC-SEC-TEN-09-11
    @owasp A09 AC-SEC-TEN-09-12
    In plain words: Tenant Admin starts the permanent removal of an employee's face data (server entry).
    @dependencies none
    Class RTM: US-TEN02-004 | ST-TEN02-004-BE-04 | C-TEN02-04 | A09 AC-SEC-TEN-09-11; A09 AC-SEC-TEN-09-12
    """

    def start_deletion(self):
        """
        @method EmployeeFaceDeletionService.start_deletion
        @story US-TEN02-004
        """
        # TODO: step 1: Guard: role employees.delete (Tenant Admin only), tenant writable; validate employee_id and reason (1 to 500, not only spaces, plain text) (uses RolePermissionPolicy.is_allowed; EmployeeDeleteRequest.require_reason)
        # TODO: step 2: Read the employee inside the tenant scope (uses EmployeeRepository.get)
        # TODO: step 3: Open a unit of work; call the deletion of EPIC-API-07 for this tenant and employee (uses UnitOfWork.begin; PrivacyDeletionPort.delete_face_data)
        # TODO: step 4: If the outcome is done: write the audit entry with employee id, reason, result (no name, no face data) in the same unit of work; commit (uses AuditService.record (EmployeeAuditAction.face_data_deletion))
        # TODO: step 5: If the outcome is failed: roll back, then write a separate audit entry with result failed and the reason; reply result failed (uses EmployeeFaceDeletionService.record_outcome)
        # TODO: step 6: Employee already without face data: reply done with the same deletion record, no second effect (uses PrivacyDeletionPort.delete_face_data (idempotent by contract))
        # TODO: step 7: Reply employee_id, result, deletion_record_id (uses EmployeeDeleteResult)
        raise NotImplementedError

    def record_outcome(self):
        """
        @method EmployeeFaceDeletionService.record_outcome
        @story US-TEN02-004
        """
        # TODO: The deletion entry holds employee id, reason, user, time, result and no name
        raise NotImplementedError

