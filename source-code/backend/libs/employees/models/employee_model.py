"""
@file     libs/employees/models/employee_model.py
@module   Device API: enrolment
@description
  The employees table.
  In plain words: one row per person of a tenant and group; the person is found by the outside id the customer uses.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/models/employee_model.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-01
"""
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String, UniqueConstraint, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON

from libs.common import DbBase


class EmployeeModel(DbBase):
    """
    @class EmployeeModel
    @story US-API01-005
    @subtask ST-API01-005-BE-01
    In plain words: table employees; the outside id is unique inside a tenant and group.
    @dependencies DbBase
    Class RTM: US-API01-005 | ST-API01-005-BE-01 | no contract
    """

    __tablename__ = "employees"
    __table_args__ = (UniqueConstraint("tenant_id", "group_id", "external_user_id", name="uq_employees_outside_id"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    group_id: Mapped[str] = mapped_column(String(64), nullable=False)
    external_user_id: Mapped[str] = mapped_column(String(64), nullable=False)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    attributes: Mapped[dict] = mapped_column("metadata", JSON, nullable=False, default=dict)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default="true")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())
