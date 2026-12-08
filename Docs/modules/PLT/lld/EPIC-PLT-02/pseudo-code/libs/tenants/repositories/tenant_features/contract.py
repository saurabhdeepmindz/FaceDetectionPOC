"""
@file     libs/tenants/repositories/tenant_features/contract.py
@module   Access control
@description
  Platform user reads the limits and capabilities of a tenant.
  In plain words: Platform user reads the limits and capabilities of a tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/repositories/tenant_features/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-001
@subtask  ST-PLT02-001-BE-06
@contract C-PLT02-01
"""

class TenantFeaturesRepository:
    """
    @class TenantFeaturesRepository
    @story US-PLT02-001
    @subtask ST-PLT02-001-BE-06
    @contract C-PLT02-01
    In plain words: Platform user reads the limits and capabilities of a tenant.
    @dependencies none
    Class RTM: US-PLT02-001 | ST-PLT02-001-BE-06 | C-PLT02-01
    """

    def list_for_tenant(self):
        """
        @method TenantFeaturesRepository.list_for_tenant
        @story US-PLT02-001
        """
        # TODO: steps of TenantFeaturesRepository.list_for_tenant as the LLD slice describes them
        raise NotImplementedError

    def replace_all(self):
        """
        @method TenantFeaturesRepository.replace_all
        @story US-PLT02-001
        """
        # TODO: steps of TenantFeaturesRepository.replace_all as the LLD slice describes them
        raise NotImplementedError

