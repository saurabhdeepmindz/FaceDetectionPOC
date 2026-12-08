"""
@file     libs/accounts/models/admin_session_model.py
@module   Session and credentials
@description
  Table admin_sessions: server-side session; token hashes only.
  In plain words: one row per sign-in; the values given to the browser are never stored, only their SHA-256 hashes.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/models/admin_session_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-02
"""
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class AdminSessionModel(DbBase):
    """
    @class AdminSessionModel
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-02
    In plain words: part of table admin_sessions (token hashes only).
    @dependencies DbBase
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-02 | no contract
    """

    __tablename__ = "admin_sessions"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("admin_users.id"), nullable=False, index=True)
    access_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    refresh_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    previous_refresh_hash: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    idle_expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    access_expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    refresh_expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
