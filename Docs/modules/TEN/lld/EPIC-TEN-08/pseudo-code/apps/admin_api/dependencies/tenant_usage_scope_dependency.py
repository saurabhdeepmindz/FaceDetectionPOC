"""
@file     apps/admin_api/dependencies/tenant_usage_scope_dependency.py
@module   Access control
@description
  tenant_usage_scope_dependency require_tenant_scope [security].
  In plain words: tenant_usage_scope_dependency require_tenant_scope [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/apps/admin_api/dependencies/tenant_usage_scope_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-02
@contract C-TEN08-01
"""

class tenant_usage_scope_dependency:
    """
    @class tenant_usage_scope_dependency
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-02
    @contract C-TEN08-01
    @owasp A01 AC-SEC-TEN-15-01
    @owasp A01 AC-SEC-TEN-15-02
    @owasp A01 AC-SEC-TEN-15-04
    In plain words: tenant_usage_scope_dependency require_tenant_scope [security].
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-02 | C-TEN08-01 | A01 AC-SEC-TEN-15-01; A01 AC-SEC-TEN-15-02; A01 AC-SEC-TEN-15-04
    """

    def run(self):
        """
        @method tenant_usage_scope_dependency.run
        @story US-TEN08-001
        """
        # TODO: A user of tenant A cannot reach tenant B: the tenant comes from the session, request identifiers are ignored and recorded
        raise NotImplementedError

