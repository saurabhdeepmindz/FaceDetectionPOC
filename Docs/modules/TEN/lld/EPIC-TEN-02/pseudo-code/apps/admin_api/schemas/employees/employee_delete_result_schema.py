"""
@file     apps/admin_api/schemas/employees/employee_delete_result_schema.py
@module   Audit and logging
@description
  Tenant Admin starts the permanent removal of an employee's face data (server entry).
  In plain words: Tenant Admin starts the permanent removal of an employee's face data (server entry). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/schemas/employees/employee_delete_result_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-004
@subtask  ST-TEN02-004-BE-03
@contract C-TEN02-04
"""

class EmployeeDeleteResult:
    """
    @class EmployeeDeleteResult
    @story US-TEN02-004
    @subtask ST-TEN02-004-BE-03
    @contract C-TEN02-04
    In plain words: Tenant Admin starts the permanent removal of an employee's face data (server entry).
    @dependencies none
    Class RTM: US-TEN02-004 | ST-TEN02-004-BE-03 | C-TEN02-04
    """

    def employee_id(self):
        """
        @method EmployeeDeleteResult.employee_id
        @story US-TEN02-004
        """
        # TODO: steps of EmployeeDeleteResult.employee_id as the LLD slice describes them
        raise NotImplementedError

    def result(self):
        """
        @method EmployeeDeleteResult.result
        @story US-TEN02-004
        """
        # TODO: steps of EmployeeDeleteResult.result as the LLD slice describes them
        raise NotImplementedError

    def deletion_record_id(self):
        """
        @method EmployeeDeleteResult.deletion_record_id
        @story US-TEN02-004
        """
        # TODO: steps of EmployeeDeleteResult.deletion_record_id as the LLD slice describes them
        raise NotImplementedError

