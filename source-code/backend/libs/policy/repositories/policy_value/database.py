"""
@file     libs/policy/repositories/policy_value/database.py
@module   Match policy
@description
  The PostgreSQL policy store: bound parameters only.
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

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.policy.models.policy_values_model import PolicyValues
from libs.policy.repositories.policy_value.contract import PolicyValueRepository, StoredPolicy

GET = text("SELECT match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at FROM tenant_policy WHERE tenant_id = :t")
PUT = text(
    "INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at) "
    "VALUES (:t, :m, :f, :a, :l, :by, now()) "
    "ON CONFLICT (tenant_id) DO UPDATE SET match_threshold = :m, min_face_px = :f, max_head_angle_deg = :a, liveness_threshold = :l, updated_by = :by, updated_at = now()"
)


class PolicyValueDatabaseRepository(PolicyValueRepository):
    """
    @class PolicyValueDatabaseRepository
    @story US-TEN06-001, US-TEN06-002
    @subtask ST-TEN06-001-BE-04
    In plain words: two statements, a read and an upsert.
    @dependencies AsyncSession
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-04 | C-TEN06-01 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get(self, tenant_id: uuid.UUID) -> StoredPolicy | None:
        row = (await self._session.execute(GET, {"t": tenant_id})).first()
        if row is None:
            return None
        return StoredPolicy(PolicyValues(float(row[0]), int(row[1]), int(row[2]), float(row[3])), str(row[4]), row[5])

    async def put(self, tenant_id: uuid.UUID, values: PolicyValues, updated_by: str) -> None:
        await self._session.execute(PUT, {"t": tenant_id, "m": values.match_threshold, "f": values.min_face_px, "a": values.max_head_angle_deg, "l": values.liveness_threshold, "by": updated_by})
