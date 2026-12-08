"""
@file     libs/accounts/repositories/mfa_factor/database.py
@module   Session and credentials
@description
  PostgreSQL version of the second-factor store.
  In plain words: reads and writes the mfa_factors table; the one-use check is one atomic UPDATE.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/mfa_factor/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import or_, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.repositories.mfa_factor.contract import MfaFactorRepository

M = MfaFactorModel


class MfaFactorDatabaseRepository(MfaFactorRepository):
    """
    @class MfaFactorDatabaseRepository
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-02
    In plain words: the PostgreSQL version of the second-factor store.
    @dependencies MfaFactorModel, MfaFactorRepository
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get(self, user_id: uuid.UUID) -> MfaFactorModel | None:
        return (await self._session.execute(select(M).where(M.user_id == user_id))).scalar_one_or_none()

    async def save(self, factor: MfaFactorModel) -> MfaFactorModel:
        existing = await self.get(factor.user_id)
        if existing is None:
            self._session.add(factor)
            await self._session.flush()
            return factor
        existing.secret_encrypted = factor.secret_encrypted
        existing.last_used_step = None
        existing.confirmed_at = None
        await self._session.flush()
        return existing

    async def confirm(self, user_id: uuid.UUID, now: datetime) -> bool:
        stmt = update(M).where(M.user_id == user_id, M.confirmed_at.is_(None)).values(confirmed_at=now)
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1

    async def mark_used(self, user_id: uuid.UUID, step: int) -> bool:
        stmt = (
            update(M)
            .where(M.user_id == user_id, or_(M.last_used_step.is_(None), M.last_used_step < step))
            .values(last_used_step=step)
        )
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1

    async def get_active(self, user_id: uuid.UUID) -> MfaFactorModel | None:
        stmt = select(M).where(M.user_id == user_id, M.confirmed_at.is_not(None))
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def replace_factor(self, user_id: uuid.UUID, secret_encrypted: str) -> MfaFactorModel:
        return await self.save(MfaFactorModel(user_id=user_id, secret_encrypted=secret_encrypted))
