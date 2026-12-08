"""
@file     libs/tenants/services/tenant_list_service.py
@module   Access control
@description
  Platform administrator reads the tenant list with search and status filter.
  In plain words: Platform administrator reads the tenant list with search and status filter. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/tenant_list_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-06
@contract C-PLT01-01
"""

class TenantListService:
    """
    @class TenantListService
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-06
    @contract C-PLT01-01
    In plain words: Platform administrator reads the tenant list with search and status filter.
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-06 | C-PLT01-01
    """

    def list_tenants(self):
        """
        @method TenantListService.list_tenants
        @story US-PLT01-001
        """
        # TODO: step 1: Guard has checked a platform session; Super Administrator and View-only Support may read. (uses platform_role_dependency.require_platform_read)
        # TODO: step 2: Check q (0 to 100 characters, plain text) and status (one of three); refuse naming the field (control step for AC-SEC-PLT-04-09). (uses TenantListQuerySchema.validate_q, TenantListQuerySchema.validate_status)
        # TODO: step 3: Read one page with bound parameters: q matches name, display code and short code; the cursor is opaque. (uses TenantRepository.list_page)
        # TODO: step 4: Join the last activity of each tenant; a missing value is shown as empty until the source exists. (uses LastActivityPort.last_activity_for)
        # TODO: step 5: Shape each item; an Offboarded tenant carries `data_deleted`; internal values are left out. (uses TenantPresenter.present_list_item)
        raise NotImplementedError

