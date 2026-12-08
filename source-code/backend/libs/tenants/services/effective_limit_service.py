"""
@file     libs/tenants/services/effective_limit_service.py
@module   Tenant limits
@description
  EffectiveLimitService.
  In plain words: the one place the device API asks "what are this tenant's limits now"; a failing or empty lookup is 503, never "no limit".
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005
@subtask  ST-PLT02-005-BE-02
@owasp   A04 AC-SEC-PLT-06-04
"""
from libs.common import ServiceUnavailableException
from libs.tenants.ports.tenant_limits_port import EffectiveLimits, TenantLimitsPort


class EffectiveLimitService:
    """
    @class EffectiveLimitService
    @story US-PLT02-004, US-PLT02-005
    @subtask ST-PLT02-005-BE-02
    @owasp A04 AC-SEC-PLT-06-04
    In plain words: `limits(tenant_id)` reads the saved values on every call, so a saved change is in force from the next request; a failure or a tenant with no limits row raises ServiceUnavailableException (fails closed).
    @dependencies TenantLimitsPort
    Class RTM: US-PLT02-004, US-PLT02-005 | ST-PLT02-005-BE-02 | no contract | A04 AC-SEC-PLT-06-04
    """

    def __init__(self, reader: TenantLimitsPort) -> None:
        self._reader = reader

    async def limits(self, tenant_id: str) -> EffectiveLimits:
        try:
            found = await self._reader.describe(tenant_id)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        if found is None:
            raise ServiceUnavailableException()
        return found

    async def requests_per_minute(self, tenant_id: str) -> int:
        """The tenant's limit for each key in a minute."""
        return (await self.limits(tenant_id)).requests_per_minute
