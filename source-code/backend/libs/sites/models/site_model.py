"""
@file     libs/sites/models/site_model.py
@module   Sites and groups
@description
  Table sites: one entry of a tenant (a site or a group, one flat kind).
  In plain words: the identifier that terminals send never changes; the name does; the name key makes two names that differ only by case or spaces the same; an entry is deactivated, never deleted.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002
@subtask  ST-TEN04-001-BE-01
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, UniqueConstraint, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase

ACTIVE = "active"
DEACTIVATED = "deactivated"


class SiteModel(DbBase):
    """
    @class SiteModel
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-01
    In plain words: table sites; `site_id` is the group identifier terminals send (made by the server, never changed); `name_key` is the name in lower case without spaces.
    @dependencies DbBase
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-01 | C-TEN04-01
    """

    __tablename__ = "sites"
    __table_args__ = (
        CheckConstraint("state in ('active', 'deactivated')", name="ck_sites_state"),
        UniqueConstraint("tenant_id", "site_id", name="uq_sites_site_id"),
        UniqueConstraint("tenant_id", "name_key", name="uq_sites_name_key"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    site_id: Mapped[str] = mapped_column(String(64), nullable=False)
    name: Mapped[str] = mapped_column(String(60), nullable=False)
    name_key: Mapped[str] = mapped_column(String(60), nullable=False)
    state: Mapped[str] = mapped_column(String(16), nullable=False, default=ACTIVE, server_default=ACTIVE)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())
