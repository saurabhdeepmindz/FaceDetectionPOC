"""
@file     libs/access/policies/role_permission_policy.py
@module   Platform security
@description
  RolePermissionPolicy add permission employees.enrol (20001 only); 20002; 10001; 10002 have none.
  In plain words: RolePermissionPolicy add permission employees.enrol (20001 only); 20002; 10001; 10002 have none. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-09
@contract C-TEN03-01
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-09
    @contract C-TEN03-01
    @owasp A01 AC-SEC-TEN-10-01
    @owasp A01 AC-SEC-TEN-10-01
    @owasp A01 AC-SEC-TEN-10-01
    @owasp A01 AC-SEC-TEN-10-13
    In plain words: RolePermissionPolicy add permission employees.enrol (20001 only); 20002; 10001; 10002 have none.
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-09 | C-TEN03-01 | A01 AC-SEC-TEN-10-01; A01 AC-SEC-TEN-10-01; A01 AC-SEC-TEN-10-01; A01 AC-SEC-TEN-10-13
    """

    def run(self):
        """
        @method RolePermissionPolicy.run
        @story US-TEN03-001
        """
        # TODO: A Viewer or any role without employees.enrol cannot enrol, replace or bulk upload; refusal writes a security-log entry
        raise NotImplementedError

