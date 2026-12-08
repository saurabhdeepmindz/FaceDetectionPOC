"""
@file     libs/pipeline/services/gate_limits_adapter_service.py
@module   Session and credentials
@description
  Gate limits per group, with standard values when none are set.
  In plain words: Gate limits per group, with standard values when none are set. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/pipeline/services/gate_limits_adapter_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-003
@subtask  ST-API04-003-BE-05
@contract C-API04-03
"""

class GateLimitsAdapterService:
    """
    @class GateLimitsAdapterService
    @story US-API04-003
    @subtask ST-API04-003-BE-05
    @contract C-API04-03
    In plain words: Gate limits per group, with standard values when none are set.
    @dependencies GateLimitsPort.read, PresenceLimitsPolicy.resolve, TenantScopeService.scope_for
    Class RTM: US-API04-003 | ST-API04-003-BE-05 | C-API04-03
    """

    def read(self):
        """
        @method GateLimitsAdapterService.read
        @story US-API04-003
        """
        # TODO: step 1: Take the tenant from the key context (`TenantScopeService.scope_for`); never from the request. (uses `TenantScopeService.scope_for`, `GateLimitsPort.read`, `PresenceLimitsPolicy.resolve`)
        # TODO: step 2: Control (A01, AC-SEC-API-04-02): ignore any tenant or group name in the body or query; a group not of the tenant gives no override. (uses `TenantScopeService.scope_for`, `GateLimitsPort.read`, `PresenceLimitsPolicy.resolve`)
        # TODO: step 3: Call `GateLimitsPort.read(tenant_id, group_id)`; convert `min_face_ratio` to percent in `_to_overrides`. (uses `TenantScopeService.scope_for`, `GateLimitsPort.read`, `PresenceLimitsPolicy.resolve`)
        # TODO: step 4: Return the overrides to `PresenceLimitsPolicy.resolve`. (uses `TenantScopeService.scope_for`, `GateLimitsPort.read`, `PresenceLimitsPolicy.resolve`)
        raise NotImplementedError

    def _to_overrides(self):
        """
        @method GateLimitsAdapterService._to_overrides
        @story US-API04-003
        """
        # TODO: steps of GateLimitsAdapterService._to_overrides as the LLD slice describes them
        raise NotImplementedError

