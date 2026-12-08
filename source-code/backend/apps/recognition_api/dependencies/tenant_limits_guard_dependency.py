"""
@file     apps/recognition_api/dependencies/tenant_limits_guard_dependency.py
@module   Device API
@description
  Route guards that read the tenant's saved limits: the monthly allowance and the capability switches.
  In plain words: `AllowanceGuard` refuses a check at 429 when the allowance is used up (only when the setting that enforces it is on); `FeatureGuard` refuses a capability that is off at 403. The tenant always comes from the key, never from the body.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-006, US-PLT02-007
@subtask  ST-PLT02-007-BE-06
@owasp   A01 A04 AC-SEC-PLT-06-05
"""
from fastapi import Request

from libs.tenants import Feature


class AllowanceGuard:
    """
    @class AllowanceGuard
    @story US-PLT02-006
    @subtask ST-PLT02-006-BE-03
    @owasp A04
    In plain words: `await AllowanceGuard()(request, tenant_id)` reads `app.state.allowance` (an AllowanceService); with none installed nothing is checked (the allowance is built behind a setting).
    @dependencies AllowanceService (installed on app.state.allowance)
    Class RTM: US-PLT02-006 | ST-PLT02-006-BE-03 | no contract | A04
    """

    def __init__(self, state_name: str = "allowance") -> None:
        self._name = state_name

    async def __call__(self, request: Request, tenant_id: str | None) -> None:
        service = getattr(request.app.state, self._name, None)
        if service is not None and tenant_id:
            await service.require_room(tenant_id)


class FeatureGuard:
    """
    @class FeatureGuard
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-06
    @owasp A01 AC-SEC-PLT-06-05
    In plain words: `await FeatureGuard()(request, tenant_id, Feature.X)` reads `app.state.feature_check` (a FeatureCheckService); a capability that is off is refused 403 FEATURE_NOT_ENABLED. With no checker installed (a build that has no database) nothing is checked.
    @dependencies FeatureCheckService (installed on app.state.feature_check)
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-06 | no contract | A01 AC-SEC-PLT-06-05
    """

    def __init__(self, state_name: str = "feature_check") -> None:
        self._name = state_name

    async def __call__(self, request: Request, tenant_id: str | None, feature: Feature) -> None:
        checker = getattr(request.app.state, self._name, None)
        if checker is not None and tenant_id:
            await checker.require(tenant_id, feature)
