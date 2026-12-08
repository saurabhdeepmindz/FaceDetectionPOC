"""
@file     libs/api_keys/models/api_key_model.py
@module   Session and credentials
@description
  Table api_keys: one row per device key; only the SHA-256 of the key is stored (never the key).
  In plain words: the public key id and the hash of the whole key, the tenant, the scopes and the status (active or revoked).
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/models/api_key_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-02
@owasp   A02 AC-SEC-PLT-07
"""
import uuid
from datetime import datetime

from sqlalchemy import JSON, CheckConstraint, DateTime, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase

ACTIVE = "active"
REVOKED = "revoked"


class ApiKeyModel(DbBase):
    """
    @class ApiKeyModel
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-02
    @owasp A02 AC-SEC-PLT-07
    In plain words: part of table api_keys (Annex C); no column can hold the key itself.
    @dependencies DbBase
    Class RTM: US-SEC01-013 | ST-SEC01-013-BE-02 | no contract | A02 AC-SEC-PLT-07
    """

    __tablename__ = "api_keys"
    __table_args__ = (CheckConstraint("status in ('active', 'revoked')", name="ck_api_keys_status"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    key_id: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    key_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    label: Mapped[str | None] = mapped_column(String(100), nullable=True)
    scopes: Mapped[list | None] = mapped_column(JSON, nullable=True)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default=ACTIVE, server_default=ACTIVE)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    last_used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
