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

GATE = "min_face_height_percent, max_centre_offset_percent, max_yaw_deg, max_pitch_deg, max_roll_deg"
GET = text(f"SELECT match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at, {GATE} FROM tenant_policy WHERE tenant_id = :t")
PUT = text(
    f"INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at, {GATE}) "
    "VALUES (:t, :m, :f, :a, :l, :by, now(), :gh, :go, :gy, :gp, :gr) "
    "ON CONFLICT (tenant_id) DO UPDATE SET match_threshold = :m, min_face_px = :f, max_head_angle_deg = :a, liveness_threshold = :l, updated_by = :by, updated_at = now(), "
    "min_face_height_percent = :gh, max_centre_offset_percent = :go, max_yaw_deg = :gy, max_pitch_deg = :gp, max_roll_deg = :gr"
)


class PolicyValueDatabaseRepository(PolicyValueRepository):
    """
    @class PolicyValueDatabaseRepository
    @story US-TEN06-001, US-TEN06-002
    @subtask ST-TEN06-001-BE-04
    In plain words: two statements, a read and an upsert (nine values since R133; the five gate limits may be NULL = standard).
    @dependencies AsyncSession
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-04 | C-TEN06-01 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get(self, tenant_id: uuid.UUID) -> StoredPolicy | None:
        row = (await self._session.execute(GET, {"t": tenant_id})).first()
        if row is None:
            return None
        gate = [None if v is None else int(v) for v in row[6:11]]  # R133: NULL means the platform standard
        return StoredPolicy(PolicyValues(float(row[0]), int(row[1]), int(row[2]), float(row[3]), *gate), str(row[4]), row[5])

    async def put(self, tenant_id: uuid.UUID, values: PolicyValues, updated_by: str) -> None:
        await self._session.execute(PUT, {"t": tenant_id, "m": values.match_threshold, "f": values.min_face_px, "a": values.max_head_angle_deg, "l": values.liveness_threshold, "by": updated_by,
                                                  "gh": values.min_face_height_percent, "go": values.max_centre_offset_percent, "gy": values.max_yaw_deg, "gp": values.max_pitch_deg, "gr": values.max_roll_deg})
