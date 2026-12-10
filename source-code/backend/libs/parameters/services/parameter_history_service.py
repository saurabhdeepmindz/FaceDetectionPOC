"""
@file     libs/parameters/services/parameter_history_service.py
@module   Tenant parameters
@description
  The history of parameter changes and its CSV.
  In plain words: a tenant person (Administrator or Viewer) reads the own tenant; a platform person (Super Administrator or Support) reads all tenants and may filter by one; there is no way to change an entry; a CSV is limited to 20 a minute per person and audited.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-008, US-PLT05-014
@subtask  ST-PLT05-008-BE-02
@contract C-PLT05-07
@owasp   A01 A03 A09 AC-SEC-PLT05-008
"""
from collections import defaultdict, deque
from collections.abc import Callable
from datetime import datetime
from typing import Any

from libs.audit import AuditAction
from libs.cache import RateLimitedException
from libs.common import (
    ClockService,
    CsvSafeTextService,
    ForbiddenException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.parameters.policies.parameter_query_policy import IST, ParameterQueryPolicy
from libs.parameters.policies.parameter_view_policy import ParameterViewPolicy

EXPORTS_PER_MINUTE = 20
CSV_ROWS = 100_000
HEAD_TENANT = ["Requested at (IST)", "Parameter", "Old value", "New value", "Requested by (id)", "Requested by", "Reason", "State", "Decided by", "Decided at (IST)", "Note"]


class ParameterHistoryService:
    """
    @class ParameterHistoryService
    @story US-PLT05-008, US-PLT05-014
    @subtask ST-PLT05-008-BE-02
    @contract C-PLT05-07
    @owasp A01 A03 A09 AC-SEC-PLT05-008
    In plain words: every request is one row with who asked (id and shortened name), what changed (old and new), when, and who decided and when; a bad filter is 400; a role outside the four is 403.
    @dependencies UnitOfWorkService, ParameterStoreRepository, audit writer, ClockService
    Class RTM: US-PLT05-008 | ST-PLT05-008-BE-02 | C-PLT05-07 | A01 A03 A09
    """

    def __init__(self, unit: Any, store: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._store, self._audit, self._clock = unit, store, audit, clock or ClockService()
        self._exports: dict[str, deque[datetime]] = defaultdict(deque)

    def _who(self, actor: Principal) -> tuple[bool, Any]:
        """(is a platform person, the tenant of the session or None)."""
        try:
            role = int(actor.role)
        except (TypeError, ValueError):
            raise ForbiddenException("role_not_allowed") from None
        if role in (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT)):
            return True, None
        return False, ParameterViewPolicy.tenant_of(actor, writer=False)

    async def _rows(self, actor: Principal, query: dict[str, Any], platform: bool, tenant_session: Any, extra: int, force: int | None = None) -> tuple[list[Any], int]:
        today = self._clock.now_utc().astimezone(IST).date()
        start, end, tenant, key, limit, before = ParameterQueryPolicy.history(query, today, platform)
        scope = TenantScope.platform_wide(str(actor.subject_id)) if platform else TenantScope.for_tenant(str(tenant_session), str(actor.subject_id))
        found: list[Any] = []

        async def act(session: Any) -> None:
            found.extend(await self._store(session).history(tenant if platform else tenant_session, key, start, end, before, force or limit + extra))

        await self._unit.run(scope, [act])
        return found, limit

    async def read(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        platform, tenant_session = self._who(actor)
        found, limit = await self._rows(actor, query, platform, tenant_session, 1)
        page = found[:limit]
        return {"items": [ParameterViewPolicy.view(r, platform) for r in page], "next_before": page[-1].request_id if len(found) > limit else None}

    def _limit_exports(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._exports[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= EXPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)

    async def export_csv(self, actor: Principal, query: dict[str, Any]) -> tuple[str, str]:
        platform, tenant_session = self._who(actor)
        self._limit_exports(str(actor.subject_id))
        found, _ = await self._rows(actor, {**query, "before": None}, platform, tenant_session, 0, CSV_ROWS)
        rows = [ParameterViewPolicy.view(r, platform) for r in found[:CSV_ROWS]]
        stamp = lambda v: "" if v is None else datetime.fromisoformat(v).astimezone(IST).strftime("%Y-%m-%d %H:%M:%S")  # noqa: E731
        head = (["Tenant"] if platform else []) + HEAD_TENANT
        lines = [CsvSafeTextService.line(head)]
        for i in rows:
            cells = [i["key"], i["old_value"], i["new_value"], i["requested_by_id"], i["requested_by"], i["reason"], i["state"], i["decided_by"] or "", stamp(i["decided_at"]), i["decision_note"] or ""]
            lines.append(CsvSafeTextService.line((([i["tenant"]] if platform else []) + [stamp(i["requested_at"])] + cells)))
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=None, result="success", tenant_id=None if platform else tenant_session,
                                 details={"event": "parameter_history_exported", "rows": len(rows)})
        return "\ufeff" + "\r\n".join(lines) + "\r\n", f"parameter-history-{self._clock.now_utc().astimezone(IST).date().isoformat()}.csv"
