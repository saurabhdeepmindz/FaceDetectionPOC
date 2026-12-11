"""
@file     libs/policy/models/group_gate_limit_model.py
@module   Match policy
@description
  Table group_gate_limits: the gate limits one group has set for itself.
  In plain words: one row for each tenant and group; the limits are kept as a small JSON text; a group with no row uses the tenant's values and then the platform standard.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-003-BE-10
@contract C-API04-03, C-API04-04
@owasp    A01 A03 A04 A09
"""
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, UniqueConstraint, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class GroupGateLimitModel(DbBase):
    """
    @class GroupGateLimitModel
    @story US-API04-003
    @subtask ST-API04-003-BE-10
    In plain words: table group_gate_limits.
    @dependencies DbBase
    Class RTM: US-API04-003 | ST-API04-003-BE-10 | C-API04-03
    """

    __tablename__ = "group_gate_limits"
    __table_args__ = (UniqueConstraint("tenant_id", "group_id", name="uq_group_gate_limits_group"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    group_id: Mapped[str] = mapped_column(String(64), nullable=False)
    limits: Mapped[str] = mapped_column(Text, nullable=False)
    updated_by: Mapped[str] = mapped_column(String(64), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
