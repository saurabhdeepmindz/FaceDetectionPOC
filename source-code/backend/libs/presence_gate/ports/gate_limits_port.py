"""
@file     libs/presence_gate/ports/gate_limits_port.py
@module   Device API: presence gate
@description
  Where the limits of a tenant and group come from.
  In plain words: `read(tenant_id, group_id)` gives the overrides as a plain dict, or an empty dict for the standard values.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/ports/gate_limits_port.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-01
@contract C-API04-03
"""

from collections.abc import Mapping
from typing import Protocol


class GateLimitsPort(Protocol):
    """
    @class GateLimitsPort
    @story US-API04-003
    @subtask ST-API04-003-BE-01
    @contract C-API04-03
    @owasp A01 AC-SEC-API-04-02
    In plain words: `read(tenant_id, group_id)` returns only the overrides of that tenant's own group (field name to value); a group of another tenant gives {}.
    @dependencies none
    Class RTM: US-API04-003 | ST-API04-003-BE-01 | C-API04-03 | A01 AC-SEC-API-04-02
    """

    def read(self, tenant_id: str, group_id: str | None) -> Mapping[str, float]: ...
