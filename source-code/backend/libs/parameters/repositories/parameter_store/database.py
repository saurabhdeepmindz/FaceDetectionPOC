"""
@file     libs/parameters/repositories/parameter_store/database.py
@module   Tenant parameters
@description
  The PostgreSQL version of the parameter store (the only place with SQL for these tables).
  In plain words: literal statements only; the state change is one conditional UPDATE so two decisions at once cannot both win.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001 to US-PLT05-009
@subtask  ST-PLT05-001-BE-04
@contract C-PLT05-01 to C-PLT05-07
@owasp   A01 A03 A04 A09 AC-SEC-PLT05-001
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.parameters.policies.parameter_catalogue_policy import BY_KEY, GATE_KEYS
from libs.parameters.repositories.parameter_store.contract import (
    ParameterRequest,
    ParameterStoreRepository,
)

COLUMNS = (
    "r.id, r.tenant_id, t.name, r.key, r.old_value, r.new_value, r.reason, r.state, r.origin, r.requested_by, ru.username, r.requested_at, r.decided_by, du.username, r.decided_at, r.decision_note"
)
FROM = (
    "FROM parameter_requests r JOIN tenants t ON t.id = r.tenant_id "
    "LEFT JOIN admin_users ru ON CAST(ru.id AS text) = r.requested_by "
    "LEFT JOIN admin_users du ON CAST(du.id AS text) = r.decided_by "
)
NAME = text("SELECT name FROM tenants WHERE id = :t")
VALUES = text("SELECT key, value FROM parameter_values WHERE tenant_id = :t")
POLICY_VALUES = text("SELECT round(match_threshold * 100), min_face_px, max_head_angle_deg, round(liveness_threshold * 100) FROM tenant_policy WHERE tenant_id = :t")
# The four strictness keys also live in tenant_policy, which the checks read; a row is created from the catalogue defaults when the tenant never saved one.
POLICY_PUT = {
    "match_threshold_pct": text(
        "INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at) "
        "VALUES (:t, :v / 100.0, :dpx, :dang, :dlv / 100.0, :by, now()) "
        "ON CONFLICT (tenant_id) DO UPDATE SET match_threshold = :v / 100.0, updated_by = :by, updated_at = now()"
    ),
    "min_face_px": text(
        "INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at) "
        "VALUES (:t, :dm / 100.0, :v, :dang, :dlv / 100.0, :by, now()) "
        "ON CONFLICT (tenant_id) DO UPDATE SET min_face_px = :v, updated_by = :by, updated_at = now()"
    ),
    "max_head_angle_deg": text(
        "INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at) "
        "VALUES (:t, :dm / 100.0, :dpx, :v, :dlv / 100.0, :by, now()) "
        "ON CONFLICT (tenant_id) DO UPDATE SET max_head_angle_deg = :v, updated_by = :by, updated_at = now()"
    ),
    "liveness_threshold_pct": text(
        "INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at) "
        "VALUES (:t, :dm / 100.0, :dpx, :dang, :v / 100.0, :by, now()) "
        "ON CONFLICT (tenant_id) DO UPDATE SET liveness_threshold = :v / 100.0, updated_by = :by, updated_at = now()"
    ),
}
# R133: the five gate limits are mirrored into their own columns of tenant_policy (the other columns keep their values; a row is made from the defaults when none exists). The key is a fixed catalogue key, never text from the request.
for _key in GATE_KEYS:
    POLICY_PUT[_key] = text(
        f"INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by, updated_at, {_key}) "
        "VALUES (:t, :dm / 100.0, :dpx, :dang, :dlv / 100.0, :by, now(), :v) "
        f"ON CONFLICT (tenant_id) DO UPDATE SET {_key} = :v, updated_by = :by, updated_at = now()"
    )
PUT = text(
    "INSERT INTO parameter_values (tenant_id, key, value, request_id, set_by, set_at) VALUES (:t, :k, :v, :r, :by, now()) "
    "ON CONFLICT (tenant_id, key) DO UPDATE SET value = :v, request_id = :r, set_by = :by, set_at = now()"
)
ADD = text(
    "INSERT INTO parameter_requests (tenant_id, key, old_value, new_value, reason, state, origin, requested_by, decided_by, decided_at) "
    "VALUES (:t, :k, :o, :n, :why, :s, :origin, :by, :dby, CASE WHEN CAST(:s AS varchar) = 'waiting' THEN NULL ELSE now() END) "
    "ON CONFLICT (tenant_id, key) WHERE state = 'waiting' DO NOTHING RETURNING id"
)
GET = text(f"SELECT {COLUMNS} {FROM} WHERE r.id = :id")
DECIDE = text("UPDATE parameter_requests SET state = :s, decided_by = :by, decided_at = now(), decision_note = :note WHERE id = :id AND state = 'waiting'")
LIST = text(
    f"SELECT {COLUMNS} {FROM} WHERE (CAST(:t AS uuid) IS NULL OR r.tenant_id = :t) AND (CAST(:s AS text) IS NULL OR r.state = :s) "
    "AND (CAST(:before AS bigint) IS NULL OR r.id < :before) ORDER BY r.id DESC LIMIT :limit"
)
HISTORY = text(
    f"SELECT {COLUMNS} {FROM} WHERE (CAST(:t AS uuid) IS NULL OR r.tenant_id = :t) AND (CAST(:k AS text) IS NULL OR r.key = :k) "
    "AND r.requested_at >= :start AND r.requested_at < :end AND (CAST(:before AS bigint) IS NULL OR r.id < :before) ORDER BY r.id DESC LIMIT :limit"
)
UNSEEN = text("SELECT id FROM parameter_requests WHERE tenant_id = :t AND requested_by = :by AND origin = 'tenant' AND state IN ('approved', 'rejected', 'expired') AND seen_at IS NULL ORDER BY id DESC LIMIT 20")
SEEN = text("UPDATE parameter_requests SET seen_at = now() WHERE id = :id AND tenant_id = :t AND requested_by = :by AND origin = 'tenant' AND state IN ('approved', 'rejected', 'expired') AND seen_at IS NULL")
EXPIRE = text("UPDATE parameter_requests SET state = 'expired', decided_at = now() WHERE state = 'waiting' AND requested_at < :cutoff RETURNING id, tenant_id, key")

POLICY_ORDER = ("match_threshold_pct", "min_face_px", "max_head_angle_deg", "liveness_threshold_pct")


def _row(r: Any) -> ParameterRequest:
    return ParameterRequest(int(r[0]), r[1], r[2], str(r[3]), int(r[4]), int(r[5]), str(r[6]), str(r[7]), str(r[8]), str(r[9]), r[10], r[11], r[12], r[13], r[14], r[15])


class ParameterStoreDatabaseRepository(ParameterStoreRepository):
    """
    @class ParameterStoreDatabaseRepository
    @story US-PLT05-001 to US-PLT05-009
    @subtask ST-PLT05-001-BE-04
    In plain words: the statements above, one method each.
    @dependencies AsyncSession
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-04 | C-PLT05-01 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def tenant_name(self, tenant_id: uuid.UUID) -> str | None:
        row = (await self._session.execute(NAME, {"t": tenant_id})).first()
        return None if row is None else str(row[0])

    async def values(self, tenant_id: uuid.UUID) -> dict[str, int]:
        found = {str(k): int(v) for k, v in (await self._session.execute(VALUES, {"t": tenant_id})).all()}
        saved = (await self._session.execute(POLICY_VALUES, {"t": tenant_id})).first()
        if saved is not None:
            found.update(dict(zip(POLICY_ORDER, (int(x) for x in saved), strict=True)))
        return found

    async def put_value(self, tenant_id: uuid.UUID, key: str, value: int, request_id: int, set_by: str) -> None:
        await self._session.execute(PUT, {"t": tenant_id, "k": key, "v": str(value), "r": request_id, "by": set_by})
        if key in POLICY_PUT:
            defaults = {"dm": BY_KEY["match_threshold_pct"].default, "dpx": BY_KEY["min_face_px"].default, "dang": BY_KEY["max_head_angle_deg"].default, "dlv": BY_KEY["liveness_threshold_pct"].default}
            await self._session.execute(POLICY_PUT[key], {"t": tenant_id, "v": value, "by": set_by, **defaults})

    async def add_request(self, tenant_id: uuid.UUID, key: str, old: int, new: int, reason: str, origin: str, requested_by: str, state: str = "waiting", decided_by: str | None = None) -> int | None:
        row = (await self._session.execute(ADD, {"t": tenant_id, "k": key, "o": str(old), "n": str(new), "why": reason, "s": state, "origin": origin, "by": requested_by, "dby": decided_by})).first()
        return None if row is None else int(row[0])

    async def get_request(self, request_id: int) -> ParameterRequest | None:
        row = (await self._session.execute(GET, {"id": request_id})).first()
        return None if row is None else _row(row)

    async def decide(self, request_id: int, to_state: str, decided_by: str | None, note: str | None) -> bool:
        return bool((await self._session.execute(DECIDE, {"id": request_id, "s": to_state, "by": decided_by, "note": note})).rowcount)

    async def requests(self, tenant_id: uuid.UUID | None, state: str | None, before: int | None, limit: int) -> list[ParameterRequest]:
        return [_row(r) for r in (await self._session.execute(LIST, {"t": tenant_id, "s": state, "before": before, "limit": limit})).all()]

    async def history(self, tenant_id: uuid.UUID | None, key: str | None, start: datetime, end: datetime, before: int | None, limit: int) -> list[ParameterRequest]:
        return [_row(r) for r in (await self._session.execute(HISTORY, {"t": tenant_id, "k": key, "start": start, "end": end, "before": before, "limit": limit})).all()]

    async def unseen(self, tenant_id: uuid.UUID, requested_by: str) -> list[int]:
        return [int(r[0]) for r in (await self._session.execute(UNSEEN, {"t": tenant_id, "by": requested_by})).all()]

    async def mark_seen(self, tenant_id: uuid.UUID, request_id: int, requested_by: str) -> bool:
        return bool((await self._session.execute(SEEN, {"id": request_id, "t": tenant_id, "by": requested_by})).rowcount)

    async def expire_before(self, cutoff: datetime) -> list[tuple[int, uuid.UUID, str]]:
        return [(int(r[0]), r[1], str(r[2])) for r in (await self._session.execute(EXPIRE, {"cutoff": cutoff})).all()]
