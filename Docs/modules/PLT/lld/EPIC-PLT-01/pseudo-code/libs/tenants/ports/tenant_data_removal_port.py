"""
@file     libs/tenants/ports/tenant_data_removal_port.py
@module   Audit and logging
@description
  Platform administrator offboards a tenant after a confirmation.
  In plain words: Platform administrator offboards a tenant after a confirmation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/ports/tenant_data_removal_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-005
@subtask  ST-PLT01-005-BE-04
@contract C-PLT01-05
"""

class TenantDataRemovalPort:
    """
    @class TenantDataRemovalPort
    @story US-PLT01-005
    @subtask ST-PLT01-005-BE-04
    @contract C-PLT01-05
    In plain words: Platform administrator offboards a tenant after a confirmation.
    @dependencies none
    Class RTM: US-PLT01-005 | ST-PLT01-005-BE-04 | C-PLT01-05
    """

    def delete_all_for_tenant(self):
        """
        @method TenantDataRemovalPort.delete_all_for_tenant
        @story US-PLT01-005
        """
        # TODO: steps of TenantDataRemovalPort.delete_all_for_tenant as the LLD slice describes them
        raise NotImplementedError

