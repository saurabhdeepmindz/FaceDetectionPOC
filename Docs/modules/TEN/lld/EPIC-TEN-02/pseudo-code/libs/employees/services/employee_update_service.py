"""
@file     libs/employees/services/employee_update_service.py
@module   Input handling
@description
  Tenant Admin changes an employee's name, group and custom details (server).
  In plain words: Tenant Admin changes an employee's name, group and custom details (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/services/employee_update_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-002
@subtask  ST-TEN02-002-BE-05
@contract C-TEN02-02
"""

class EmployeeUpdateService:
    """
    @class EmployeeUpdateService
    @story US-TEN02-002
    @subtask ST-TEN02-002-BE-05
    @contract C-TEN02-02
    @owasp A01 AC-SEC-TEN-09-08
    @owasp A03 AC-SEC-TEN-09-08
    @owasp A09 AC-SEC-TEN-09-11
    In plain words: Tenant Admin changes an employee's name, group and custom details (server).
    @dependencies none
    Class RTM: US-TEN02-002 | ST-TEN02-002-BE-05 | C-TEN02-02 | A01 AC-SEC-TEN-09-08; A03 AC-SEC-TEN-09-08; A09 AC-SEC-TEN-09-11
    """

    def update_details(self):
        """
        @method EmployeeUpdateService.update_details
        @story US-TEN02-002
        """
        # TODO: step 1: Guard: session, role employees.write (Tenant Admin only), tenant writable (not suspended) (uses RolePermissionPolicy.is_allowed; tenant_writable_dependency)
        # TODO: step 2: Validate body: name 1 to 100, group_id required, custom_details 0 to 500, version integer; unknown fields and a body that names another employee id are refused; markup characters are refused (uses EmployeeUpdateRequest.validate_text)
        # TODO: step 3: Validate employee_id in the path (1 to 64 of letters, digits, dot, dash, underscore) before any lookup (uses employees_router.patch_employee (path type))
        # TODO: step 4: Read the employee inside the tenant scope; absent gives NOT_FOUND (also for another tenant: same answer) (uses EmployeeRepository.get)
        # TODO: step 5: Check the group: it exists, belongs to the tenant and is active, or it is the group the employee already has (uses EmployeeUpdateService.check_group; GroupDirectoryPort.get_group)
        # TODO: step 6: Open a unit of work; UPDATE where id, tenant and version match; no row changed means conflict (a second read tells NOT_FOUND from CONFLICT) (uses UnitOfWork.begin; DatabaseEmployeeRepository.update_details)
        # TODO: step 7: Write the audit entry (who, what: old and new values, when, result) in the same unit of work (uses AuditService.record)
        # TODO: step 8: Commit; present the row without any face field (uses EmployeePresenter.present_item)
        # TODO: step 9: On any refusal after step 1, write a refusal audit entry in its own transaction (uses AuditService.record (EmployeeAuditAction.refused))
        raise NotImplementedError

    def check_group(self):
        """
        @method EmployeeUpdateService.check_group
        @story US-TEN02-002
        """
        # TODO: An edit naming a group of another tenant or an unknown group is refused; the earlier group is kept
        raise NotImplementedError

