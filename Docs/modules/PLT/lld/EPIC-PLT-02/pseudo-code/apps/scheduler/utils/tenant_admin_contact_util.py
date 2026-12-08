"""
@file     apps/scheduler/utils/tenant_admin_contact_util.py
@module   Audit and logging
@description
  Tenant administrator is warned when 80% of the monthly allowance is used.
  In plain words: Tenant administrator is warned when 80% of the monthly allowance is used. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/apps/scheduler/utils/tenant_admin_contact_util.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-07
"""

class TenantAdminContactAdapter:
    """
    @class TenantAdminContactAdapter
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-07
    @owasp A02 AC-SEC-PLT-06-10
    In plain words: Tenant administrator is warned when 80% of the monthly allowance is used.
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-07 | no contract | A02 AC-SEC-PLT-06-10
    """

    def admin_contacts(self):
        """
        @method TenantAdminContactAdapter.admin_contacts
        @story US-PLT02-008
        """
        # TODO: Contact addresses of tenant administrators are used only for that tenant's warning and never written to a log or another tenant's reply
        raise NotImplementedError

