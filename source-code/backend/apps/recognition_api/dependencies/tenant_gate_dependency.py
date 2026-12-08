"""
@file     apps/recognition_api/dependencies/tenant_gate_dependency.py
@module   Device API: enrolment
@description
  The route step that refuses a call of a suspended tenant.
  In plain words: reads app.state.tenant_gate and asks it; a missing gate is 503, never a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/dependencies/tenant_gate_dependency.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
@owasp   A01 AC-SEC-API-01-03
"""
from fastapi import Request

from libs.common import ServiceUnavailableException


class TenantGate:
    """
    @class TenantGate
    @story US-API01-007
    @subtask ST-API01-007-BE-07
    @owasp A01 AC-SEC-API-01-03
    In plain words: `await TenantGate()(request, tenant_id, test_key)` raises when the tenant is not active or the key kind does not fit it; without a gate on `app.state` the call fails closed (503).
    @dependencies TenantGateService (installed on app.state.tenant_gate)
    Class RTM: US-API01-007 | ST-API01-007-BE-07 | no contract | A01 AC-SEC-API-01-03
    """

    def __init__(self, state_name: str = "tenant_gate") -> None:
        self._name = state_name

    async def __call__(self, request: Request, tenant_id: str | None, test_key: bool = False) -> None:
        gate = getattr(request.app.state, self._name, None)
        if gate is None or not tenant_id:
            raise ServiceUnavailableException()
        await gate.require_active(tenant_id, test_key)
