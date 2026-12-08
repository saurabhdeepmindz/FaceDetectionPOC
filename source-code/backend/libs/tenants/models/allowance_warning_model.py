"""
@file     libs/tenants/models/allowance_warning_model.py
@module   Tenant limits
@description
  AllowanceWarningModel.
  In plain words: one row for each tenant and month once the 80 per cent warning has been raised.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-01
"""
import uuid
from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class AllowanceWarningModel(DbBase):
    """
    @class AllowanceWarningModel
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-01
    In plain words: the warning flag of one tenant for one month; the key on both columns means one warning a month.
    @dependencies DbBase
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-01 | no contract
    """

    __tablename__ = "allowance_warnings"

    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), primary_key=True)
    month: Mapped[date] = mapped_column(Date, primary_key=True)
    raised_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
