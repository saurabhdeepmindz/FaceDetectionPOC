"""
@file     libs/accounts/models/mfa_factor_model.py
@module   Session and credentials
@description
  Table mfa_factors: the second-factor seed of a user, stored encrypted, with the last time step used.
  In plain words: the authenticator seed is kept only as ciphertext; a code can be used once per time step.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/models/mfa_factor_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-02
@owasp   A07 AC-SEC-PLT-42
"""
import uuid
from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from libs.common import DbBase


class MfaFactorModel(DbBase):
    """
    @class MfaFactorModel
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-02
    @owasp A07 AC-SEC-PLT-42
    In plain words: part of table mfa_factors; one factor per user, the seed only as ciphertext.
    @dependencies DbBase
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-02 | no contract | A07 AC-SEC-PLT-42
    """

    __tablename__ = "mfa_factors"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("admin_users.id"), unique=True, nullable=False)
    secret_encrypted: Mapped[str] = mapped_column(String(512), nullable=False)
    last_used_step: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
