"""
@file     libs/common/models/tenant_scope_model.py
@module   Access control
@description
  Access control: tenant scope and record isolation.
  In plain words: Access control: tenant scope and record isolation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/tenant_scope_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-01
"""

class TenantScope:
    """
    @class TenantScope
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-01
    In plain words: Access control: tenant scope and record isolation.
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-01 | no contract
    """

    def for_tenant(self, tenant_id, actor_id):
        """
        @method TenantScope.for_tenant
        @story US-SEC01-002
        """
        # TODO: steps of TenantScope.for_tenant as the LLD slice describes them
        raise NotImplementedError

    def platform_wide(self, actor_id):
        """
        @method TenantScope.platform_wide
        @story US-SEC01-002
        """
        # TODO: steps of TenantScope.platform_wide as the LLD slice describes them
        raise NotImplementedError

    def require_same_tenant(self, other_id):
        """
        @method TenantScope.require_same_tenant
        @story US-SEC01-002
        """
        # TODO: steps of TenantScope.require_same_tenant as the LLD slice describes them
        raise NotImplementedError

