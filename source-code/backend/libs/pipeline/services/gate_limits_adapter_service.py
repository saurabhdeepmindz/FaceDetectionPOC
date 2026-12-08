"""
@file     libs/pipeline/services/gate_limits_adapter_service.py
@module   Device API: presence gate
@description
  Reads the limits of a tenant's group through the limits port.
  In plain words: the tenant comes from the key only; the policy's fraction is converted to percent once, here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/pipeline/services/gate_limits_adapter_service.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-05
@contract C-API04-03
"""

import math
from collections.abc import Mapping

from libs.presence_gate import GateLimitsPort


class GateLimitsAdapterService:
    """
    @class GateLimitsAdapterService
    @story US-API04-003
    @subtask ST-API04-003-BE-05
    @contract C-API04-03
    @owasp A01 AC-SEC-API-04-02
    In plain words: `read(tenant_id, group_id)` returns the overrides the port gives for that tenant's own group; a missing tenant is refused (ValueError);
    nothing from a request body is read here. `min_face_ratio` (a fraction) becomes `min_height_pct`.
    @dependencies GateLimitsPort
    Class RTM: US-API04-003 | ST-API04-003-BE-05 | C-API04-03 | A01 AC-SEC-API-04-02
    """

    def __init__(self, port: GateLimitsPort) -> None:
        self._port = port

    def read(self, tenant_id: str, group_id: str | None) -> dict[str, float]:
        """
        @method GateLimitsAdapterService.read
        @story US-API04-003
        @owasp A01 AC-SEC-API-04-02
        The tenant is the one from the key context. A group that is not text is treated as no group.
        """
        if not isinstance(tenant_id, str) or not tenant_id:
            raise ValueError("tenant")
        group = group_id if isinstance(group_id, str) and group_id else None
        return self._to_overrides(self._port.read(tenant_id, group))

    @staticmethod
    def _to_overrides(raw: Mapping[str, float]) -> dict[str, float]:
        """
        @method GateLimitsAdapterService._to_overrides
        @story US-API04-003
        A fraction (0.18) becomes percent (18.0) once, at this boundary.
        """
        out = {k: v for k, v in dict(raw).items() if k != "min_face_ratio"}
        ratio = raw.get("min_face_ratio")
        if isinstance(ratio, int | float) and not isinstance(ratio, bool) and math.isfinite(ratio) and 0 < ratio <= 1:
            out["min_height_pct"] = round(float(ratio) * 100, 4)
        return out
