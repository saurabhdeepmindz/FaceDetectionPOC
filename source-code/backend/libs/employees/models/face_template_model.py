"""
@file     libs/employees/models/face_template_model.py
@module   Device API: enrolment
@description
  The face_templates table: the vector, never the photo.
  In plain words: one row per saved face of a person; at most one row is current; no column can hold a picture.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/models/face_template_model.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-07
"""
import uuid
from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import Boolean, DateTime, ForeignKey, Index, Integer, String, Uuid, func, text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON

from libs.common import DbBase

DIMENSIONS = 512


class FaceTemplateModel(DbBase):
    """
    @class FaceTemplateModel
    @story US-API01-004
    @subtask ST-API01-004-BE-07
    In plain words: table face_templates; `version` counts the faces of one person, `is_current` marks the one in use.
    @dependencies DbBase
    Class RTM: US-API01-004 | ST-API01-004-BE-07 | no contract
    """

    __tablename__ = "face_templates"
    __table_args__ = (Index("uq_face_templates_one_current", "employee_id", unique=True,
                            postgresql_where=text("is_current"), sqlite_where=text("is_current")),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("tenants.id"), nullable=False, index=True)
    employee_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("employees.id", ondelete="CASCADE"), nullable=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    embedding = mapped_column(Vector(DIMENSIONS).with_variant(JSON(), "sqlite"), nullable=False)
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    quality: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    is_current: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default="true")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
