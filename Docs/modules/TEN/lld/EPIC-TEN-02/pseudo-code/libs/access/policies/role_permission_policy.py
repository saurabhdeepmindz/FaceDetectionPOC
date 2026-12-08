"""
@file     libs/access/policies/role_permission_policy.py
@module   Platform security
@description
  RolePermissionPolicy; employees:  add permissions employees.read (20001, 20002) and employees.write; 10001 and 10002 have none.
  In plain words: RolePermissionPolicy; employees:  add permissions employees.read (20001, 20002) and employees.write; 10001 and 10002 have none. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-05
@contract C-TEN02-01
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-05
    @contract C-TEN02-01
    @owasp A01 AC-SEC-TEN-09-02
    @owasp A01 AC-SEC-TEN-09-02
    @owasp A01 AC-SEC-TEN-09-13
    In plain words: part of RolePermissionPolicy; employees:  add permissions employees.read (20001, 20002) and employees.write; 10001 and 10002 have none.
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-05 | C-TEN02-01 | A01 AC-SEC-TEN-09-02; A01 AC-SEC-TEN-09-02; A01 AC-SEC-TEN-09-13
    """

    def delete(self):
        """
        @method RolePermissionPolicy.delete
        @story US-TEN02-001
        """
        # TODO: A Viewer cannot edit or change state: the server refuses and writes a security-log entry
        raise NotImplementedError

class employees:
    """
    @class employees
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-05
    @contract C-TEN02-01
    In plain words: part of RolePermissionPolicy; employees:  add permissions employees.read (20001, 20002) and employees.write; 10001 and 10002 have none.
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-05 | C-TEN02-01
    """

    def run(self):
        """
        @method employees.run
        @story US-TEN02-001
        """
        # TODO: steps of employees.run as the LLD slice describes them
        raise NotImplementedError

