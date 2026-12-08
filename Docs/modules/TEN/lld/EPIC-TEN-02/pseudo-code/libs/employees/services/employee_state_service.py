"""
@file     libs/employees/services/employee_state_service.py
@module   Session and credentials
@description
  Tenant Admin deactivates or reactivates an employee (server).
  In plain words: Tenant Admin deactivates or reactivates an employee (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/services/employee_state_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-003
@subtask  ST-TEN02-003-BE-02
@contract C-TEN02-03
"""

class EmployeeStateService:
    """
    @class EmployeeStateService
    @story US-TEN02-003
    @subtask ST-TEN02-003-BE-02
    @contract C-TEN02-03
    @owasp A04 AC-SEC-TEN-09-09
    In plain words: Tenant Admin deactivates or reactivates an employee (server).
    @dependencies none
    Class RTM: US-TEN02-003 | ST-TEN02-003-BE-02 | C-TEN02-03 | A04 AC-SEC-TEN-09-09
    """

    def set_state(self):
        """
        @method EmployeeStateService.set_state
        @story US-TEN02-003
        """
        # TODO: step 1: Guard as in 6.2 step 1; validate state is exactly `active` or `deactivated` (uses RolePermissionPolicy.is_allowed; EmployeeStateRequest)
        # TODO: step 2: Read the employee inside the tenant scope (uses EmployeeRepository.get)
        # TODO: step 3: If the wanted state equals the current state: return the current row, write nothing (uses EmployeeStateService.set_state)
        # TODO: step 4: Unit of work: set the status, write the audit entry (deactivated or reactivated), commit (uses DatabaseEmployeeRepository.set_state; AuditService.record)
        # TODO: step 5: Reply with employee_id and state (uses EmployeePresenter.present_item)
        raise NotImplementedError

