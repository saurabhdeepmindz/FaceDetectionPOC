"""
@file     libs/tenants/models/tenant_limits_model.py
@module   Tenant administration
@description
  TenantLimitsModel.
  In plain words: the starting limits of one tenant; the table comes with the tenant migration (a later card).
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/models/tenant_limits_model.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-04
@contract C-PLT01-02
"""
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class TenantLimitsModel(DbBase):
    """
    @class TenantLimitsModel
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-04
    @contract C-PLT01-02
    In plain words: one row a tenant: requests a minute for each key and checks a month. EPIC-PLT-02 adds the version column.
    @dependencies DbBase
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-04 | C-PLT01-02
    """

    __tablename__ = "tenant_limits"

    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), primary_key=True)
    requests_per_minute: Mapped[int] = mapped_column(Integer, nullable=False)
    monthly_allowance: Mapped[int] = mapped_column(Integer, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
