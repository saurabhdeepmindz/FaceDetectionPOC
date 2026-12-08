"""
@file     libs/accounts/repositories/session/database.py
@module   Session and credentials
@description
  Database code of the session store (bound parameters only).
  In plain words: reads and writes the admin_sessions table.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/session/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import func, or_, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.repositories.session.contract import SessionRepository

M = AdminSessionModel


class SessionDatabaseRepository(SessionRepository):
    """
    @class SessionDatabaseRepository
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-02
    In plain words: the PostgreSQL version of the session store.
    @dependencies AdminSessionModel, SessionRepository
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_access_hash(self, access_hash: str) -> AdminSessionModel | None:
        return (await self._session.execute(select(M).where(M.access_hash == access_hash))).scalar_one_or_none()

    async def get_by_refresh_hash(self, refresh_hash: str) -> AdminSessionModel | None:
        stmt = select(M).where(or_(M.refresh_hash == refresh_hash, M.previous_refresh_hash == refresh_hash))
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def insert(self, session: AdminSessionModel) -> AdminSessionModel:
        self._session.add(session)
        await self._session.flush()
        return session

    async def rotate(self, session_id: uuid.UUID, access_hash: str, refresh_hash: str, access_expires_at: datetime) -> bool:
        stmt = (
            update(M)
            .where(M.id == session_id, M.revoked_at.is_(None))
            .values(
                previous_refresh_hash=M.refresh_hash,
                refresh_hash=refresh_hash,
                access_hash=access_hash,
                access_expires_at=access_expires_at,
            )
        )
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1

    async def revoke(self, session_id: uuid.UUID, now: datetime) -> None:
        stmt = update(M).where(M.id == session_id).values(revoked_at=func.coalesce(M.revoked_at, now))
        await self._session.execute(stmt)

    async def touch(self, session_id: uuid.UUID, now: datetime, idle_expires_at: datetime) -> None:
        stmt = update(M).where(M.id == session_id, M.revoked_at.is_(None))
        await self._session.execute(stmt.values(last_seen_at=now, idle_expires_at=idle_expires_at))
