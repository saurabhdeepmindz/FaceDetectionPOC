"""
@file     libs/audit/services/platform_audit_read_service.py
@module   Audit
@description
  The action log of the platform administrators.
  In plain words: `read(actor, query)` gives what platform administrators did (sign-ins, additions, role changes, unlocks, removals, resets), newest first, in a period and one page at a time;
  a Platform Super Administrator and a Platform Support person may read it (Support reads only; decision of R64, TBD-PLT04-01 closed); names are shortened so no full e-mail address leaves the server.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-007
@subtask  ST-PLT04-007-BE-05
@contract C-PLT04-07
@owasp   A01 A09 AC-SEC-PLT-08-01
"""
import re
from collections.abc import Callable
from datetime import date, datetime, time, timedelta, timezone
from typing import Any

from libs.audit.repositories.platform_audit_read.contract import PlatformAuditEntry
from libs.common import (
    ClockService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)

DAY_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
NUMBER = re.compile(r"\d{1,18}\Z", re.ASCII)
IST = timezone(timedelta(hours=5, minutes=30))
KEPT_DAYS = 365
DEFAULT_DAYS = 30
DEFAULT_LIMIT, MAX_LIMIT = 50, 200


def shorten(name: str | None) -> str | None:
    """`ab***@domain` for an address; anything else is returned as it is (an id, a tenant)."""
    if name is None or "@" not in name:
        return name
    local, _, domain = name.partition("@")
    return f"{local[:2]}***@{domain}"


class PlatformAuditReadService:
    """
    @class PlatformAuditReadService
    @story US-PLT04-007
    @subtask ST-PLT04-007-BE-05
    @contract C-PLT04-07
    @owasp A01 A09 AC-SEC-PLT-08-01
    In plain words: a bad filter is 400 and nothing is read; anyone but a platform person is 403; `next_before` is the cursor of the next page (None at the end).
    @dependencies UnitOfWorkService, PlatformAuditReadRepository
    Class RTM: US-PLT04-007 | ST-PLT04-007-BE-05 | C-PLT04-07 | A01 A09
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], clock: ClockService) -> None:
        self._unit, self._read, self._clock = unit, read, clock

    async def read(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        """One page of the action log for the period in `query` (`from`, `to`, `limit`, `before`)."""
        try:
            allowed = int(actor.role) in (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT))
        except (TypeError, ValueError):
            allowed = False
        if not allowed:
            raise ForbiddenException("role_not_allowed")
        start, end, limit, before = self._filters(query)
        found: list[PlatformAuditEntry] = []

        async def act(session: Any) -> None:
            found.extend(await self._read(session).entries(start, end, before, limit + 1))

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        page = found[:limit]
        return {"items": [self._item(e) for e in page], "next_before": page[-1].entry_id if len(found) > limit else None}

    def _filters(self, query: dict[str, Any]) -> tuple[datetime, datetime, int, int | None]:
        today = self._clock.now_utc().astimezone(IST).date()
        problems: list[tuple[str, str]] = []
        days: dict[str, date] = {}
        for name, fallback in (("from", today - timedelta(days=DEFAULT_DAYS - 1)), ("to", today)):
            value = query.get(name)
            if value in (None, ""):
                days[name] = fallback
            elif isinstance(value, str) and DAY_FORM.match(value):
                try:
                    days[name] = date.fromisoformat(value)
                except ValueError:
                    problems.append((name, "invalid"))
            else:
                problems.append((name, "invalid"))
        limit, before = DEFAULT_LIMIT, None
        raw = query.get("limit")
        if raw not in (None, ""):
            if isinstance(raw, str) and NUMBER.match(raw) and 1 <= int(raw) <= MAX_LIMIT:
                limit = int(raw)
            else:
                problems.append(("limit", "invalid"))
        raw = query.get("before")
        if raw not in (None, ""):
            if isinstance(raw, str) and NUMBER.match(raw):
                before = int(raw)
            else:
                problems.append(("before", "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        first, last = days["from"], days["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if last > today or first < today - timedelta(days=KEPT_DAYS):
            raise InvalidRequestException([("to" if last > today else "from", "out_of_range")])
        return datetime.combine(first, time.min, IST), datetime.combine(last + timedelta(days=1), time.min, IST), limit, before

    @staticmethod
    def _item(entry: PlatformAuditEntry) -> dict[str, Any]:
        return {"id": entry.entry_id, "at": entry.at.isoformat(), "by": shorten(entry.actor_name), "action": entry.event or entry.action,
                "target": shorten(entry.target_name) if entry.target_name else entry.target, "result": entry.result}
