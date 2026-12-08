"""
@file     libs/tenants/repositories/tenant_limits/contract.py
@module   Access control
@description
  Platform user reads the limits and capabilities of a tenant.
  In plain words: Platform user reads the limits and capabilities of a tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/repositories/tenant_limits/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-001
@subtask  ST-PLT02-001-BE-05
@contract C-PLT02-01
"""

class TenantLimitsRepository:
    """
    @class TenantLimitsRepository
    @story US-PLT02-001
    @subtask ST-PLT02-001-BE-05
    @contract C-PLT02-01
    @owasp A04 AC-SEC-PLT-06-07
    In plain words: Platform user reads the limits and capabilities of a tenant.
    @dependencies none
    Class RTM: US-PLT02-001 | ST-PLT02-001-BE-05 | C-PLT02-01 | A04 AC-SEC-PLT-06-07
    """

    def get(self):
        """
        @method TenantLimitsRepository.get
        @story US-PLT02-001
        """
        # TODO: A save with an old version is refused so two administrators never overwrite each other silently
        raise NotImplementedError

