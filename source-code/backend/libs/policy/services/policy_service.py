"""
@file     libs/policy/services/policy_service.py
@module   Match policy
@description
  PolicyService: what the Match Strictness and Policy page reads and saves, and what a check reads.
  In plain words: the Administrator reads and saves the tenant's four values inside the allowed ranges; every changed value is recorded with its old and new value; a refused save is recorded too; a check reads the saved values or the defaults.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-001-BE-01
@contract C-TEN06-01, C-TEN06-02, C-TEN06-04
@owasp   A01 A03 A04 A09 AC-SEC-TEN-13-01
"""
import uuid
from collections.abc import Callable
from datetime import datetime
from typing import Any

from libs.audit import AuditAction
from libs.common import (
    ClockService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.policy.models.policy_values_model import (
    ALL_FIELDS,
    DEFAULT_RANGES,
    DEFAULT_VALUES,
    FIELDS,
    GATE_FIELDS,
    PolicyRanges,
    PolicyValues,
)
from libs.policy.policies.platform_limits_policy import PlatformLimitsPolicy
from libs.policy.repositories.policy_value.contract import StoredPolicy


class PolicyService:
    """
    @class PolicyService
    @story US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004, US-TEN06-013
    @subtask ST-TEN06-001-BE-06
    @contract C-TEN06-01, C-TEN06-02, C-TEN06-03, C-TEN06-04
    @owasp A01 A03 A04 A09 AC-SEC-TEN-13-01
    In plain words: `read` and `save` are for the tenant Administrator of the session (a Viewer and a platform person are 403, the tenant is never a parameter); `save` checks the ranges current now, never ones sent with the request; `values_for_checks` is what a check reads.
    @dependencies UnitOfWorkService, PolicyValueRepository, audit writer, PlatformLimitsPolicy
    Class RTM: US-TEN06-001, US-TEN06-002 | ST-TEN06-001-BE-06 | C-TEN06-01, C-TEN06-02 | A01 A03 A09
    """

    def __init__(self, unit: Any, repo: Callable[[Any], Any], audit: Any, clock: ClockService | None = None, ranges: PolicyRanges = DEFAULT_RANGES, defaults: PolicyValues = DEFAULT_VALUES) -> None:
        self._unit, self._repo, self._audit = unit, repo, audit
        self._clock, self._ranges, self._defaults = clock or ClockService(), ranges, defaults

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        return tenant

    def _view(self, stored: StoredPolicy | None) -> dict[str, Any]:
        values = stored.values if stored else self._defaults
        last = None if stored is None else {"by": stored.updated_by, "at": _iso(stored.updated_at)}
        return {"policy": values.shown(), "defaults": self._defaults.shown(), "ranges": self._ranges.as_dict(), "is_default": stored is None, "last_change": last}  # R133: nine values; a gate limit nobody set shows the standard

    async def _stored(self, scope: TenantScope, tenant: uuid.UUID) -> StoredPolicy | None:
        got: list[StoredPolicy | None] = []

        async def act(session: Any) -> None:
            got.append(await self._repo(session).get(tenant))

        await self._unit.run(scope, [act])
        return got[0]

    async def read(self, actor: Principal) -> dict[str, Any]:
        tenant = self._tenant(actor)
        return self._view(await self._stored(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), tenant))

    async def values_for_checks(self, tenant_id: uuid.UUID) -> PolicyValues:
        """What a check uses: the saved values of the tenant, or the defaults when it never saved."""
        stored = await self._stored(TenantScope.for_tenant(str(tenant_id), "check"), tenant_id)
        return stored.values if stored else self._defaults

    async def save(self, actor: Principal, body: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        scope = TenantScope.for_tenant(str(tenant), str(actor.subject_id))
        sent = {f: body.get(f) for f in FIELDS}
        gate_sent = {f: body[f] for f in GATE_FIELDS if f in body}  # R133: a limit left out keeps its saved value; None sends it back to the standard
        problems = PlatformLimitsPolicy.check({**sent, **gate_sent}, self._ranges)
        if problems:
            await self._record(actor, tenant, "policy_change_refused", {"fields": [f for f, _ in problems], "reasons": [r for _, r in problems]}, "refused")
            raise InvalidRequestException(problems)
        base = PlatformLimitsPolicy.clean(sent)
        gate_new = PlatformLimitsPolicy.clean_gate(gate_sent)
        old_box: list[PolicyValues] = []
        new_box: list[PolicyValues] = []

        async def act(session: Any) -> None:
            repo = self._repo(session)
            before = await repo.get(tenant)
            old = before.values if before else self._defaults
            old_box.append(old)
            new = base.with_gate({f: getattr(old, f) for f in GATE_FIELDS}).with_gate(gate_new)
            new_box.append(new)
            if before is None or before.values != new:
                await repo.put(tenant, new, str(actor.subject_id))

        await self._unit.run(scope, [act])
        old_shown, new_shown = old_box[0].shown(), new_box[0].shown()
        changed = [f for f in ALL_FIELDS if old_shown[f] != new_shown[f]]
        for f in changed:
            await self._record(actor, tenant, "policy_changed", {"field": f, "old": old_shown[f], "new": new_shown[f]}, "success")
        view = self._view(await self._stored(scope, tenant))
        return {**view, "changed": changed}

    async def _record(self, actor: Principal, tenant: uuid.UUID, event: str, details: dict[str, Any], result: str) -> None:
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result=result, tenant_id=tenant, details={"event": event, **details})


def _iso(moment: datetime) -> str:
    return moment.isoformat()
