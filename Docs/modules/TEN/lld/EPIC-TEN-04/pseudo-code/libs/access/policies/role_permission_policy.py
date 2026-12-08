"""
@file     libs/access/policies/role_permission_policy.py
@module   Platform security
@description
  RolePermissionPolicy add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none.
  In plain words: RolePermissionPolicy add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-06
@contract C-TEN04-01
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-06
    @contract C-TEN04-01
    @owasp A01 AC-SEC-TEN-11-01
    @owasp A01 AC-SEC-TEN-11-01
    @owasp A01 AC-SEC-TEN-11-10
    In plain words: RolePermissionPolicy add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none.
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-06 | C-TEN04-01 | A01 AC-SEC-TEN-11-01; A01 AC-SEC-TEN-11-01; A01 AC-SEC-TEN-11-10
    """

    def run(self):
        """
        @method RolePermissionPolicy.run
        @story US-TEN04-001
        """
        # TODO: A Viewer cannot add: the server refuses and writes a security-log entry
        raise NotImplementedError

