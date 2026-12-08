"""
@file     apps/admin_api/dependencies/platform_role_dependency.py
@module   Access control
@description
  Platform administrator reads the tenant list with search and status filter.
  In plain words: Platform administrator reads the tenant list with search and status filter. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/dependencies/platform_role_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-02
@contract C-PLT01-01
"""

class platform_role_dependency:
    """
    @class platform_role_dependency
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-02
    @contract C-PLT01-01
    @owasp A01 AC-SEC-PLT-05-01
    @owasp A01 AC-SEC-PLT-04-01
    In plain words: Platform administrator reads the tenant list with search and status filter.
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-02 | C-PLT01-01 | A01 AC-SEC-PLT-05-01; A01 AC-SEC-PLT-04-01
    """

    def require_platform_read(self):
        """
        @method platform_role_dependency.require_platform_read
        @story US-PLT01-001
        """
        # TODO: Only a Platform Super Administrator may create, suspend, reactivate or offboard; any other caller is refused on the server and the refusal is written to the audit log
        raise NotImplementedError

    def require_super_admin(self):
        """
        @method platform_role_dependency.require_super_admin
        @story US-PLT01-001
        """
        # TODO: Only a Platform Super Administrator may create, suspend, reactivate or offboard; any other caller is refused on the server and the refusal is written to the audit log
        raise NotImplementedError

