"""
@file     libs/usage/services/usage_query_service.py
@module   Tenant usage
@description
  UsageQueryService.
  In plain words: what the tenant usage page and its CSV show: the allowance meter, the month totals and the days newest first, for the signed-in tenant only; the day rows are kept for 3 months.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001, US-TEN08-002
@subtask  ST-TEN08-001-BE-04
@contract C-TEN08-01, C-TEN08-02
@owasp   A01 A04 AC-SEC-TEN-15-01
"""
import re
import uuid
from collections import defaultdict, deque
from collections.abc import Callable
from datetime import date, datetime, timedelta
from typing import Any

from libs.cache import RateLimitedException
from libs.common import (
    ClockService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.usage.services.ist_day_service import IstDayService

MONTH_FORM = re.compile(r"\d{4}-\d{2}\Z", re.ASCII)
DATE_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
KEPT_DAYS = 92
MAX_SPAN_DAYS = 93
EXPORTS_PER_MINUTE = 10
WARN_PERCENT = 80


class UsageQueryService:
    """
    @class UsageQueryService
    @story US-TEN08-001, US-TEN08-002
    @subtask ST-TEN08-001-BE-04
    @owasp A01 A04 AC-SEC-TEN-15-01
    In plain words: `report` gives one month (default: this IST month) with the allowance, the totals, the share and the days newest first with zeros for quiet days; `export_csv` gives day, checks and photos for a period. The tenant is the session's, never a parameter; a platform person is 403; a month or period outside the kept days, in the future or badly written is 400 and nothing is read; an export is audited and limited to 10 a minute for each person.
    @dependencies UnitOfWorkService, UsageReadRepository, IstDayService
    Class RTM: US-TEN08-001, US-TEN08-002 | ST-TEN08-001-BE-04 | no contract | A01 A04 AC-SEC-TEN-15-01
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._read, self._audit = unit, read, audit
        self._clock = clock or ClockService()
        self._exports: dict[str, deque[datetime]] = defaultdict(deque)

    def _today(self) -> date:
        return IstDayService.day_of(self._clock.now_utc())

    def _oldest(self) -> date:
        return self._today() - timedelta(days=KEPT_DAYS)

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role not in (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER)):
            raise ForbiddenException("role_not_allowed")
        return tenant

    def _month(self, value: object) -> date:
        today = self._today()
        if value is None:
            return IstDayService.month_start(today)
        if not isinstance(value, str) or not MONTH_FORM.match(value):
            raise InvalidRequestException([("month", "invalid")])
        try:
            month = date(int(value[:4]), int(value[5:7]), 1)
        except ValueError:
            raise InvalidRequestException([("month", "invalid")]) from None
        if month > IstDayService.month_start(today) or IstDayService.month_end(month) < self._oldest():
            raise InvalidRequestException([("month", "out_of_range")])
        return month

    def _period(self, start: object, end: object) -> tuple[date, date]:
        problems, got = [], {}
        for name, value in (("from", start), ("to", end)):
            if not isinstance(value, str) or not DATE_FORM.match(value):
                problems.append((name, "invalid"))
                continue
            try:
                got[name] = date.fromisoformat(value)
            except ValueError:
                problems.append((name, "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        first, last = got["from"], got["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if first < self._oldest() or last > self._today():
            raise InvalidRequestException([("from" if first < self._oldest() else "to", "out_of_range")])
        if (last - first).days + 1 > MAX_SPAN_DAYS:
            raise InvalidRequestException([("to", "too_long")])
        return first, last

    async def report(self, actor: Principal, month: object = None) -> dict[str, Any]:
        tenant = self._tenant(actor)
        first = self._month(month)
        last = min(IstDayService.month_end(first), self._today())
        got: list[dict[str, Any]] = []

        async def act(session: Any) -> None:
            repo = self._read(session)
            allowance = await repo.allowance(tenant)
            totals = await repo.month_totals(tenant, first)
            rows = await repo.days(tenant, first, last)
            checks, photos = totals if totals is not None else (0, 0)
            span = [last - timedelta(days=n) for n in range((last - first).days + 1)]
            allowed = allowance or 0
            got.append({
                "month": first.strftime("%Y-%m"), "allowance": allowed, "checks_used": checks, "photos": photos,
                "share_percent": (checks * 100) // allowed if allowed else 0,
                "limit_reached": bool(allowed) and checks >= allowed,
                "warning_80": bool(allowed) and checks * 100 >= allowed * WARN_PERCENT,
                "empty": totals is None and not rows,
                "oldest_month": IstDayService.month_start(self._oldest()).strftime("%Y-%m"),
                "days": [{"day": d.isoformat(), "checks": rows.get(d, (0, 0))[0], "photos": rows.get(d, (0, 0))[1]} for d in span],
            })

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return got[0]

    async def export_csv(self, actor: Principal, start: object, end: object) -> str:
        tenant = self._tenant(actor)
        first, last = self._period(start, end)
        self._limit(str(actor.subject_id))
        got: list[dict[date, tuple[int, int]]] = []

        async def act(session: Any) -> None:
            got.append(await self._read(session).days(tenant, first, last))

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        rows = got[0]
        lines = ["day,checks,photos"]
        for n in range((last - first).days + 1):
            d = last - timedelta(days=n)
            checks, photos = rows.get(d, (0, 0))
            lines.append(f"{d.isoformat()},{checks},{photos}")
        await self._audit(actor, tenant, "usage_exported", {"from": first.isoformat(), "to": last.isoformat()})
        return "\r\n".join(lines) + "\r\n"

    def _limit(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._exports[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= EXPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)
