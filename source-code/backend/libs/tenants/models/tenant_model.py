"""
@file     libs/tenants/models/tenant_model.py
@module   Tenant administration
@description
  TenantModel.
  In plain words: the tenant row as the list and the create call use it; the columns added by this epic are nullable until its migration (a later card) makes them final.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/models/tenant_model.py
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-08
@contract C-PLT01-01
"""
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, Sequence, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class TenantModel(DbBase):
    """
    @class TenantModel
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-08
    @contract C-PLT01-01
    In plain words: one customer company. The id is non-guessable; `display_no` (TEN-nnn) is for people; `short_code` is unique without letter case
    (the unique index comes with the migration card).
    @dependencies DbBase
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-08 | C-PLT01-01
    """

    __tablename__ = "tenants"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="active", server_default="active")
    sandbox: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="false")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    short_code: Mapped[str | None] = mapped_column(String(40), nullable=True)
    display_no: Mapped[int | None] = mapped_column(Integer, Sequence("tenant_display_no_seq"), nullable=True)  # a PostgreSQL sequence gives the next number; other databases leave it empty
    delivery_type: Mapped[str | None] = mapped_column(String(20), nullable=True)
    region: Mapped[str | None] = mapped_column(String(40), nullable=True)
    primary_contact: Mapped[str | None] = mapped_column(String(200), nullable=True)
    offboarded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    usage_retain_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    keep_months: Mapped[int] = mapped_column(Integer, nullable=False, default=12, server_default="12")  # months the usage records are kept after offboarding (set per tenant)
    purged_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)  # set when the records were deleted after the keep period (R99)
