"""
@file     apps/admin_api/schemas/employees/employee_delete_schema.py
@module   Audit and logging
@description
  Tenant Admin starts the permanent removal of an employee's face data (server entry).
  In plain words: Tenant Admin starts the permanent removal of an employee's face data (server entry). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/schemas/employees/employee_delete_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-004
@subtask  ST-TEN02-004-BE-02
@contract C-TEN02-04
"""

class EmployeeDeleteRequest:
    """
    @class EmployeeDeleteRequest
    @story US-TEN02-004
    @subtask ST-TEN02-004-BE-02
    @contract C-TEN02-04
    @owasp A04 AC-SEC-TEN-09-12
    In plain words: Tenant Admin starts the permanent removal of an employee's face data (server entry).
    @dependencies none
    Class RTM: US-TEN02-004 | ST-TEN02-004-BE-02 | C-TEN02-04 | A04 AC-SEC-TEN-09-12
    """

    def require_reason(self):
        """
        @method EmployeeDeleteRequest.require_reason
        @story US-TEN02-004
        """
        # TODO: Deletion without a reason is refused by the server
        raise NotImplementedError

