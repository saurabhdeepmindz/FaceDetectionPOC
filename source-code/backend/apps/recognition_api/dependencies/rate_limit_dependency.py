"""
@file     apps/recognition_api/dependencies/rate_limit_dependency.py
@module   Input handling
@description
  Route guard of the device API: counts one hit per key per minute and sets the rate limit headers; over the limit it refuses with 429.
  In plain words: sets X-RateLimit-Limit and X-RateLimit-Remaining on every answer; refuses with Retry-After over the limit.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/rate_limit_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-06
@owasp   A04 AC-SEC-PLT-21
"""
import inspect
from typing import Any

from config.security_settings import SecuritySettings
from libs.cache import RateLimitedException
from libs.common import Principal, UnauthorizedException

WINDOW_SECONDS = 60


class RateLimitDependency:
    """
    @class RateLimitDependency
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-06
    @owasp A04 AC-SEC-PLT-21
    In plain words: one counter per API key or device (the limit is the tenant's saved limit when a limits reader is installed, else the platform setting; a device with its own limit gets the lower of the two); X-RateLimit-Limit, X-RateLimit-Remaining and, when refused, Retry-After.
    @dependencies RateLimitService (injected), SecuritySettings, RateLimitedException
    Class RTM: US-SEC01-011 | ST-SEC01-011-BE-06 | no contract | A04 AC-SEC-PLT-21
    """

    def __init__(self, service: Any, settings: SecuritySettings | None = None, window_seconds: int = WINDOW_SECONDS, limits: Any = None, device_limits: Any = None) -> None:
        self._service = service
        self._limits = limits
        self._device_limits = device_limits
        self._settings = settings if settings is not None else SecuritySettings.from_environment()
        self._window = window_seconds

    @property
    def limit(self) -> int:
        """Hits allowed per key in one window (the setting rate_limit_per_minute, 600 unless changed)."""
        return self._settings.rate_limit_per_minute

    async def __call__(self, principal: Principal | None, response: Any) -> Any:
        """
        @method RateLimitDependency.__call__
        @story US-SEC01-011
        Counts one hit in the bucket of the calling key. The answer shows the limit and what is left.
        Over the limit: RateLimitedException (429) with Retry-After. No principal: refused (401), because
        the counter needs a key to count; a service that fails is not caught, so the call fails closed.
        """
        if principal is None:
            raise UnauthorizedException("no principal")
        bucket = f"device:{principal.tenant_id or '-'}:{principal.subject_id}"
        limit = self.limit
        if self._limits is not None and principal.tenant_id:
            limit = await self._limits.requests_per_minute(str(principal.tenant_id))  # the saved limit of the tenant; a failing read raises 503
        if self._device_limits is not None:
            own = await self._device_limits.limit_for(str(principal.subject_id))  # a device's own limit; it can only lower the tenant's limit
            if own is not None:
                limit = min(limit, own)
        result = self._service.hit(bucket, limit, self._window)
        result = await result if inspect.isawaitable(result) else result
        remaining = max(0, int(result.remaining))
        response.headers["X-RateLimit-Limit"] = str(limit)
        response.headers["X-RateLimit-Remaining"] = str(remaining)
        if not result.allowed:
            raise RateLimitedException(retry_after=result.retry_after, limit=limit)
        return result
