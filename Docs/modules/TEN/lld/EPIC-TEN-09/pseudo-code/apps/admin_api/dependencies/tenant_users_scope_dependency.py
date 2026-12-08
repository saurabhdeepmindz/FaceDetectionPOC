"""
@file     apps/admin_api/dependencies/tenant_users_scope_dependency.py
@module   Access control
@description
  require_user_admin [security].
  In plain words: require_user_admin [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/apps/admin_api/dependencies/tenant_users_scope_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-02
@contract C-TEN09-01
"""

class tenant_users_scope_dependency:
    """
    @class tenant_users_scope_dependency
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-02
    @contract C-TEN09-01
    @owasp A01 AC-SEC-TEN-16-01
    @owasp A01 AC-SEC-TEN-16-02
    @owasp A01 AC-SEC-TEN-16-03
    In plain words: require_user_admin [security].
    @dependencies none
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-02 | C-TEN09-01 | A01 AC-SEC-TEN-16-01; A01 AC-SEC-TEN-16-02; A01 AC-SEC-TEN-16-03
    """

    def require_user_reader(self):
        """
        @method tenant_users_scope_dependency.require_user_reader
        @story US-TEN09-001
        """
        # TODO: A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded
        raise NotImplementedError

