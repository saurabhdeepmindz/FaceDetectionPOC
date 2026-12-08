"""
@file     libs/accounts/models/password_history_model.py
@module   Session and credentials
@description
  Table password_history: the last password hashes of each user (keep 5); hashes only.
  In plain words: a new password is checked against the last five hashes so it is not used again.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/models/password_history_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-06
"""
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Index, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase

KEEP = 5


class PasswordHistoryModel(DbBase):
    """
    @class PasswordHistoryModel
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-06
    In plain words: part of table password_history; no column can hold a password.
    @dependencies DbBase
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-06 | no contract
    """

    __tablename__ = "password_history"
    __table_args__ = (Index("ix_password_history_user_created", "user_id", "created_at"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("admin_users.id"), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
