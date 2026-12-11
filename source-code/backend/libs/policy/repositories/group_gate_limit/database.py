"""
@file     libs/policy/repositories/group_gate_limit/database.py
@module   Match policy
@description
  The PostgreSQL version of the store of group gate limits.
  In plain words: three statements; the tenant is in every one.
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
import json
import uuid

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.policy.repositories.group_gate_limit.contract import GroupGateLimitRepository, StoredGroupLimits

ALL = text("SELECT group_id, limits, updated_by, updated_at FROM group_gate_limits WHERE tenant_id = :t ORDER BY group_id")
PUT = text(
    "INSERT INTO group_gate_limits (id, tenant_id, group_id, limits, updated_by, updated_at) VALUES (:id, :t, :g, :l, :by, now()) "
    "ON CONFLICT (tenant_id, group_id) DO UPDATE SET limits = :l, updated_by = :by, updated_at = now()"
)
DELETE = text("DELETE FROM group_gate_limits WHERE tenant_id = :t AND group_id = :g")


class GroupGateLimitDatabaseRepository(GroupGateLimitRepository):
    """
    @class GroupGateLimitDatabaseRepository
    @story US-API04-003
    @subtask ST-API04-003-BE-10
    In plain words: a read, an upsert and a delete.
    @dependencies AsyncSession
    Class RTM: US-API04-003 | ST-API04-003-BE-10 | C-API04-03 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def all_for(self, tenant_id: uuid.UUID) -> list[StoredGroupLimits]:
        rows = (await self._session.execute(ALL, {"t": tenant_id})).all()
        return [StoredGroupLimits(str(r[0]), {k: float(v) for k, v in json.loads(r[1]).items()}, str(r[2]), r[3]) for r in rows]

    async def put(self, tenant_id: uuid.UUID, group_id: str, limits: dict[str, float], updated_by: str) -> None:
        await self._session.execute(PUT, {"id": uuid.uuid4(), "t": tenant_id, "g": group_id, "l": json.dumps(limits, sort_keys=True), "by": updated_by})

    async def delete(self, tenant_id: uuid.UUID, group_id: str) -> int:
        return int((await self._session.execute(DELETE, {"t": tenant_id, "g": group_id})).rowcount or 0)
