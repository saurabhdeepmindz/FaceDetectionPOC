"""
@file     libs/tenants/services/tenant_gate_service.py
@module   Device API: enrolment
@description
  Lets a call through only when its tenant is active.
  In plain words: a suspended or offboarded tenant is refused TENANT_SUSPENDED; an unknown tenant or a failing reader refuses (never allows).
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/tenants/services/tenant_gate_service.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
@owasp   A01 AC-SEC-API-01-03
"""
from libs.common import ForbiddenException, ServiceUnavailableException
from libs.tenants.errors.tenant_suspended_exception import TenantSuspendedException
from libs.tenants.ports.tenant_status_port import TenantStatusPort

ACTIVE = "active"


class TenantGateService:
    """
    @class TenantGateService
    @story US-API01-007
    @subtask ST-API01-007-BE-07
    @owasp A01 AC-SEC-API-01-03
    In plain words: `require_active(tenant_id, test_key)` returns nothing when the tenant is active and the key kind fits it (a test key only in the sandbox tenant, a live key never there); a suspended, offboarded or unknown tenant
    raises TenantSuspendedException (403); a failing status reader raises ServiceUnavailableException (503).
    @dependencies TenantStatusPort
    Class RTM: US-API01-007 | ST-API01-007-BE-07 | no contract | A01 AC-SEC-API-01-03
    """

    def __init__(self, reader: TenantStatusPort) -> None:
        self._reader = reader

    async def require_active(self, tenant_id: str, test_key: bool = False) -> None:
        """
        @method TenantGateService.require_active
        @story US-API01-007, US-API01-012
        A test key works in the sandbox tenant only and a live key never in it (403 either way, same reply as any other refusal of scope).
        """
        try:
            state = await self._reader.describe(tenant_id)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        if state is None or state.status != ACTIVE:
            raise TenantSuspendedException()
        if bool(state.sandbox) != bool(test_key):
            raise ForbiddenException("sandbox_mismatch")
