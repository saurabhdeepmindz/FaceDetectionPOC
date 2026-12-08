"""
@file     libs/cache/services/rate_limit_service.py
@module   Input handling
@description
  Counts hits per bucket and window in the shared store and says whether the next one is allowed.
  In plain words: a bucket that goes over its limit gets "not allowed" and the seconds to wait; with the store down a key limit falls back to this process, a sign-in limit refuses.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/rate_limit_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-04
@contract C-SEC01-01
@owasp   A04 AC-SEC-PLT-21
"""
import re
import time
from collections.abc import Callable
from dataclasses import dataclass

from config.security_settings import SecuritySettings
from libs.cache.errors.rate_limited_exception import RateLimitedException
from libs.cache.ports.cache_store_port import CacheStorePort
from libs.common import ServiceUnavailableException

PREFIX = "ratelimit:"
BUCKET = re.compile(r"[A-Za-z0-9._:@=-]{1,200}\Z")
MAX_LOCAL_BUCKETS = 10_000


@dataclass(frozen=True)
class RateLimitResult:
    """`allowed`, how many hits are `remaining` in this window, and the seconds to `retry_after` when refused."""

    allowed: bool
    remaining: int
    retry_after: int


class RateLimitService:
    """
    @class RateLimitService
    @story US-SEC01-011, US-SEC01-016
    @subtask ST-SEC01-011-BE-04
    @contract C-SEC01-01
    @owasp A04 AC-SEC-PLT-21
    In plain words: `hit(bucket, limit, window)` counts one hit with one atomic store call and returns a RateLimitResult;
    `enforce` raises RateLimitedException (429, Retry-After) instead of returning a refusal. The default of the device
    API is 600 a minute for each key (a setting). When the store is down, a key limit (fail_closed False) counts in this
    process, so one broken Redis does not stop every device; a sign-in limit (fail_closed True) refuses with
    ServiceUnavailableException (503), so a failing store never means unlimited guesses.
    @dependencies CacheStorePort, SecuritySettings, RateLimitedException
    Class RTM: US-SEC01-011, US-SEC01-016 | ST-SEC01-011-BE-04 | C-SEC01-01 | A04 AC-SEC-PLT-21
    """

    def __init__(self, store: CacheStorePort, settings: SecuritySettings | None = None,
                 monotonic: Callable[[], float] = time.monotonic) -> None:
        self._store = store
        self._settings = settings if settings is not None else SecuritySettings.from_environment()
        self._monotonic = monotonic
        self._local: dict[str, tuple[int, float]] = {}

    def hit(self, bucket: str, limit: int | None = None, window_seconds: int = 60, fail_closed: bool = False) -> RateLimitResult:
        """
        @method RateLimitService.hit
        @story US-SEC01-011, US-SEC01-016
        Counts one hit. `limit` defaults to the setting `rate_limit_per_minute`.
        """
        if not isinstance(bucket, str) or not BUCKET.match(bucket):
            raise ValueError("the bucket name must be 1 to 200 plain characters")
        limit = self._settings.rate_limit_per_minute if limit is None else limit
        for number in (limit, window_seconds):
            if isinstance(number, bool) or not isinstance(number, int) or number < 1:
                raise ValueError("limit and window must be whole numbers from 1")
        try:
            count, left = self._store.incr(PREFIX + bucket, window_seconds)
        except Exception:  # noqa: BLE001
            if fail_closed:
                raise ServiceUnavailableException() from None
            count, left = self._local_hit(bucket, window_seconds)
        return self._result(count, left, limit)

    def enforce(self, bucket: str, limit: int | None = None, window_seconds: int = 60, fail_closed: bool = False) -> RateLimitResult:
        """
        @method RateLimitService.enforce
        @story US-SEC01-011, US-SEC01-016
        As `hit`, but a refusal raises RateLimitedException (429) with Retry-After and the limit.
        """
        result = self.hit(bucket, limit, window_seconds, fail_closed)
        if not result.allowed:
            shown = self._settings.rate_limit_per_minute if limit is None else limit
            raise RateLimitedException(retry_after=result.retry_after, limit=shown)
        return result

    @staticmethod
    def _result(count: int, left: int, limit: int) -> RateLimitResult:
        allowed = count <= limit
        return RateLimitResult(allowed, max(0, limit - count), 0 if allowed else max(1, int(left)))

    def _local_hit(self, bucket: str, window: int) -> tuple[int, int]:
        now = self._monotonic()
        if len(self._local) >= MAX_LOCAL_BUCKETS and bucket not in self._local:
            self._local = {k: v for k, v in self._local.items() if v[1] > now}
            if len(self._local) >= MAX_LOCAL_BUCKETS:
                return 10**9, window  # no room to count: refuse rather than let it through
        count, reset = self._local.get(bucket, (0, 0.0))
        if reset <= now:
            count, reset = 0, now + window
        count += 1
        self._local[bucket] = (count, reset)
        return count, max(1, int(reset - now + 0.999))
