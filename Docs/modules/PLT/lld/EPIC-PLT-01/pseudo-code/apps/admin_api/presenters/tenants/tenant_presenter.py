"""
@file     apps/admin_api/presenters/tenants/tenant_presenter.py
@module   Access control
@description
  Platform administrator reads the tenant list with search and status filter.
  In plain words: Platform administrator reads the tenant list with search and status filter. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/presenters/tenants/tenant_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-05
@contract C-PLT01-01
"""

class TenantPresenter:
    """
    @class TenantPresenter
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-05
    @contract C-PLT01-01
    @owasp A02 AC-SEC-PLT-05-07
    In plain words: Platform administrator reads the tenant list with search and status filter.
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-05 | C-PLT01-01 | A02 AC-SEC-PLT-05-07
    """

    def present_list_item(self):
        """
        @method TenantPresenter.present_list_item
        @story US-PLT01-001
        """
        # TODO: The first administrator's name and e-mail are shown only on the platform pages, masked or left out of logs, and the invitation holds no password
        raise NotImplementedError

    def present_created(self):
        """
        @method TenantPresenter.present_created
        @story US-PLT01-001
        """
        # TODO: The first administrator's name and e-mail are shown only on the platform pages, masked or left out of logs, and the invitation holds no password
        raise NotImplementedError

