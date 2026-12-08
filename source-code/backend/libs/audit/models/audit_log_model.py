"""
@file     libs/audit/models/audit_log_model.py
@module   Audit and logging
@description
  Table audit_log: one row per event, each with a row MAC (DR-18).
  In plain words: an append-only list of who did what and when; each row carries a keyed checksum so a change is detected.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/models/audit_log_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import JSON, BigInteger, DateTime, Index, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class AuditLogModel(DbBase):
    """
    @class AuditLogModel
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: part of Audit and logging: audit writer, events and tamper detection.
    @dependencies DbBase
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-02 | no contract
    """

    __tablename__ = "audit_log"
    __table_args__ = (Index("ix_audit_log_tenant_created", "tenant_id", "created_at"),)

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    tenant_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)
    actor: Mapped[str | None] = mapped_column(String(64), nullable=True)
    action: Mapped[str] = mapped_column(String(40), nullable=False)
    target: Mapped[str | None] = mapped_column(String(200), nullable=True)
    result: Mapped[str] = mapped_column(String(20), nullable=False)
    details: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    row_mac: Mapped[str] = mapped_column(String(64), nullable=False)
