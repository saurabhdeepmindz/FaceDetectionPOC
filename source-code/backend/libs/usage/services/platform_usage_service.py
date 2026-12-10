"""
@file     libs/usage/services/platform_usage_service.py
@module   Platform usage
@description
  PlatformUsageService.
  In plain words: what the platform usage report and its CSV show: for each tenant the checks and how they ended in a period of months; only the two platform roles may read; an export is audited and limited.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-003, US-PLT03-004
@subtask  ST-PLT03-003-BE-08
@contract C-PLT03-01, C-PLT03-02
@owasp   A01 A03 A04 AC-SEC-PLT-07-01
"""
import re
import uuid
from collections import defaultdict, deque
from collections.abc import Callable
from datetime import date, datetime
from typing import Any

from libs.cache import RateLimitedException
from libs.common import (
    ClockService,
    CsvSafeTextService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.usage.repositories.platform_usage_read.contract import MonthSums, TenantEntry
from libs.usage.services.ist_day_service import IstDayService

MONTH_FORM = re.compile(r"\d{4}-(0[1-9]|1[0-2])\Z", re.ASCII)
MAX_MONTHS = 24
EXPORTS_PER_MINUTE = 10
HEADER = ["Tenant", "Code", "Status", "Checks", "Matched", "Not matched", "Refused", "Spoof", "Photos received"]
ZERO = MonthSums()


def _month(value: date) -> str:
    return value.strftime("%Y-%m")


def _shift(first: date, months: int) -> date:
    index = first.year * 12 + (first.month - 1) + months
    return date(index // 12, index % 12 + 1, 1)


class PlatformUsageService:
    """
    @class PlatformUsageService
    @story US-PLT03-003, US-PLT03-004
    @subtask ST-PLT03-003-BE-08
    @owasp A01 A03 A04 AC-SEC-PLT-07-01
    In plain words: `report(actor, from, to, tenant)` gives one row for each tenant and a total for a period of whole months (default this IST month, at most 24 months); `export_csv` gives the same as a file; a tenant person is 403, a bad month or tenant is 400 and nothing is read.
    @dependencies UnitOfWorkService, PlatformUsageReadRepository, CsvSafeTextService, IstDayService
    Class RTM: US-PLT03-003, US-PLT03-004 | ST-PLT03-003-BE-08 | C-PLT03-01, C-PLT03-02 | A01 A03 A04 AC-SEC-PLT-07-01
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._read, self._audit = unit, read, audit
        self._clock = clock or ClockService()
        self._exports: dict[str, deque[datetime]] = defaultdict(deque)

    def _current(self) -> date:
        return IstDayService.month_start(IstDayService.day_of(self._clock.now_utc()))

    @staticmethod
    def _platform(actor: Principal) -> None:
        try:
            role = int(actor.role)
        except (TypeError, ValueError):
            raise ForbiddenException("role_not_allowed") from None
        if role not in (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT)):
            raise ForbiddenException("role_not_allowed")

    def _period(self, start: object, end: object) -> tuple[date, date]:
        current = self._current()
        got: dict[str, date] = {}
        problems: list[tuple[str, str]] = []
        for name, value, default in (("from", start, current), ("to", end, current)):
            if value is None:
                got[name] = default
            elif isinstance(value, str) and MONTH_FORM.match(value):
                got[name] = date(int(value[:4]), int(value[5:7]), 1)
            else:
                problems.append((name, "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        first, last = got["from"], got["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if last > current:
            raise InvalidRequestException([("to", "out_of_range")])
        if first < _shift(current, 1 - MAX_MONTHS):
            raise InvalidRequestException([("from", "out_of_range")])
        if (last.year * 12 + last.month) - (first.year * 12 + first.month) + 1 > MAX_MONTHS:
            raise InvalidRequestException([("to", "too_long")])
        return first, last

    @staticmethod
    def _tenant(value: object) -> uuid.UUID | None:
        if value is None or value == "":
            return None
        if not isinstance(value, str):
            raise InvalidRequestException([("tenant", "invalid")])
        try:
            return uuid.UUID(value)
        except ValueError:
            raise InvalidRequestException([("tenant", "invalid")]) from None

    async def report(self, actor: Principal, start: object = None, end: object = None, tenant: object = None) -> dict[str, Any]:
        self._platform(actor)
        first, last = self._period(start, end)
        chosen = self._tenant(tenant)
        got: list[dict[str, Any]] = []

        async def act(session: Any) -> None:
            repo = self._read(session)
            tenants: list[TenantEntry] = await repo.tenants()
            if chosen is not None and chosen not in {t.tenant_id for t in tenants}:
                raise InvalidRequestException([("tenant", "unknown")])
            sums = await repo.sums(first, last)
            shown = [t for t in tenants if chosen is None or t.tenant_id == chosen]
            rows = [self._row(t, sums.get(t.tenant_id, ZERO)) for t in shown]
            total = {k: sum(r[k] for r in rows) for k in ("checks", "matched", "not_matched", "refused", "spoof", "photos")}
            current = self._current()
            got.append({
                "from": _month(first), "to": _month(last), "current_month": _month(current), "oldest_month": _month(_shift(current, 1 - MAX_MONTHS)),
                "rows": rows, "total": total,
                "tenant_options": [{"id": str(t.tenant_id), "name": t.name, "code": t.code} for t in tenants],
                "empty": not any(total.values()),
                "sums_agree": all(r["matched"] + r["not_matched"] == r["checks"] for r in rows),
            })

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        return got[0]

    @staticmethod
    def _row(t: TenantEntry, s: MonthSums) -> dict[str, Any]:
        return {"tenant_id": str(t.tenant_id), "name": t.name, "code": t.code, "status": t.status, "checks": s.checks, "matched": s.matched,
                "not_matched": s.not_matched, "refused": s.refused, "spoof": s.spoof, "photos": s.photos}

    async def export_csv(self, actor: Principal, start: object = None, end: object = None, tenant: object = None) -> tuple[str, str]:
        self._platform(actor)
        report = await self.report(actor, start, end, tenant)
        self._limit(str(actor.subject_id))
        lines = [CsvSafeTextService.line(HEADER)]
        for r in report["rows"]:
            lines.append(CsvSafeTextService.line([r["name"], r["code"], r["status"], r["checks"], r["matched"], r["not_matched"], r["refused"], r["spoof"], r["photos"]]))
        if report["rows"]:
            t = report["total"]
            lines.append(CsvSafeTextService.line(["All tenants", "", "", t["checks"], t["matched"], t["not_matched"], t["refused"], t["spoof"], t["photos"]]))
        await self._audit(actor, "platform_usage_exported", {"from": report["from"], "to": report["to"], "tenant": str(self._tenant(tenant)) if tenant else None})
        name = f"platform-usage-{report['from']}" + ("" if report["from"] == report["to"] else f"-{report['to']}") + ".csv"
        return "\ufeff" + "\r\n".join(lines) + "\r\n", name

    def _limit(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._exports[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= EXPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)
