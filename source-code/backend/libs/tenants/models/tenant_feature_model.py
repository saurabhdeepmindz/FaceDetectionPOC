"""
@file     libs/tenants/models/tenant_feature_model.py
@module   Tenant limits
@description
  TenantFeatureModel.
  In plain words: one row for each tenant and capability: on or off.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-007
@subtask  ST-PLT02-007-BE-02
"""
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class TenantFeatureModel(DbBase):
    """
    @class TenantFeatureModel
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-02
    In plain words: a capability of one tenant, on or off. A capability with no row is off.
    @dependencies DbBase
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-02 | no contract
    """

    __tablename__ = "tenant_features"

    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), primary_key=True)
    feature: Mapped[str] = mapped_column(String(40), primary_key=True)
    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
