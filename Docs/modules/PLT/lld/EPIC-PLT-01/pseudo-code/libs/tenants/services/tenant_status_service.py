"""
@file     libs/tenants/services/tenant_status_service.py
@module   Session and credentials
@description
  Every status change follows the allowed steps and is recorded once.
  In plain words: Every status change follows the allowed steps and is recorded once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/tenant_status_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-006
@subtask  ST-PLT01-006-BE-03
"""

class TenantStatusService:
    """
    @class TenantStatusService
    @story US-PLT01-006
    @subtask ST-PLT01-006-BE-03
    In plain words: Every status change follows the allowed steps and is recorded once.
    @dependencies none
    Class RTM: US-PLT01-006 | ST-PLT01-006-BE-03 | no contract
    """

    def status_of(self):
        """
        @method TenantStatusService.status_of
        @story US-PLT01-006
        """
        # TODO: steps of TenantStatusService.status_of as the LLD slice describes them
        raise NotImplementedError

    def require_serving(self):
        """
        @method TenantStatusService.require_serving
        @story US-PLT01-006
        """
        # TODO: step 1: The key check (EPIC-SEC-01, API-05) or a tenant write route asks with the tenant from the credential. (uses ApiKeyAuthenticationService.authenticate)
        # TODO: step 2: Read the status; Active is served; Suspended is read-only; Offboarded is refused. (uses TenantStatusService.status_of, TenantStatusPolicy.writes_allowed)
        # TODO: step 3: A refusal raises TenantSuspendedException (code TENANT_SUSPENDED). (uses TenantStatusService.require_serving, TenantStatusService.require_writable)
        raise NotImplementedError

    def require_writable(self):
        """
        @method TenantStatusService.require_writable
        @story US-PLT01-006
        """
        # TODO: steps of TenantStatusService.require_writable as the LLD slice describes them
        raise NotImplementedError

