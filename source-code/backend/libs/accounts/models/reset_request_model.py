"""
@file     libs/accounts/models/reset_request_model.py
@module   Accounts
@description
  The reset_requests table: one row for each ask for a reset.
  In plain words: a request holds who asked (the account), what is reset, its state, when it was made and, once decided, by whom; it holds no link and no address.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-05
@contract C-LGN01-10
@owasp   A01 AC-SEC-LGN-01-10
"""
import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class ResetRequestModel(DbBase):
    """
    @class ResetRequestModel
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-05
    @contract C-LGN01-10
    In plain words: part of table reset_requests (name suggested in the LLD).
    @dependencies DbBase
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-05 | C-LGN01-10
    """

    __tablename__ = "reset_requests"
    __table_args__ = (
        CheckConstraint("kind in ('password', 'second_factor', 'both')", name="ck_reset_requests_kind"),
        CheckConstraint("state in ('pending', 'approved', 'replaced', 'expired')", name="ck_reset_requests_state"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("admin_users.id"), nullable=False, index=True)
    kind: Mapped[str] = mapped_column(String(16), nullable=False)
    state: Mapped[str] = mapped_column(String(16), nullable=False, default="pending", server_default="pending")
    requested_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    decided_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    approver_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("admin_users.id"), nullable=True)
