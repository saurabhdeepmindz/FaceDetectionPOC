"""
@file     libs/database/models/idempotency_key_model.py
@module   Input handling
@description
  Table idempotency_keys: one row per (tenant, key) with the hash of the first request and, when done, its stored result.
  In plain words: remembers a request key so a repeat has no second effect; rows expire after 24 hours.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/models/idempotency_key_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-02
@owasp   A04 AC-SEC-PLT-20
"""
import uuid
from datetime import datetime

from sqlalchemy import JSON, CheckConstraint, DateTime, String, UniqueConstraint, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase

IN_PROGRESS = "in_progress"
DONE = "done"


class IdempotencyKeyModel(DbBase):
    """
    @class IdempotencyKeyModel
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-02
    @owasp A04 AC-SEC-PLT-20
    In plain words: part of table idempotency_keys; holds a hash of the body, never the body.
    @dependencies DbBase
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-02 | no contract | A04 AC-SEC-PLT-20
    """

    __tablename__ = "idempotency_keys"
    __table_args__ = (
        UniqueConstraint("tenant_id", "key", name="uq_idempotency_tenant_key"),
        CheckConstraint("status in ('in_progress', 'done')", name="ck_idempotency_status"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    key: Mapped[str] = mapped_column(String(255), nullable=False)
    request_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    response_json: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default=IN_PROGRESS)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
