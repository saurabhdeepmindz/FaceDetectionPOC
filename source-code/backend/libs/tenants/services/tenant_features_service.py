"""
@file     libs/tenants/services/tenant_features_service.py
@module   Tenant limits
@description
  TenantFeaturesService.
  In plain words: a platform person reads and sets the capability switches of one tenant; a change is written in one unit of work and audited with the old and new values.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-001, US-PLT02-003, US-PLT02-004
@subtask  ST-PLT02-003-BE-01
@owasp   A01 AC-SEC-PLT-06-06
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.common import ConflictException, InvalidRequestException, TenantScope
from libs.tenants.enums.feature_enum import Feature
from libs.tenants.enums.tenant_status_enum import TenantStatus
from libs.tenants.errors.tenant_not_found_exception import TenantNotFoundException

KNOWN = {f.value for f in Feature}


class TenantFeaturesService:
    """
    @class TenantFeaturesService
    @story US-PLT02-001, US-PLT02-003, US-PLT02-004
    @subtask ST-PLT02-003-BE-01
    @owasp A01 AC-SEC-PLT-06-06
    In plain words: `read` gives every capability on or off; `change` sets the ones sent (a name that is not a capability or a value that is not true or false is 400 and nothing is written; an offboarded tenant is 409; an unknown tenant 404). A change that changes nothing writes no audit entry.
    @dependencies UnitOfWorkService, TenantRepository, TenantFeaturesRepository
    Class RTM: US-PLT02-001, US-PLT02-003, US-PLT02-004 | ST-PLT02-003-BE-01 | no contract | A01 AC-SEC-PLT-06-06
    """

    def __init__(self, unit: Any, tenants: Callable[[Any], Any], features: Callable[[Any], Any],
                 audit: Callable[[str, str, Any, dict[str, Any]], Awaitable[None]]) -> None:
        self._unit, self._tenants, self._features, self._audit = unit, tenants, features, audit

    async def read(self, scope: TenantScope, tenant_id: uuid.UUID) -> dict[str, bool]:
        got: list[dict[str, bool]] = []

        async def act(session: Any) -> None:
            if await self._tenants(session).get_by_id(tenant_id) is None:
                raise TenantNotFoundException()
            got.append(await self._features(session).switches(tenant_id))

        await self._unit.run(scope, [act])
        return got[0]

    async def change(self, scope: TenantScope, actor: str, tenant_id: uuid.UUID, switches: object) -> dict[str, bool]:
        problems: list[tuple[str, str]] = []
        if not isinstance(switches, dict) or not switches:
            raise InvalidRequestException([("features", "required")])
        for name, value in switches.items():
            if name not in KNOWN:
                problems.append((str(name)[:40], "unknown"))
            elif not isinstance(value, bool):
                problems.append((str(name), "boolean"))
        if problems:
            raise InvalidRequestException(problems)
        seen: list[tuple[dict[str, bool], dict[str, bool]]] = []

        async def act(session: Any) -> None:
            tenant = await self._tenants(session).get_by_id(tenant_id)
            if tenant is None:
                raise TenantNotFoundException()
            if tenant.status == TenantStatus.OFFBOARDED.value:
                raise ConflictException()
            repo = self._features(session)
            before = await repo.switches(tenant_id)
            changed = {k: v for k, v in switches.items() if before.get(k) != v}
            if changed:
                await repo.set_many(tenant_id, changed)
            seen.append((before, {**before, **changed}))

        await self._unit.run(scope, [act])
        before, after = seen[0]
        moved = sorted(k for k in after if before[k] != after[k])
        if moved:
            await self._audit(actor, str(tenant_id), tenant_id, {"event": "tenant_features_changed", "changed": moved, "from": {k: before[k] for k in moved}, "to": {k: after[k] for k in moved}})
        return after
