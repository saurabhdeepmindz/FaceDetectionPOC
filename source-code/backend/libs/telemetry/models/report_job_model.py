"""
@file     libs/telemetry/models/report_job_model.py
@module   Reports
@description
  The tables of the report jobs and report schedules.
  In plain words: report_jobs holds one asked-for report (state, period, the finished CSV text until it expires); report_schedules holds a repeating request. Both carry the tenant and are kept apart by row-level security.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-01
@owasp    A01 A03 A04 A09
"""
import uuid
from datetime import date, datetime

from sqlalchemy import Boolean, CheckConstraint, Date, DateTime, ForeignKey, Integer, String, Text, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class ReportJobModel(DbBase):
    """
    @class ReportJobModel
    @story US-API06-013
    @subtask ST-API06-013-BE-01
    In plain words: table report_jobs; `content` is the finished CSV and is emptied when the job expires.
    @dependencies DbBase
    Class RTM: US-API06-013 | ST-API06-013-BE-01 | C-API06-02
    """

    __tablename__ = "report_jobs"
    __table_args__ = (CheckConstraint("state in ('queued', 'running', 'done', 'failed', 'expired')", name="ck_report_jobs_state"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    requested_by: Mapped[str] = mapped_column(String(64), nullable=False)
    kind: Mapped[str] = mapped_column(String(32), nullable=False)
    first_day: Mapped[date] = mapped_column(Date, nullable=False)
    last_day: Mapped[date] = mapped_column(Date, nullable=False)
    gate: Mapped[str | None] = mapped_column(String(100), nullable=True)
    state: Mapped[str] = mapped_column(String(16), nullable=False, default="queued", server_default="queued")
    schedule_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    row_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    file_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    content: Mapped[str | None] = mapped_column(Text, nullable=True)
    failure: Mapped[str | None] = mapped_column(String(64), nullable=True)


class ReportScheduleModel(DbBase):
    """
    @class ReportScheduleModel
    @story US-API06-013
    @subtask ST-API06-013-BE-01
    In plain words: table report_schedules; a daily, weekly or monthly request for the last `days` days; `next_run_at` is when the worker makes the next job.
    @dependencies DbBase
    Class RTM: US-API06-013 | ST-API06-013-BE-01 | C-API06-03
    """

    __tablename__ = "report_schedules"
    __table_args__ = (CheckConstraint("every in ('daily', 'weekly', 'monthly')", name="ck_report_schedules_every"), CheckConstraint("days between 1 and 31", name="ck_report_schedules_days"))

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    created_by: Mapped[str] = mapped_column(String(64), nullable=False)
    kind: Mapped[str] = mapped_column(String(32), nullable=False)
    gate: Mapped[str | None] = mapped_column(String(100), nullable=True)
    every: Mapped[str] = mapped_column(String(8), nullable=False)
    days: Mapped[int] = mapped_column(Integer, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default="true")
    next_run_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    last_job_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
