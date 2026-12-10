"""
@file     libs/presence_gate/services/default_gate_limits_service.py
@module   Device API: presence gate
@description
  The gate limits reader of the device API while the saved tenant values are not read.
  In plain words: gives no overrides, so every tenant gets the platform defaults of the picture gate.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R83)
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-07
"""
from collections.abc import Mapping


class DefaultGateLimitsService:
    """
    @class DefaultGateLimitsService
    @story US-API04-005
    @subtask ST-API04-005-BE-07
    In plain words: `read(tenant_id, group_id)` returns no overrides (the platform defaults apply); it keeps nothing and reads nothing from a request.
    Class RTM: US-API04-005 | ST-API04-005-BE-07 | no contract | no owasp
    """

    def read(self, tenant_id: str, group_id: str | None) -> Mapping[str, float]:
        return {}
