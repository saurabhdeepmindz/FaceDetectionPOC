"""
@file     tests/security/helpers/memory_mfa_repository.py
@module   Session and credentials
@description
  A second-factor store kept in memory, with the rules of the database one: save resets the used step and the confirmation; a step counts once.
  In plain words: lets the second-factor tests run without a database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-07
"""
import uuid

from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.repositories.mfa_factor.contract import MfaFactorRepository


class MemoryMfaRepository(MfaFactorRepository):
    """
    @class MemoryMfaRepository
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-07
    In plain words: the in-memory stand-in of the second-factor store (tests only).
    @dependencies MfaFactorRepository
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-07 | no contract
    """

    def __init__(self) -> None:
        self.rows: dict[uuid.UUID, MfaFactorModel] = {}

    async def get(self, user_id):
        return self.rows.get(user_id)

    async def save(self, factor):
        factor.last_used_step, factor.confirmed_at = None, None
        self.rows[factor.user_id] = factor
        return factor

    async def confirm(self, user_id, now):
        row = self.rows.get(user_id)
        if row is None or row.confirmed_at is not None:
            return False
        row.confirmed_at = now
        return True

    async def mark_used(self, user_id, step):
        row = self.rows.get(user_id)
        if row is None or (row.last_used_step is not None and step <= row.last_used_step):
            return False
        row.last_used_step = step
        return True

    async def get_active(self, user_id):
        row = self.rows.get(user_id)
        return row if row is not None and row.confirmed_at is not None else None

    async def replace_factor(self, user_id, secret_encrypted):
        return await self.save(MfaFactorModel(user_id=user_id, secret_encrypted=secret_encrypted))
