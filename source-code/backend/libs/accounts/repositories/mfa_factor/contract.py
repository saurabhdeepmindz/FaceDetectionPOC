"""
@file     libs/accounts/repositories/mfa_factor/contract.py
@module   Session and credentials
@description
  Contract of the second-factor store.
  In plain words: what the MFA service may ask of the mfa_factors table.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/mfa_factor/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.mfa_factor_model import MfaFactorModel


class MfaFactorRepository(ABC):
    """
    @class MfaFactorRepository
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-02
    In plain words: the contract of the mfa_factors table; the seed is only ever the encrypted text.
    @dependencies MfaFactorModel
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-02 | no contract
    """

    @abstractmethod
    async def get(self, user_id: uuid.UUID) -> MfaFactorModel | None:
        """The factor of a user, or None."""

    @abstractmethod
    async def save(self, factor: MfaFactorModel) -> MfaFactorModel:
        """Store a new factor, or replace the seed of the existing one (enrolment again): the used step and the confirmation are reset."""

    @abstractmethod
    async def confirm(self, user_id: uuid.UUID, now: datetime) -> bool:
        """Mark the factor confirmed (the first correct code); False when there is none or it is confirmed already."""

    @abstractmethod
    async def mark_used(self, user_id: uuid.UUID, step: int) -> bool:
        """Record that a code of this time step was used. True only when the step is newer than the last used one, so a code works once."""

    @abstractmethod
    async def get_active(self, user_id: uuid.UUID) -> MfaFactorModel | None:
        """The factor of a user only when it has been confirmed (a first code was accepted); None for none or an unconfirmed one (US-LGN01-002)."""

    @abstractmethod
    async def replace_factor(self, user_id: uuid.UUID, secret_encrypted: str) -> MfaFactorModel:
        """Put a new encrypted seed in place of the old one: the used step and the confirmation are reset, so the person registers again (US-LGN01-002, reset of the app)."""
