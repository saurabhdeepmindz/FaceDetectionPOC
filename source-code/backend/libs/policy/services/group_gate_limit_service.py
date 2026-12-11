"""
@file     libs/policy/services/group_gate_limit_service.py
@module   Match policy
@description
  Gate limits for each group, changed only by the tenant Administrator.
  In plain words: `list`, `save` and `reset` are for the tenant Administrator of the session (the tenant is never a parameter); `save` checks the platform range, keeps the old values when anything is out of range and records who changed which limit from what to what; `limits_for_checks` is what the device API reads.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-003-BE-10
@contract C-API04-03, C-API04-04
@owasp    A01 A03 A04 A09
"""
import re
import uuid
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.common import ClockService, ForbiddenException, InvalidRequestException, Principal, RoleCode, TenantScope
from libs.policy.errors.group_limits_not_found_exception import GroupLimitsNotFoundException
from libs.presence_gate import GateLimits
from libs.presence_gate import GateLimitRangePolicy

GROUP_FORM = re.compile(r"[A-Za-z0-9_-]{1,64}\Z", re.ASCII)
MOST_GROUPS = 200


class GroupGateLimitService:
    """
    @class GroupGateLimitService
    @story US-API04-003, US-API04-004
    @subtask ST-API04-003-BE-11
    @contract C-API04-03, C-API04-04
    @owasp A01 A03 A04 A09
    In plain words: a Viewer, a platform person or a device key cannot read or change group limits; a limit outside the platform range stops the whole save and names the field.
    @dependencies UnitOfWorkService, GroupGateLimitRepository, audit writer, GateLimitRangePolicy
    Class RTM: US-API04-003, US-API04-004 | ST-API04-003-BE-11 | C-API04-03, C-API04-04 | A01 A03 A09
    """

    def __init__(self, unit: Any, repo: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._repo, self._audit, self._clock = unit, repo, audit, clock or ClockService()

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        return tenant

    @staticmethod
    def _group(value: Any) -> str:
        if not isinstance(value, str) or not GROUP_FORM.match(value):
            raise InvalidRequestException([("group_id", "invalid")])
        return value

    async def _all(self, scope: TenantScope, tenant: uuid.UUID) -> list[Any]:
        found: list[Any] = []

        async def act(session: Any) -> None:
            found.extend(await self._repo(session).all_for(tenant))

        await self._unit.run(scope, [act])
        return found

    @staticmethod
    def _row(stored: Any) -> dict[str, Any]:
        return {"group_id": stored.group_id, "limits": stored.limits, "updated_by": stored.updated_by, "updated_at": stored.updated_at.isoformat()}

    async def list(self, actor: Principal) -> dict[str, Any]:
        tenant = self._tenant(actor)
        rows = await self._all(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), tenant)
        return {"groups": [self._row(r) for r in rows], "standard": GateLimits().as_figures(), "ranges": GateLimitRangePolicy.as_dict()}

    async def limits_for_checks(self, tenant_id: uuid.UUID) -> dict[str, dict[str, float]]:
        """What the device API reads: the saved limits of each group of the tenant, by group id."""
        rows = await self._all(TenantScope.for_tenant(str(tenant_id), "check"), tenant_id)
        return {r.group_id: dict(r.limits) for r in rows}

    async def save(self, actor: Principal, group_id: Any, limits: dict[str, Any]) -> dict[str, Any]:
        tenant, group = self._tenant(actor), self._group(group_id)
        scope = TenantScope.for_tenant(str(tenant), str(actor.subject_id))
        problems = GateLimitRangePolicy.check(limits)
        if problems:
            await self._record(actor, tenant, "gate_limits_refused", {"group": group, "fields": [f for f, _ in problems], "reasons": [r for _, r in problems]}, "refused")
            raise InvalidRequestException(problems)
        new, before = GateLimitRangePolicy.clean(limits), {}

        async def act(session: Any) -> None:
            repo = self._repo(session)
            rows = await repo.all_for(tenant)
            before.update({r.group_id: r.limits for r in rows})
            if group not in before and len(before) >= MOST_GROUPS:
                raise InvalidRequestException([("group_id", "too_many_groups")])
            await repo.put(tenant, group, new, str(actor.subject_id))

        await self._unit.run(scope, [act])
        old = before.get(group, {})
        standard = GateLimits().as_figures()
        for field, value in new.items():
            was = old.get(field, standard[field])
            if was != value:
                await self._record(actor, tenant, "gate_limit_changed", {"group": group, "field": field, "old": was, "new": value}, "success")
        for field in set(old) - set(new):  # a limit left out of a new save goes back to the standard
            await self._record(actor, tenant, "gate_limit_changed", {"group": group, "field": field, "old": old[field], "new": standard[field]}, "success")
        return {"group_id": group, "limits": new, "changed": sorted(f for f in set(new) | set(old) if new.get(f) != old.get(f))}

    async def reset(self, actor: Principal, group_id: Any) -> None:
        tenant, group = self._tenant(actor), self._group(group_id)
        removed = [0]

        async def act(session: Any) -> None:
            removed[0] = await self._repo(session).delete(tenant, group)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        if not removed[0]:
            raise GroupLimitsNotFoundException()
        await self._record(actor, tenant, "gate_limits_reset", {"group": group}, "success")

    async def _record(self, actor: Principal, tenant: uuid.UUID, event: str, details: dict[str, Any], result: str) -> None:
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result=result, tenant_id=tenant, details={"event": event, **details})
