"""
@file     libs/access/services/failed_key_guard_service.py
@module   Access control
@description
  Wraps the key guard: counts wrong keys per source, refuses a source that guesses too often, and raises one alert.
  In plain words: a source with 20 wrong keys in 5 minutes gets 429 for the rest of the window and the alert fires once.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/access/services/failed_key_guard_service.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-05
@owasp   A07 AC-SEC-API-01-12
"""
import contextlib
import hashlib
from collections.abc import Callable
from typing import Any

from libs.cache import CacheStorePort, RateLimitedException
from libs.common import PermissionCode, Principal, ServiceUnavailableException, UnauthorizedException

LIMIT = 20
WINDOW_SECONDS = 300
PREFIX = "failedkey:"


class FailedKeyGuardService:
    """
    @class FailedKeyGuardService
    @story US-API01-007
    @subtask ST-API01-007-BE-05
    @owasp A07 AC-SEC-API-01-12
    In plain words: `authorize_key` is the same call as the inner guard. A wrong key (401) counts one against the source of the request;
    at `limit` wrong keys in `window` seconds the source is refused 429 before its key is even looked at, and `on_alert` is called once
    with the count. The source is kept only as a short hash. A broken store refuses (503): a failing counter never means unlimited guesses.
    @dependencies CacheStorePort, RateLimitedException
    Class RTM: US-API01-007 | ST-API01-007-BE-05 | no contract | A07 AC-SEC-API-01-12
    """

    def __init__(self, inner: Any, store: CacheStorePort, on_alert: Callable[[dict], None] | None = None,
                 limit: int = LIMIT, window_seconds: int = WINDOW_SECONDS) -> None:
        if limit < 1 or window_seconds < 1:
            raise ValueError("limit and window must be whole numbers from 1")
        self._inner, self._store, self._alert, self._limit, self._window = inner, store, on_alert, limit, window_seconds

    async def authorize_key(self, raw_key: object, permission: PermissionCode | str, request_ctx: Any = None) -> Principal:
        """
        @method FailedKeyGuardService.authorize_key
        @story US-API01-007
        """
        name = PREFIX + self._source(request_ctx)
        if self._count(name) >= self._limit:
            raise RateLimitedException(retry_after=self._window)
        try:
            return await self._inner.authorize_key(raw_key, permission, request_ctx)
        except UnauthorizedException:
            self._fail(name)
            raise

    def _count(self, name: str) -> int:
        try:
            return int(self._store.get(name) or 0)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None

    def _fail(self, name: str) -> None:
        try:
            count, _left = self._store.incr(name, self._window)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        if count == self._limit and self._alert is not None:
            with contextlib.suppress(Exception):  # the alert must not break the refusal
                self._alert({"event": "key_guessing", "source": name[len(PREFIX):], "failures": count, "window_seconds": self._window})

    @staticmethod
    def _source(request_ctx: Any) -> str:
        raw = request_ctx.get("source") if isinstance(request_ctx, dict) else getattr(request_ctx, "source", None)
        return hashlib.sha256(str(raw or "-").encode("utf-8")).hexdigest()[:16]
