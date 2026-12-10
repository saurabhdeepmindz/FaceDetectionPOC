"""
@file     libs/usage/services/platform_overview_service.py
@module   Platform overview
@description
  PlatformOverviewService.
  In plain words: the figures of the platform overview: tenants by state, the checks of this IST month, the busiest tenants with their share and the tenants close to their monthly allowance; only the two platform roles may read it.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-005, US-PLT03-006, US-PLT03-007, US-PLT03-008
@subtask  ST-PLT03-005-BE-04
@contract C-PLT03-03
@owasp   A01 AC-SEC-PLT-02-01
"""
from collections.abc import Callable
from typing import Any

from libs.common import ClockService, ForbiddenException, Principal, RoleCode, TenantScope
from libs.usage.repositories.platform_usage_read.contract import OverviewRow
from libs.usage.services.ist_day_service import IstDayService

BUSIEST = 5
WARN_PERCENT = 80
STATUSES = ("active", "suspended", "offboarded")


class PlatformOverviewService:
    """
    @class PlatformOverviewService
    @story US-PLT03-005
    @subtask ST-PLT03-005-BE-04
    @contract C-PLT03-03
    @owasp A01 AC-SEC-PLT-02-01
    In plain words: `build(actor)` reads every tenant once and shapes the answer; the checks are the same monthly figures the usage report adds up, so the two agree; a tenant person is 403.
    @dependencies UnitOfWorkService, PlatformUsageReadRepository, IstDayService
    Class RTM: US-PLT03-005 | ST-PLT03-005-BE-04 | C-PLT03-03 | A01 AC-SEC-PLT-02-01
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], clock: ClockService | None = None) -> None:
        self._unit, self._read = unit, read
        self._clock = clock or ClockService()

    @staticmethod
    def _platform(actor: Principal) -> None:
        try:
            role = int(actor.role)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("role_not_allowed") from None
        if role not in (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT)):
            raise ForbiddenException("role_not_allowed")

    async def build(self, actor: Principal) -> dict[str, Any]:
        self._platform(actor)
        month = IstDayService.month_start(IstDayService.day_of(self._clock.now_utc()))
        got: list[list[OverviewRow]] = []

        async def act(session: Any) -> None:
            got.append(await self._read(session).overview_rows(month))

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        return self._shape(month.strftime("%Y-%m"), got[0])

    @classmethod
    def _shape(cls, month: str, rows: list[OverviewRow]) -> dict[str, Any]:
        counts = {s: sum(1 for r in rows if r.status == s) for s in STATUSES}
        total = sum(r.checks for r in rows)
        busiest = sorted((r for r in rows if r.checks > 0), key=lambda r: (-r.checks, r.name.lower()))[:BUSIEST]
        near = sorted((r for r in rows if r.status == "active" and r.allowance and r.checks * 100 >= r.allowance * WARN_PERCENT), key=lambda r: (-((r.checks * 100) // int(r.allowance or 1)), r.name.lower()))
        return {
            "month": month, "counts": counts, "total_tenants": len(rows), "checks_this_month": total, "empty": not rows,
            "busiest": [{"tenant_id": str(r.tenant_id), "name": r.name, "code": r.code, "checks": r.checks, "share_percent": (r.checks * 100) // total} for r in busiest],
            "near_allowance": [{"tenant_id": str(r.tenant_id), "name": r.name, "code": r.code, "used": r.checks, "allowance": int(r.allowance or 0), "percent": (r.checks * 100) // int(r.allowance or 1)} for r in near],
        }
