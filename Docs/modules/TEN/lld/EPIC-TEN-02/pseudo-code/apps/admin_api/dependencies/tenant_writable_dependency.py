"""
@file     apps/admin_api/dependencies/tenant_writable_dependency.py
@module   Input handling
@description
  tenant_writable_dependency refuse writes of a suspended tenant (TENANT_SUSPENDED).
  In plain words: tenant_writable_dependency refuse writes of a suspended tenant (TENANT_SUSPENDED). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/dependencies/tenant_writable_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-002
@subtask  ST-TEN02-002-BE-10
@contract C-TEN02-02
"""

class tenant_writable_dependency:
    """
    @class tenant_writable_dependency
    @story US-TEN02-002
    @subtask ST-TEN02-002-BE-10
    @contract C-TEN02-02
    In plain words: tenant_writable_dependency refuse writes of a suspended tenant (TENANT_SUSPENDED).
    @dependencies none
    Class RTM: US-TEN02-002 | ST-TEN02-002-BE-10 | C-TEN02-02
    """

    def run(self):
        """
        @method tenant_writable_dependency.run
        @story US-TEN02-002
        """
        # TODO: steps of tenant_writable_dependency.run as the LLD slice describes them
        raise NotImplementedError

