"""
@file     libs/tenants/ports/tenant_status_port.py
@module   Session and credentials
@description
  Every status change follows the allowed steps and is recorded once.
  In plain words: Every status change follows the allowed steps and is recorded once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/ports/tenant_status_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-006
@subtask  ST-PLT01-006-BE-04
"""

class TenantStatusPort:
    """
    @class TenantStatusPort
    @story US-PLT01-006
    @subtask ST-PLT01-006-BE-04
    In plain words: Every status change follows the allowed steps and is recorded once.
    @dependencies none
    Class RTM: US-PLT01-006 | ST-PLT01-006-BE-04 | no contract
    """

    def status_of(self):
        """
        @method TenantStatusPort.status_of
        @story US-PLT01-006
        """
        # TODO: steps of TenantStatusPort.status_of as the LLD slice describes them
        raise NotImplementedError

    def require_serving(self):
        """
        @method TenantStatusPort.require_serving
        @story US-PLT01-006
        """
        # TODO: steps of TenantStatusPort.require_serving as the LLD slice describes them
        raise NotImplementedError

