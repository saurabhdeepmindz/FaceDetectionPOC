"""
@file     apps/admin_api/dependencies/admin_tenant_dependency.py
@module   Access control
@description
  Access control: tenant scope and record isolation.
  In plain words: Access control: tenant scope and record isolation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/admin_tenant_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-04
"""

class AdminTenantDependency:
    """
    @class AdminTenantDependency
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-04
    In plain words: Access control: tenant scope and record isolation.
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-04 | no contract
    """

    def __call__(self, principal, tenant_id_from_route):
        """
        @method AdminTenantDependency.__call__
        @story US-SEC01-002
        """
        # TODO: steps of AdminTenantDependency.__call__ as the LLD slice describes them
        raise NotImplementedError

