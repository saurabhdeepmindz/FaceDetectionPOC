"""
@file     libs/accounts/models/invitation_link_model.py
@module   Session and credentials
@description
  Table invitation_links: a reset or invitation link kept as the hash of its token, with expiry, one use and cancel time.
  In plain words: the table keeps the SHA-256 of the link token, never the token; a link has a purpose, a 7-day expiry, and is used or cancelled at most once.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/models/invitation_link_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""
import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase

INVITATION = "invitation"
RESET = "reset"
MFA_RESET = "mfa_reset"
BOTH = "both"
PURPOSES = (INVITATION, RESET, MFA_RESET, BOTH)


class InvitationLinkModel(DbBase):
    """
    @class InvitationLinkModel
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    @owasp A07 AC-SEC-PLT-37
    In plain words: part of table invitation_links; no column can hold the token itself.
    @dependencies DbBase
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-07 | no contract | A07 AC-SEC-PLT-37
    """

    __tablename__ = "invitation_links"
    __table_args__ = (CheckConstraint("purpose in ('invitation', 'reset', 'mfa_reset', 'both')", name="ck_invitation_links_purpose"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("admin_users.id"), nullable=False, index=True)
    purpose: Mapped[str] = mapped_column(String(16), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    cancelled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
