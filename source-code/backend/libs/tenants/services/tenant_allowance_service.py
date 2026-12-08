"""
@file     libs/tenants/services/tenant_allowance_service.py
@module   Tenant limits
@description
  TenantAllowanceService.
  In plain words: a platform person reads one tenant's allowance this month: the allowance, the checks used, the whole per cent and whether the 80 per cent warning has been raised.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-006, US-PLT02-008
@subtask  ST-PLT02-008-BE-04
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.common import ClockService, TenantScope
from libs.tenants.errors.tenant_not_found_exception import TenantNotFoundException
from libs.tenants.policies.allowance_warning_policy import AllowanceWarningPolicy


class TenantAllowanceService:
    """
    @class TenantAllowanceService
    @story US-PLT02-006, US-PLT02-008
    @subtask ST-PLT02-008-BE-04
    In plain words: `view` answers for one tenant only; an unknown tenant is 404.
    @dependencies UnitOfWorkService, TenantRepository, TenantLimitsRepository, AllowanceRepository
    Class RTM: US-PLT02-006, US-PLT02-008 | ST-PLT02-008-BE-04 | no contract
    """

    def __init__(self, unit: Any, tenants: Callable[[Any], Any], limits: Callable[[Any], Any], allowance: Callable[[Any], Any],
                 clock: ClockService | None = None) -> None:
        self._unit, self._tenants, self._limits, self._allowance = unit, tenants, limits, allowance
        self._clock = clock or ClockService()

    async def view(self, scope: TenantScope, tenant_id: uuid.UUID) -> dict[str, Any]:
        month = self._clock.now_utc().date().replace(day=1)
        got: list[dict[str, Any]] = []

        async def act(session: Any) -> None:
            if await self._tenants(session).get_by_id(tenant_id) is None:
                raise TenantNotFoundException()
            limits = await self._limits(session).get(tenant_id)
            if limits is None:
                raise TenantNotFoundException()
            repo = self._allowance(session)
            used = await repo.used(tenant_id, month)
            allowance = int(limits.monthly_allowance)
            got.append({"month": month.isoformat(), "monthly_allowance": allowance, "used": used,
                        "percent": AllowanceWarningPolicy.percent(used, allowance), "warned": await repo.is_raised(tenant_id, month)})

        await self._unit.run(scope, [act])
        return got[0]
