"""
@file     libs/audit/services/check_log_query_service.py
@module   Audit log
@description
  CheckLogQueryService.
  In plain words: what the audit log page shows: the tenant's own checks of a time window, newest first, one check in detail, and the CSV of a window; only the tenant's Administrator and Viewer may read it.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-003, US-TEN07-004
@subtask  ST-TEN07-002-BE-07
@contract C-TEN07-01, C-TEN07-02, C-TEN07-03
@owasp   A01 A03 A04 A09 AC-SEC-TEN-14-01
"""
import base64
import re
import uuid
from collections import defaultdict, deque
from collections.abc import Awaitable, Callable
from datetime import date, datetime, time, timedelta, timezone
from typing import Any

from libs.audit.errors.check_not_found_exception import CheckNotFoundException
from libs.audit.repositories.check_log_read.contract import CheckLogEntry, CheckLogFilter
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

DAY_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
WORD = re.compile(r"[a-z_]{1,30}\Z", re.ASCII)
ID_FORM = re.compile(r"[A-Za-z0-9_.-]{1,100}\Z", re.ASCII)
KIND = re.compile(r"(passed|spoof|roaming)\Z", re.ASCII)
SEARCH = re.compile(r"[A-Za-z0-9 _.@-]{1,60}\Z", re.ASCII)
IST = timezone(timedelta(hours=5, minutes=30))
KEPT_DAYS = 92
DEFAULT_DAYS = 7
EXPORT_DAYS = 31
EXPORT_ROWS = 100_000
EXPORT_BATCH = 1000
DEFAULT_LIMIT = 50
MAX_LIMIT = 200
EXPORTS_PER_MINUTE = 10
HEADER = ["Time (IST)", "Check id", "Call", "Outcome", "Reason", "Group", "Key", "Total ms", "Photos"]


def _total(timings: dict[str, float]) -> float | None:
    if "total" in timings:
        return timings["total"]
    return round(sum(timings.values()), 1) if timings else None


class CheckLogQueryService:
    """
    @class CheckLogQueryService
    @story US-TEN07-002, US-TEN07-003, US-TEN07-004
    @subtask ST-TEN07-002-BE-07
    @owasp A01 A03 A04 A09 AC-SEC-TEN-14-01
    In plain words: `list_checks` gives a page and a cursor for the next; `detail` gives one check with its steps; `export_csv` gives the window as a file; the tenant is the session's, never a parameter; a platform person is 403; a bad filter is 400 and nothing is read; an unknown check and another tenant's check are the same 404.
    @dependencies UnitOfWorkService, CheckLogReadRepository, CsvSafeTextService, IstDayService
    Class RTM: US-TEN07-002, US-TEN07-003, US-TEN07-004 | ST-TEN07-002-BE-07 | C-TEN07-01, C-TEN07-02, C-TEN07-03 | A01 A03 A04 A09
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], audit: Any, clock: ClockService | None = None, export_rows_of: Callable[[uuid.UUID], Awaitable[int]] | None = None) -> None:
        self._export_rows_of = export_rows_of  # the value in force for the tenant (EPIC-PLT-05); None keeps the fixed 100,000
        self._unit, self._read, self._audit = unit, read, audit
        self._clock = clock or ClockService()
        self._exports: dict[str, deque[datetime]] = defaultdict(deque)

    def _today(self) -> date:
        return self._clock.now_utc().astimezone(IST).date()

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role not in (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER)):
            raise ForbiddenException("role_not_allowed")
        return tenant

    def _filter(self, query: dict[str, Any], default_days: int, max_days: int) -> tuple[CheckLogFilter, date, date]:
        today = self._today()
        problems: list[tuple[str, str]] = []
        days: dict[str, date] = {}
        for name, fallback in (("from", today - timedelta(days=default_days - 1)), ("to", today)):
            value = query.get(name)
            if value is None or value == "":
                days[name] = fallback
            elif isinstance(value, str) and DAY_FORM.match(value):
                try:
                    days[name] = date.fromisoformat(value)
                except ValueError:
                    problems.append((name, "invalid"))
            else:
                problems.append((name, "invalid"))
        words = {}
        for name, form in (("outcome", WORD), ("call", WORD), ("group", ID_FORM), ("key", ID_FORM), ("check", ID_FORM), ("kind", KIND), ("search", SEARCH)):
            value = query.get(name)
            if value is None or value == "":
                words[name] = None
            elif isinstance(value, str) and form.match(value):
                words[name] = value
            else:
                problems.append((name, "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        first, last = days["from"], days["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if last > today or first < today - timedelta(days=KEPT_DAYS):
            raise InvalidRequestException([("to" if last > today else "from", "out_of_range")])
        if (last - first).days + 1 > max_days:
            raise InvalidRequestException([("to", "too_long")])
        flt = CheckLogFilter(
            datetime.combine(first, time.min, IST), datetime.combine(last + timedelta(days=1), time.min, IST),
            words["outcome"], words["call"], words["group"], words["key"], words["check"], words["kind"], words["search"],
        )
        return flt, first, last

    @staticmethod
    def _cursor_out(entry: CheckLogEntry) -> str:
        return base64.urlsafe_b64encode(f"{entry.occurred_at.isoformat()}|{entry.entry_id}".encode()).decode().rstrip("=")

    @staticmethod
    def _cursor_in(value: object) -> tuple[datetime, uuid.UUID] | None:
        if value is None or value == "":
            return None
        try:
            if not isinstance(value, str) or len(value) > 120:
                raise ValueError
            raw = base64.urlsafe_b64decode(value + "=" * (-len(value) % 4)).decode()
            at, _, ident = raw.partition("|")
            moment = datetime.fromisoformat(at)
            if moment.tzinfo is None:
                raise ValueError
            return moment, uuid.UUID(ident)
        except (ValueError, UnicodeDecodeError):
            raise InvalidRequestException([("cursor", "invalid")]) from None

    @staticmethod
    def _limit(value: object) -> int:
        if value is None or value == "":
            return DEFAULT_LIMIT
        if isinstance(value, str) and value.isascii() and value.isdigit() and 1 <= int(value) <= MAX_LIMIT:
            return int(value)
        raise InvalidRequestException([("limit", "invalid")])

    @staticmethod
    def _row(e: CheckLogEntry) -> dict[str, Any]:
        return {"check_id": e.request_id, "time": e.occurred_at.isoformat(), "key_prefix": e.key_prefix, "group": e.group_id, "call": e.call, "outcome": e.outcome,
                "reason_code": e.reason_code, "total_ms": _total(e.timings_ms), "photos": e.photos_count, "device": e.device_name,
                "person": None if e.external_user_id is None else {"id": e.external_user_id, "name": e.person_name},
                "match_percent": None if e.match_score is None else round(max(0.0, min(1.0, e.match_score)) * 100)}

    async def list_checks(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        flt, first, last = self._filter(query, DEFAULT_DAYS, KEPT_DAYS + 1)
        after, limit = self._cursor_in(query.get("cursor")), self._limit(query.get("limit"))
        got: list[list[CheckLogEntry]] = []

        async def act(session: Any) -> None:
            got.append(await self._read(session).page(flt, after, limit + 1))

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        rows = got[0]
        more = len(rows) > limit
        shown = rows[:limit]
        return {"rows": [self._row(e) for e in shown], "next_cursor": self._cursor_out(shown[-1]) if more and shown else None,
                "from": first.isoformat(), "to": last.isoformat(), "retention_days": KEPT_DAYS, "empty": not shown and after is None}

    async def detail(self, actor: Principal, check_id: object) -> dict[str, Any]:
        tenant = self._tenant(actor)
        if not isinstance(check_id, str) or not ID_FORM.match(check_id):
            raise CheckNotFoundException()
        got: list[CheckLogEntry | None] = []

        async def act(session: Any) -> None:
            got.append(await self._read(session).one(check_id))

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        e = got[0]
        if e is None or e.occurred_at < self._clock.now_utc() - timedelta(days=KEPT_DAYS + 1):
            raise CheckNotFoundException()
        return {**self._row(e), "steps": {k: v for k, v in sorted(e.timings_ms.items()) if k != "total"}, "strictness": e.strictness_used, "liveness_pass_mark": e.liveness_pass_mark}

    async def export_csv(self, actor: Principal, query: dict[str, Any]) -> tuple[str, str]:
        tenant = self._tenant(actor)
        flt, first, last = self._filter(query, DEFAULT_DAYS, EXPORT_DAYS)
        self._limit_exports(str(actor.subject_id))
        cap = EXPORT_ROWS if self._export_rows_of is None else await self._export_rows_of(tenant)
        got: list[CheckLogEntry] = []

        async def act(session: Any) -> None:
            repo, after = self._read(session), None
            while len(got) <= cap:
                batch = await repo.page(flt, after, EXPORT_BATCH)
                got.extend(batch)
                if len(batch) < EXPORT_BATCH:
                    return
                after = (batch[-1].occurred_at, batch[-1].entry_id)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        if len(got) > cap:
            raise InvalidRequestException([("to", "too_many_rows")])
        lines = [CsvSafeTextService.line(HEADER)]
        for e in got:
            lines.append(CsvSafeTextService.line([e.occurred_at.astimezone(IST).strftime("%Y-%m-%d %H:%M:%S"), e.request_id, e.call, e.outcome, e.reason_code or "", e.group_id, e.key_prefix, _total(e.timings_ms) or "", e.photos_count]))
        await self._audit(actor, tenant, "check_log_exported", {"from": first.isoformat(), "to": last.isoformat(), "rows": len(got)})
        name = f"check-log-{first.isoformat()}" + ("" if first == last else f"-{last.isoformat()}") + ".csv"
        return "\ufeff" + "\r\n".join(lines) + "\r\n", name

    def _limit_exports(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._exports[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= EXPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)
