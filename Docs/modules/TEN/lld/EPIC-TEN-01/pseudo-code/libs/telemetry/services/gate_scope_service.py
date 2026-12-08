"""
@file     libs/telemetry/services/gate_scope_service.py
@module   Input handling
@description
  Integrator developer reads the summary figures of the tenant.
  In plain words: Integrator developer reads the summary figures of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/services/gate_scope_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-001
@subtask  ST-TEN01-001-BE-06
@contract C-TEN01-01, C-TEN01-03
"""

class GateScopeService:
    """
    @class GateScopeService
    @story US-TEN01-001
    @subtask ST-TEN01-001-BE-06
    @contract C-TEN01-01, C-TEN01-03
    @owasp A01 AC-SEC-TEN-03-01
    In plain words: Integrator developer reads the summary figures of the tenant.
    @dependencies none
    Class RTM: US-TEN01-001 | ST-TEN01-001-BE-06 | C-TEN01-01, C-TEN01-03 | A01 AC-SEC-TEN-03-01
    """

    def require_gate(self):
        """
        @method GateScopeService.require_gate
        @story US-TEN01-001
        """
        # TODO: A gate id of another tenant is refused as not found; no figure returned
        raise NotImplementedError

