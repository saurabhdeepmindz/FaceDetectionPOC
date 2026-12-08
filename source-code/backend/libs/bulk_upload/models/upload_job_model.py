"""
@file     libs/bulk_upload/models/upload_job_model.py
@module   Bulk upload
@description
  The three tables: upload_jobs, upload_job_rows (the report) and upload_job_photos (a sealed photo until its row is processed).
  In plain words: a photo is kept only as sealed text and only until its row is done; a row holds the id, name, group and the result with a reason code and hint, never a photo.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-01
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import uuid
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class UploadJobModel(DbBase):
    """
    @class UploadJobModel
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-01
    In plain words: table upload_jobs; the counts are written by the worker after each row.
    @dependencies DbBase
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-01 | C-TEN03-03
    """

    __tablename__ = "upload_jobs"
    __table_args__ = (CheckConstraint("state in ('queued', 'running', 'done', 'failed')", name="ck_upload_jobs_state"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    created_by: Mapped[str] = mapped_column(String(64), nullable=False)
    state: Mapped[str] = mapped_column(String(16), nullable=False, default="queued", server_default="queued")
    total: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    processed: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    accepted: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    refused: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class UploadJobRowModel(DbBase):
    """
    @class UploadJobRowModel
    @story US-TEN03-004
    @subtask ST-TEN03-003-BE-01
    In plain words: table upload_job_rows; one row of the report.
    @dependencies DbBase
    Class RTM: US-TEN03-004 | ST-TEN03-003-BE-01 | C-TEN03-04
    """

    __tablename__ = "upload_job_rows"
    __table_args__ = (
        CheckConstraint("result in ('pending', 'accepted', 'refused')", name="ck_upload_job_rows_result"),
        UniqueConstraint("job_id", "row_no", name="uq_upload_job_rows_row"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    job_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("upload_jobs.id"), nullable=False, index=True)
    row_no: Mapped[int] = mapped_column(Integer, nullable=False)
    employee_id: Mapped[str] = mapped_column(String(64), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    group_id: Mapped[str] = mapped_column(String(64), nullable=False)
    result: Mapped[str] = mapped_column(String(16), nullable=False, default="pending", server_default="pending")
    reason_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    hint: Mapped[str | None] = mapped_column(String(200), nullable=True)


class UploadJobPhotoModel(DbBase):
    """
    @class UploadJobPhotoModel
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-01
    @owasp A02 AC-SEC-TEN-10-02
    In plain words: table upload_job_photos; the photo sealed with the secret cipher (context: job id and row number); deleted when its row is processed.
    @dependencies DbBase
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-01 | C-TEN03-03 | A02 AC-SEC-TEN-10-02
    """

    __tablename__ = "upload_job_photos"
    __table_args__ = (UniqueConstraint("job_id", "row_no", name="uq_upload_job_photos_row"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    job_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("upload_jobs.id"), nullable=False)
    row_no: Mapped[int] = mapped_column(Integer, nullable=False)
    sealed: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
