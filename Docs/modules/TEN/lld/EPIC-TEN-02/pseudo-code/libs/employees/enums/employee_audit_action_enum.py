"""
@file     libs/employees/enums/employee_audit_action_enum.py
@module   Input handling
@description
  Tenant Admin changes an employee's name, group and custom details (server).
  In plain words: Tenant Admin changes an employee's name, group and custom details (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/enums/employee_audit_action_enum.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-002
@subtask  ST-TEN02-002-BE-09
@contract C-TEN02-02
"""

class EmployeeAuditAction:
    """
    @class EmployeeAuditAction
    @story US-TEN02-002
    @subtask ST-TEN02-002-BE-09
    @contract C-TEN02-02
    In plain words: Tenant Admin changes an employee's name, group and custom details (server).
    @dependencies none
    Class RTM: US-TEN02-002 | ST-TEN02-002-BE-09 | C-TEN02-02
    """

    def updated(self):
        """
        @method EmployeeAuditAction.updated
        @story US-TEN02-002
        """
        # TODO: steps of EmployeeAuditAction.updated as the LLD slice describes them
        raise NotImplementedError

    def deactivated(self):
        """
        @method EmployeeAuditAction.deactivated
        @story US-TEN02-002
        """
        # TODO: steps of EmployeeAuditAction.deactivated as the LLD slice describes them
        raise NotImplementedError

    def reactivated(self):
        """
        @method EmployeeAuditAction.reactivated
        @story US-TEN02-002
        """
        # TODO: steps of EmployeeAuditAction.reactivated as the LLD slice describes them
        raise NotImplementedError

    def face_data_deletion(self):
        """
        @method EmployeeAuditAction.face_data_deletion
        @story US-TEN02-002
        """
        # TODO: steps of EmployeeAuditAction.face_data_deletion as the LLD slice describes them
        raise NotImplementedError

    def refused(self):
        """
        @method EmployeeAuditAction.refused
        @story US-TEN02-002
        """
        # TODO: steps of EmployeeAuditAction.refused as the LLD slice describes them
        raise NotImplementedError

