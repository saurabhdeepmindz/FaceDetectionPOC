"""
@file     libs/parameters/services/parameter_decision_service.py
@module   Tenant parameters
@description
  What the Platform administrators do with the requests.
  In plain words: `queue` lists requests (Super Administrator and Support); `approve`, `reject` and `set_direct` are for the Super Administrator only; `expire_waiting` is the scheduled step. An approval applies the value in the same unit of work as the decision.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-004, US-PLT05-005, US-PLT05-006, US-PLT05-009
@subtask  ST-PLT05-005-BE-02
@contract C-PLT05-04, C-PLT05-05, C-PLT05-06, C-PLT05-08
@owasp   A01 A03 A04 A09 AC-SEC-PLT05-005
"""
import uuid
from collections.abc import Callable
from datetime import timedelta
from typing import Any

from libs.audit import AuditAction
from libs.common import ClockService, InvalidRequestException, Principal, TenantScope
from libs.parameters.errors.parameter_conflict_exception import ParameterConflictException
from libs.parameters.errors.parameter_request_not_found_exception import (
    ParameterRequestNotFoundException,
)
from libs.parameters.policies.parameter_catalogue_policy import CATALOGUE, ParameterCataloguePolicy
from libs.parameters.policies.parameter_query_policy import ParameterQueryPolicy
from libs.parameters.policies.parameter_view_policy import ParameterViewPolicy

REASON_LENGTH = (3, 300)
WAITING_DAYS = 14
SUPERSEDED = "Superseded by a change made by the platform."


class ParameterDecisionService:
    """
    @class ParameterDecisionService
    @story US-PLT05-004, US-PLT05-005, US-PLT05-006, US-PLT05-009
    @subtask ST-PLT05-005-BE-02
    @contract C-PLT05-04, C-PLT05-05, C-PLT05-06, C-PLT05-08
    @owasp A01 A03 A04 A09 AC-SEC-PLT05-005
    In plain words: a tenant person or a Support person who decides is 403. `approve` checks the value against the range in force now (409 if it no longer fits), changes the state only if the request is still waiting (a second decision at the same moment is 409)
    and sets the value in force in the same unit of work, so an approved request and the value in force cannot differ. `reject` needs a reason. `set_direct` writes an approved platform request and the value at once and rejects a waiting request of the same key.
    @dependencies UnitOfWorkService, ParameterStoreRepository, audit writer, ClockService
    Class RTM: US-PLT05-005 | ST-PLT05-005-BE-02 | C-PLT05-05 | A01 A03 A04 A09
    """

    def __init__(self, unit: Any, store: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._store, self._audit, self._clock = unit, store, audit, clock or ClockService()

    async def queue(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        super_admin = ParameterViewPolicy.platform_role(actor, writer=False)
        state, tenant, limit, before = ParameterQueryPolicy.queue(query)
        found: list[Any] = []

        async def act(session: Any) -> None:
            found.extend(await self._store(session).requests(tenant, state, before, limit + 1))

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        page = found[:limit]
        now = self._clock.now_utc()
        items = []
        for r in page:
            item = ParameterViewPolicy.view(r, True)
            item["days_waiting"] = (now - r.requested_at).days if r.state == "waiting" else None
            items.append(item)
        return {"items": items, "next_before": page[-1].request_id if len(found) > limit else None, "read_only": not super_admin}

    @staticmethod
    def _id(raw: object) -> int:
        if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
            raise ParameterRequestNotFoundException()
        return raw

    @staticmethod
    def _text(raw: object, required: bool) -> str:
        text = raw.strip() if isinstance(raw, str) else ""
        if not text and not required:
            return ""
        if len(text) > REASON_LENGTH[1] or (required and len(text) < REASON_LENGTH[0]):
            raise InvalidRequestException([("reason" if required else "note", "required" if not text else "length")])
        return text

    async def approve(self, actor: Principal, request_id: object, note: object = None) -> dict[str, Any]:
        ParameterViewPolicy.platform_role(actor, writer=True)
        rid, text = self._id(request_id), self._text(note, False)
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            r = await store.get_request(rid)
            if r is None:
                raise ParameterRequestNotFoundException()
            if r.state != "waiting":
                raise ParameterConflictException("That request was already decided.")
            parameter = ParameterCataloguePolicy.find(r.key)
            if parameter is None or ParameterCataloguePolicy.check(parameter, r.new_value) is not None:
                raise ParameterConflictException("The value is outside the allowed range now.")
            if not await store.decide(rid, "approved", str(actor.subject_id), text or None):
                raise ParameterConflictException("That request was already decided.")
            await store.put_value(r.tenant_id, r.key, r.new_value, rid, str(actor.subject_id))
            made["r"] = await store.get_request(rid)

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        r = made["r"]
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(rid), result="success", tenant_id=r.tenant_id,
                                 details={"event": "parameter_change_approved", "key": r.key, "old": r.old_value, "new": r.new_value, "request_id": rid, "requested_by": r.requested_by, "note": text})
        return ParameterViewPolicy.view(r, True)

    async def reject(self, actor: Principal, request_id: object, reason: object) -> dict[str, Any]:
        ParameterViewPolicy.platform_role(actor, writer=True)
        rid, text = self._id(request_id), self._text(reason, True)
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            r = await store.get_request(rid)
            if r is None:
                raise ParameterRequestNotFoundException()
            if not await store.decide(rid, "rejected", str(actor.subject_id), text):
                raise ParameterConflictException("That request was already decided.")
            made["r"] = await store.get_request(rid)

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        r = made["r"]
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(rid), result="success", tenant_id=r.tenant_id,
                                 details={"event": "parameter_change_rejected", "key": r.key, "old": r.old_value, "new": r.new_value, "request_id": rid, "requested_by": r.requested_by, "reason": text})
        return ParameterViewPolicy.view(r, True)

    async def tenant_values(self, actor: Principal, tenant_id: uuid.UUID) -> dict[str, Any]:
        """The parameters of one tenant for the direct-change screen: each with its range, default and the value in force. Both platform roles may read; Support gets `read_only`."""
        writer = ParameterViewPolicy.platform_role(actor, writer=False)
        got: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            name = await store.tenant_name(tenant_id)
            if name is None:
                raise ParameterRequestNotFoundException()
            got["name"], got["values"] = name, await store.values(tenant_id)

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        items = [{**p.as_dict(), "value": got["values"].get(p.key, p.default), "source": "default" if got["values"].get(p.key) is None else "approved"} for p in CATALOGUE]
        return {"tenant_id": str(tenant_id), "tenant": got["name"], "items": items, "read_only": not writer}

    async def set_direct(self, actor: Principal, tenant_id: uuid.UUID, key: object, value: object, reason: object) -> dict[str, Any]:
        ParameterViewPolicy.platform_role(actor, writer=True)
        parameter = ParameterCataloguePolicy.find(key)
        problems: list[tuple[str, str]] = []
        if parameter is None:
            problems.append(("key", "unknown"))
        else:
            issue = ParameterCataloguePolicy.check(parameter, value, tenant=False)
            if issue:
                problems.append(("value", issue))
        text = reason.strip() if isinstance(reason, str) else ""
        if not REASON_LENGTH[0] <= len(text) <= REASON_LENGTH[1]:
            problems.append(("reason", "required" if not text else "length"))
        if problems or parameter is None or not isinstance(value, int):
            raise InvalidRequestException(problems)
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            if await store.tenant_name(tenant_id) is None:
                raise ParameterRequestNotFoundException()
            old = (await store.values(tenant_id)).get(parameter.key, parameter.default)
            if value == old:
                raise InvalidRequestException([("value", "no_change")])
            for waiting in await store.requests(tenant_id, "waiting", None, 200):
                if waiting.key == parameter.key:
                    await store.decide(waiting.request_id, "rejected", str(actor.subject_id), SUPERSEDED)
            rid = await store.add_request(tenant_id, parameter.key, old, value, text, "platform", str(actor.subject_id), state="approved", decided_by=str(actor.subject_id))
            if rid is None:
                raise ParameterConflictException("A request for this parameter is already waiting.")
            await store.put_value(tenant_id, parameter.key, value, rid, str(actor.subject_id))
            made["r"] = await store.get_request(rid)

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        r = made["r"]
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(r.request_id), result="success", tenant_id=tenant_id,
                                 details={"event": "parameter_set_by_platform", "key": r.key, "old": r.old_value, "new": r.new_value, "request_id": r.request_id, "reason": text})
        return ParameterViewPolicy.view(r, True)

    async def expire_waiting(self) -> int:
        """The scheduled step: a request waiting more than 14 days becomes expired and is audited; it never changes a value. Running it twice changes nothing the second time."""
        cutoff = self._clock.now_utc() - timedelta(days=WAITING_DAYS)
        gone: list[tuple[int, uuid.UUID, str]] = []

        async def act(session: Any) -> None:
            gone.extend(await self._store(session).expire_before(cutoff))

        await self._unit.run(TenantScope.platform_wide("scheduler"), [act])
        for rid, tenant, key in gone:
            await self._audit.record(actor=None, action=AuditAction.ADMIN_ACTION, target=str(rid), result="success", tenant_id=tenant, details={"event": "parameter_change_expired", "key": key, "request_id": rid})
        return len(gone)
