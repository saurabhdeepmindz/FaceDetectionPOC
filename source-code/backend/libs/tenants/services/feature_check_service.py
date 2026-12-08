"""
@file     libs/tenants/services/feature_check_service.py
@module   Tenant limits
@description
  FeatureCheckService.
  In plain words: refuses a capability that is switched off for the tenant, whatever the caller sends; the tenant comes from the key.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-007
@subtask  ST-PLT02-007-BE-05
@owasp   A01 AC-SEC-PLT-06-05
"""
from libs.tenants.enums.feature_enum import Feature
from libs.tenants.errors.feature_not_enabled_exception import FeatureNotEnabledException
from libs.tenants.services.effective_limit_service import EffectiveLimitService


class FeatureCheckService:
    """
    @class FeatureCheckService
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-05
    @owasp A01 AC-SEC-PLT-06-05
    In plain words: `require(tenant_id, feature)` returns when the capability is on; off raises FeatureNotEnabledException (403 FEATURE_NOT_ENABLED); a failing read is 503.
    @dependencies EffectiveLimitService
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-05 | no contract | A01 AC-SEC-PLT-06-05
    """

    def __init__(self, limits: EffectiveLimitService) -> None:
        self._limits = limits

    async def require(self, tenant_id: str, feature: Feature) -> None:
        if Feature(feature).value not in (await self._limits.limits(tenant_id)).features:
            raise FeatureNotEnabledException()
