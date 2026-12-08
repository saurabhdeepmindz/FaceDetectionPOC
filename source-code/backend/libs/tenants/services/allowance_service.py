"""
@file     libs/tenants/services/allowance_service.py
@module   Tenant limits
@description
  AllowanceService.
  In plain words: refuses a check when the tenant has used its whole monthly allowance, only if the setting that enforces it is on (the owner has not yet said stop or warn only).
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-006
@subtask  ST-PLT02-006-BE-02
"""
from libs.common import ServiceUnavailableException
from libs.tenants.errors.allowance_exceeded_exception import AllowanceExceededException
from libs.tenants.ports.tenant_limits_port import TenantLimitsPort
from libs.tenants.services.effective_limit_service import EffectiveLimitService


class AllowanceService:
    """
    @class AllowanceService
    @story US-PLT02-006
    @subtask ST-PLT02-006-BE-02
    In plain words: `require_room(tenant_id)` returns when the checks used this month are below the allowance; at or above it raises AllowanceExceededException (429 ALLOWANCE_EXCEEDED). With `enforce` off nothing is read and nothing is refused. A failing read is 503.
    @dependencies EffectiveLimitService, TenantLimitsPort
    Class RTM: US-PLT02-006 | ST-PLT02-006-BE-02 | no contract
    """

    def __init__(self, limits: EffectiveLimitService, reader: TenantLimitsPort, enforce: bool = False) -> None:
        self._limits, self._reader, self._enforce = limits, reader, bool(enforce)

    async def require_room(self, tenant_id: str) -> None:
        if not self._enforce:
            return
        allowance = (await self._limits.limits(tenant_id)).monthly_allowance
        try:
            used = await self._reader.used_this_month(tenant_id)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        if used >= allowance:
            raise AllowanceExceededException()
