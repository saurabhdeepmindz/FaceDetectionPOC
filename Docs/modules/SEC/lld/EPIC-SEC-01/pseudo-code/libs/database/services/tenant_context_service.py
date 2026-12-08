"""
@file     libs/database/services/tenant_context_service.py
@module   Access control
@description
  sets  per transaction;  uses the audited platform role.
  In plain words: sets  per transaction;  uses the audited platform role. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/tenant_context_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-06
"""

class TenantContextService:
    """
    @class TenantContextService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-06
    In plain words: sets  per transaction;  uses the audited platform role.
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-06 | no contract
    """

    def bind(self, session, scope):
        """
        @method TenantContextService.bind
        @story US-SEC01-002
        """
        # TODO: steps of TenantContextService.bind as the LLD slice describes them
        raise NotImplementedError

    def bind_platform(self, session):
        """
        @method TenantContextService.bind_platform
        @story US-SEC01-002
        """
        # TODO: steps of TenantContextService.bind_platform as the LLD slice describes them
        raise NotImplementedError

