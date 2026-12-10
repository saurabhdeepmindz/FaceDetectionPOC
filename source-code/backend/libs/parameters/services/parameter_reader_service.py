"""
@file     libs/parameters/services/parameter_reader_service.py
@module   Tenant parameters
@description
  The one place that answers 'what is the value in force for this tenant'.
  In plain words: the approved value of the tenant, else the catalogue default; read on every call (no cache); a waiting or rejected request never changes it.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-007
@subtask  ST-PLT05-007-BE-01
@contract C-PLT05-01
@owasp   A01 AC-SEC-PLT05-007
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.common import TenantScope
from libs.parameters.policies.parameter_catalogue_policy import BY_KEY, CATALOGUE


class ParameterReaderService:
    """
    @class ParameterReaderService
    @story US-PLT05-007
    @subtask ST-PLT05-007-BE-01
    @contract C-PLT05-01
    @owasp A01 AC-SEC-PLT05-007
    In plain words: `value_for(tenant, key)` gives one number; `effective(tenant)` gives every key; a key that is not in the catalogue is a programming error (KeyError), never a guess.
    @dependencies UnitOfWorkService, ParameterStoreRepository
    Class RTM: US-PLT05-007 | ST-PLT05-007-BE-01 | C-PLT05-01 | A01
    """

    def __init__(self, unit: Any, store: Callable[[Any], Any]) -> None:
        self._unit, self._store = unit, store

    async def effective(self, tenant_id: uuid.UUID) -> dict[str, int]:
        got: list[dict[str, int]] = []

        async def act(session: Any) -> None:
            got.append(await self._store(session).values(tenant_id))

        await self._unit.run(TenantScope.for_tenant(str(tenant_id), "parameters"), [act])
        return {p.key: got[0].get(p.key, p.default) for p in CATALOGUE}

    async def value_for(self, tenant_id: uuid.UUID, key: str) -> int:
        if key not in BY_KEY:
            raise KeyError(key)
        return (await self.effective(tenant_id))[key]
