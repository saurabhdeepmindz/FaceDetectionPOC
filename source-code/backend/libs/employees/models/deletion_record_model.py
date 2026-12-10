"""
@file     libs/employees/models/deletion_record_model.py
@module   Privacy
@description
  The deletion_records table.
  In plain words: one row per erasure: the outside id, who asked, by which door and when; never a name, photo or face data.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-003
@subtask  ST-API07-003-BE-02
"""
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class DeletionRecordModel(DbBase):
    """
    @class DeletionRecordModel
    @story US-API07-003
    @subtask ST-API07-003-BE-02
    In plain words: table deletion_records.
    @dependencies DbBase
    Class RTM: US-API07-003 | ST-API07-003-BE-02 | no contract
    """

    __tablename__ = "deletion_records"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    group_id: Mapped[str] = mapped_column(String(64), nullable=False)
    external_user_id: Mapped[str] = mapped_column(String(64), nullable=False)
    requested_by: Mapped[str] = mapped_column(String(64), nullable=False)
    channel: Mapped[str] = mapped_column(String(16), nullable=False)
    completed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
