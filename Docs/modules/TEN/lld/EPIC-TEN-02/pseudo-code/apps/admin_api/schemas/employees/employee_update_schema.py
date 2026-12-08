"""
@file     apps/admin_api/schemas/employees/employee_update_schema.py
@module   Input handling
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/schemas/employees/employee_update_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-002
@subtask  ST-TEN02-002-BE-03
@contract C-TEN02-02
"""

class EmployeeUpdateRequest:
    """
    @class EmployeeUpdateRequest
    @story US-TEN02-002
    @subtask ST-TEN02-002-BE-03
    @contract C-TEN02-02
    @owasp A03 AC-SEC-TEN-09-07
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN02-002 | ST-TEN02-002-BE-03 | C-TEN02-02 | A03 AC-SEC-TEN-09-07
    """

    def validate_text(self):
        """
        @method EmployeeUpdateRequest.validate_text
        @story US-TEN02-002
        """
        # TODO: Name, group and custom details: type, length, no markup; unknown fields refused; refusal names the field; stored text is shown as text
        raise NotImplementedError

    def version(self):
        """
        @method EmployeeUpdateRequest.version
        @story US-TEN02-002
        """
        # TODO: Name, group and custom details: type, length, no markup; unknown fields refused; refusal names the field; stored text is shown as text
        raise NotImplementedError

