"""
@file     libs/tenants/services/allowance_warning_service.py
@module   Tenant limits
@description
  AllowanceWarningService.
  In plain words: the daily job: finds active tenants at 80 per cent of their monthly allowance or more, writes the flag once a month for each, and records an audit entry with that tenant's own figures.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-05
@owasp   A01 AC-SEC-PLT-06-10
"""
import asyncio
import contextlib
import logging
from collections.abc import Awaitable, Callable
from typing import Any

from libs.common import ClockService, TenantScope
from libs.tenants.policies.allowance_warning_policy import AllowanceWarningPolicy

ACTOR = "system:allowance-warning"
LOG = logging.getLogger(__name__)


class AllowanceWarningService:
    """
    @class AllowanceWarningService
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-05
    @owasp A01 AC-SEC-PLT-06-10
    In plain words: `run()` raises the flag for every tenant due and not yet warned this month and returns what it raised; a second run in the same month raises nothing; a new month starts again. How the administrator is told (console or e-mail) is not decided, so only the flag and the audit entry are written.
    @dependencies UnitOfWorkService, AllowanceRepository, AllowanceWarningPolicy, ClockService
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-05 | no contract | A01 AC-SEC-PLT-06-10
    """

    def __init__(self, unit: Any, allowance: Callable[[Any], Any], audit: Callable[[str, str, Any, dict[str, Any]], Awaitable[None]],
                 clock: ClockService | None = None, policy: AllowanceWarningPolicy | None = None) -> None:
        self._unit, self._allowance, self._audit = unit, allowance, audit
        self._clock, self._policy = clock or ClockService(), policy or AllowanceWarningPolicy()

    async def run(self) -> list[dict[str, Any]]:
        month = self._clock.now_utc().date().replace(day=1)
        raised: list[dict[str, Any]] = []

        async def act(session: Any) -> None:
            repo = self._allowance(session)
            for due in await repo.candidates(month):
                if self._policy.is_due(due.used, due.allowance) and await repo.raise_flag(due.tenant_id, month):
                    raised.append({"tenant_id": due.tenant_id, "used": due.used, "allowance": due.allowance,
                                   "percent": self._policy.percent(due.used, due.allowance)})

        await self._unit.run(TenantScope.platform_wide(ACTOR), [act])
        for one in raised:
            await self._audit(ACTOR, str(one["tenant_id"]), one["tenant_id"], {"event": "allowance_warning_raised", "month": month.isoformat(),
                                                                              "used": one["used"], "allowance": one["allowance"], "percent": one["percent"]})
        return raised

    async def run_forever(self, stop: asyncio.Event, idle_seconds: float = 3600.0) -> None:
        """The hourly loop of the daily job (J3): one pass, then wait; a failed pass is logged without figures and tried again at the next hour."""
        while not stop.is_set():
            try:
                await self.run()
            except Exception:  # noqa: BLE001
                LOG.warning("allowance warning pass failed")
            with contextlib.suppress(asyncio.TimeoutError):
                await asyncio.wait_for(stop.wait(), idle_seconds)
