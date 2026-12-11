"""
@file     libs/policy/repositories/group_gate_limit/fakes.py
@module   Match policy
@description
  An in-memory store of group gate limits for tests.
  In plain words: the same calls as the database store, kept in a dict.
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
import uuid
from datetime import UTC, datetime

from libs.policy.repositories.group_gate_limit.contract import GroupGateLimitRepository, StoredGroupLimits


class MemoryGroupGateLimitRepository(GroupGateLimitRepository):
    """One shared store; calling it returns itself so it can stand for the bound repository."""

    def __init__(self) -> None:
        self.rows: dict[tuple[uuid.UUID, str], StoredGroupLimits] = {}

    def __call__(self, session):
        return self

    async def all_for(self, tenant_id):
        return sorted((v for (t, _), v in self.rows.items() if t == tenant_id), key=lambda v: v.group_id)

    async def put(self, tenant_id, group_id, limits, updated_by):
        self.rows[(tenant_id, group_id)] = StoredGroupLimits(group_id, dict(limits), updated_by, datetime.now(UTC))

    async def delete(self, tenant_id, group_id):
        return 1 if self.rows.pop((tenant_id, group_id), None) is not None else 0
