"""
@file     libs/accounts/repositories/password_history/database.py
@module   Session and credentials
@description
  PostgreSQL version of the password history store.
  In plain words: reads and writes the password_history table with bound values.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/password_history/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-06
"""
import uuid

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.password_history_model import KEEP, PasswordHistoryModel
from libs.accounts.repositories.password_history.contract import PasswordHistoryRepository

M = PasswordHistoryModel


class PasswordHistoryDatabaseRepository(PasswordHistoryRepository):
    """
    @class PasswordHistoryDatabaseRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-06
    In plain words: the PostgreSQL version of the password history store.
    @dependencies PasswordHistoryModel, PasswordHistoryRepository
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-06 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def last_hashes(self, user_id: uuid.UUID, count: int = KEEP) -> list[str]:
        stmt = select(M.password_hash).where(M.user_id == user_id).order_by(M.created_at.desc(), M.id.desc()).limit(max(0, int(count)))
        return list((await self._session.execute(stmt)).scalars().all())

    async def add(self, user_id: uuid.UUID, password_hash: str) -> None:
        self._session.add(M(user_id=user_id, password_hash=password_hash))
        await self._session.flush()
        newest = select(M.id).where(M.user_id == user_id).order_by(M.created_at.desc(), M.id.desc()).limit(KEEP)
        await self._session.execute(delete(M).where(M.user_id == user_id, M.id.not_in(newest)))
