"""
@file     libs/observability/services/readiness_service.py
@module   Operations
@description
  Readiness of a service: is everything it needs there?
  In plain words: runs one small check per need (database, cache, model files); ready only when all pass; a check that fails, hangs or raises counts as failed (fails closed); the answer is kept 5 seconds so a probe cannot load the database; only the names and ok / failed are given, never a reason.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-03
@contract C-API06-02
@owasp    A05 A09
"""
import asyncio
import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class ReadinessResult:
    """The answer: ready or not, and ok / failed for each need."""

    ready: bool
    checks: dict[str, str]

    def as_body(self) -> dict:
        return {"status": "ready" if self.ready else "not_ready", "checks": dict(self.checks)}

    def as_failure(self, request_id: str = "") -> dict:
        """The standard failure body of a 503: the failed needs are named in `fields`, with no reason."""
        fields = [{"name": name, "message": state} for name, state in sorted(self.checks.items()) if state != "ok"]
        return {"request_id": request_id, "outcome": "error", "data": None,
                "error": {"code": "SERVICE_UNAVAILABLE", "message": "The service is not ready.", "hint": "Try again shortly.", "fields": fields}}


class ReadinessService:
    """
    @class ReadinessService
    @story US-API06-002
    @subtask ST-API06-002-BE-03
    @owasp A05 A09
    In plain words: `await check()` returns a `ReadinessResult`. No checks given means not ready (nothing to rely on). A failed check is only logged by its name.
    @dependencies none
    Class RTM: US-API06-002 | ST-API06-002-BE-03 | C-API06-02 | A05 A09
    """

    def __init__(self, probes: Mapping[str, Callable[[], Awaitable[None]]], timeout: float = 2.0, keep_seconds: float = 5.0,
                 clock: Callable[[], float] = time.monotonic) -> None:
        self._probes, self._timeout, self._keep, self._clock = dict(probes), timeout, keep_seconds, clock
        self._held: tuple[float, ReadinessResult] | None = None

    async def check(self) -> ReadinessResult:
        now = self._clock()
        if self._held is not None and now - self._held[0] < self._keep:
            return self._held[1]
        names = sorted(self._probes)
        outcomes = await asyncio.gather(*(self._run(self._probes[name]) for name in names))
        checks = {name: ("ok" if good else "failed") for name, good in zip(names, outcomes, strict=True)}
        result = ReadinessResult(bool(names) and all(outcomes), checks)
        self._held = (now, result)
        return result

    async def _run(self, probe: Callable[[], Awaitable[None]]) -> bool:
        try:
            await asyncio.wait_for(probe(), self._timeout)
        except Exception:  # noqa: BLE001 - any failure, a time-out included, is "not ready"
            return False
        return True
