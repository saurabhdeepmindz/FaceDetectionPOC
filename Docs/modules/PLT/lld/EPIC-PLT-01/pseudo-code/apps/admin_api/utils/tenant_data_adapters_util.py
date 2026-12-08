"""
@file     apps/admin_api/utils/tenant_data_adapters_util.py
@module   Access control
@description
  KeyCacheAdapter: ; TenantDataRemovalAdapter.
  In plain words: KeyCacheAdapter: ; TenantDataRemovalAdapter. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/utils/tenant_data_adapters_util.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-11
@contract C-PLT01-01
"""

class LastActivityAdapter:
    """
    @class LastActivityAdapter
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-11
    @contract C-PLT01-01
    In plain words: part of KeyCacheAdapter: ; TenantDataRemovalAdapter.
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-11 | C-PLT01-01
    """

    def last_activity_for(self):
        """
        @method LastActivityAdapter.last_activity_for
        @story US-PLT01-001
        """
        # TODO: steps of LastActivityAdapter.last_activity_for as the LLD slice describes them
        raise NotImplementedError

    def clear_tenant(self):
        """
        @method LastActivityAdapter.clear_tenant
        @story US-PLT01-001
        """
        # TODO: steps of LastActivityAdapter.clear_tenant as the LLD slice describes them
        raise NotImplementedError

    def delete_all_for_tenant(self):
        """
        @method LastActivityAdapter.delete_all_for_tenant
        @story US-PLT01-001
        """
        # TODO: steps of LastActivityAdapter.delete_all_for_tenant as the LLD slice describes them
        raise NotImplementedError

class KeyCacheAdapter:
    """
    @class KeyCacheAdapter
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-11
    @contract C-PLT01-01
    @owasp A01 AC-SEC-PLT-04-06
    In plain words: part of KeyCacheAdapter: ; TenantDataRemovalAdapter.
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-11 | C-PLT01-01 | A01 AC-SEC-PLT-04-06
    """

    def run(self):
        """
        @method KeyCacheAdapter.run
        @story US-PLT01-001
        """
        # TODO: A suspended or offboarded tenant's keys are refused from the next request, including a cached key, because the cache is cleared on every status change
        raise NotImplementedError

class TenantDataRemovalAdapter:
    """
    @class TenantDataRemovalAdapter
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-11
    @contract C-PLT01-01
    @owasp A02 AC-SEC-PLT-04-07
    In plain words: part of KeyCacheAdapter: ; TenantDataRemovalAdapter.
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-11 | C-PLT01-01 | A02 AC-SEC-PLT-04-07
    """

    def run(self):
        """
        @method TenantDataRemovalAdapter.run
        @story US-PLT01-001
        """
        # TODO: After offboarding the face templates and API keys no longer exist; no role can read them
        raise NotImplementedError

