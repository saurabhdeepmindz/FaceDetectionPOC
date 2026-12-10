"""
@file     libs/parameters/services/parameter_request_service.py
@module   Tenant parameters
@description
  What the Tenant Administrator does on the Parameters page.
  In plain words: `view` lists the parameters with the value in force, the waiting request and the last decision (an Administrator or a Viewer); `ask` sends a change request and `withdraw` takes a waiting one back (Administrator only); nothing changes a value.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001, US-PLT05-002, US-PLT05-003
@subtask  ST-PLT05-002-BE-02
@contract C-PLT05-01, C-PLT05-02, C-PLT05-03
@owasp   A01 A03 A04 A09 AC-SEC-PLT05-002
"""
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.cache import RateLimitedException
from libs.common import ClockService, InvalidRequestException, Principal, RoleCode, TenantScope
from libs.parameters.errors.parameter_conflict_exception import ParameterConflictException
from libs.parameters.errors.parameter_request_not_found_exception import (
    ParameterRequestNotFoundException,
)
from libs.parameters.policies.parameter_catalogue_policy import CATALOGUE, ParameterCataloguePolicy
from libs.parameters.policies.parameter_view_policy import ParameterViewPolicy

REASON_LENGTH = (3, 300)
ASKS_PER_HOUR = 30


class ParameterRequestService:
    """
    @class ParameterRequestService
    @story US-PLT05-001, US-PLT05-002, US-PLT05-003
    @subtask ST-PLT05-002-BE-02
    @contract C-PLT05-01, C-PLT05-02, C-PLT05-03
    @owasp A01 A03 A04 A09 AC-SEC-PLT05-002
    In plain words: the tenant is always the one of the session. `ask`: an unknown key, a value outside the range now or past the safe side, no change, or a bad reason is 400; a request already waiting for the key is 409; the audit entry follows the stored request.
    `withdraw`: only a waiting request of the own tenant (another tenant's is 404, a decided one 409). A platform person, or a Viewer who writes, is 403.
    @dependencies UnitOfWorkService, ParameterStoreRepository, audit writer, ClockService
    Class RTM: US-PLT05-002 | ST-PLT05-002-BE-02 | C-PLT05-02 | A01 A03 A04 A09
    """

    def __init__(self, unit: Any, store: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._store, self._audit, self._clock = unit, store, audit, clock or ClockService()
        self._asked: dict[str, list[Any]] = {}

    def _limit(self, who: str) -> None:
        now = self._clock.now_utc()
        window = [t for t in self._asked.get(who, []) if (now - t).total_seconds() < 3600]
        if len(window) >= ASKS_PER_HOUR:
            raise RateLimitedException(retry_after=max(1, 3600 - int((now - window[0]).total_seconds())))
        window.append(now)
        self._asked[who] = window

    async def view(self, actor: Principal) -> dict[str, Any]:
        tenant = ParameterViewPolicy.tenant_of(actor, writer=False)
        got: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            got["values"] = await store.values(tenant)
            got["requests"] = await store.requests(tenant, None, None, 200)
            got["notices"] = [r for r in [await store.get_request(i) for i in await store.unseen(tenant, str(actor.subject_id))] if r is not None]

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        items = []
        for p in CATALOGUE:
            mine = [r for r in got["requests"] if r.key == p.key]
            waiting = next((r for r in mine if r.state == "waiting"), None)
            decided = next((r for r in mine if r.state in ("approved", "rejected", "expired")), None)
            value = got["values"].get(p.key)
            items.append({**p.as_dict(), "value": p.default if value is None else value, "source": "default" if value is None else "approved",
                          "waiting": None if waiting is None else ParameterViewPolicy.view(waiting, False), "last_decision": None if decided is None else ParameterViewPolicy.view(decided, False)})
        return {"items": items, "read_only": int(actor.role) != int(RoleCode.TENANT_ADMIN), "notices": [ParameterViewPolicy.view(r, False) for r in got["notices"]]}

    async def ask(self, actor: Principal, body: dict[str, Any]) -> dict[str, Any]:
        tenant = ParameterViewPolicy.tenant_of(actor, writer=True)
        parameter = ParameterCataloguePolicy.find(body.get("key"))
        problems: list[tuple[str, str]] = []
        if parameter is None:
            problems.append(("key", "unknown"))
        else:
            issue = ParameterCataloguePolicy.check(parameter, body.get("value"))
            if issue:
                problems.append(("value", issue))
        reason = body.get("reason")
        text = reason.strip() if isinstance(reason, str) else ""
        if not REASON_LENGTH[0] <= len(text) <= REASON_LENGTH[1]:
            problems.append(("reason", "required" if not text else "length"))
        if problems or parameter is None:
            raise InvalidRequestException(problems)
        self._limit(str(actor.subject_id))
        new = int(body["value"])
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            old = (await store.values(tenant)).get(parameter.key, parameter.default)
            if new == old:
                raise InvalidRequestException([("value", "no_change")])
            rid = await store.add_request(tenant, parameter.key, old, new, text, "tenant", str(actor.subject_id))
            if rid is None:
                raise ParameterConflictException("A request for this parameter is already waiting.")
            made["id"], made["old"] = rid, old
            made["request"] = await store.get_request(rid)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(made["id"]), result="success", tenant_id=tenant,
                                 details={"event": "parameter_change_requested", "key": parameter.key, "old": made["old"], "new": new, "reason": text, "request_id": made["id"]})
        return ParameterViewPolicy.view(made["request"], False)

    async def dismiss(self, actor: Principal, request_id: int) -> None:
        """The person who asked dismisses the notice of a decision; a request that is not theirs, not decided or already dismissed is 404."""
        tenant = ParameterViewPolicy.tenant_of(actor, writer=True)
        done: dict[str, bool] = {}

        async def act(session: Any) -> None:
            done["ok"] = await self._store(session).mark_seen(tenant, request_id, str(actor.subject_id))

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        if not done["ok"]:
            raise ParameterRequestNotFoundException()

    async def withdraw(self, actor: Principal, request_id: int) -> None:
        tenant = ParameterViewPolicy.tenant_of(actor, writer=True)
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            r = await store.get_request(request_id)
            if r is None or r.tenant_id != tenant:
                raise ParameterRequestNotFoundException()
            if not await store.decide(request_id, "withdrawn", str(actor.subject_id), None):
                raise ParameterConflictException("That request was already decided.")
            seen["r"] = r

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        r = seen["r"]
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(request_id), result="success", tenant_id=tenant,
                                 details={"event": "parameter_change_withdrawn", "key": r.key, "old": r.old_value, "new": r.new_value, "request_id": request_id})
