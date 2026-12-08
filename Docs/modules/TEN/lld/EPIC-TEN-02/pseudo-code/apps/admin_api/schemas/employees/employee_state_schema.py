"""
@file     apps/admin_api/schemas/employees/employee_state_schema.py
@module   Session and credentials
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/schemas/employees/employee_state_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-003
@subtask  ST-TEN02-003-BE-01
@contract C-TEN02-03
"""

class EmployeeStateRequest:
    """
    @class EmployeeStateRequest
    @story US-TEN02-003
    @subtask ST-TEN02-003-BE-01
    @contract C-TEN02-03
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN02-003 | ST-TEN02-003-BE-01 | C-TEN02-03
    """

    def state(self):
        """
        @method EmployeeStateRequest.state
        @story US-TEN02-003
        """
        # TODO: steps of EmployeeStateRequest.state as the LLD slice describes them
        raise NotImplementedError

