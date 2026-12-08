"""
@file     libs/accounts/repositories/admin_session/database.py
@module   Access control
@description
  AdminSessionDatabaseRepository: the PostgreSQL version.
  In plain words: short statements with bound values; the shared reads and writes reuse the session store of EPIC-SEC-01.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/admin_session/database.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-09
@contract C-LGN01-02, C-LGN01-04
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.repositories.admin_session.contract import AdminSessionRepository
from libs.accounts.repositories.session.database import SessionDatabaseRepository

M = AdminSessionModel


class AdminSessionDatabaseRepository(AdminSessionRepository):
    """
    @class AdminSessionDatabaseRepository
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-09
    @contract C-LGN01-02, C-LGN01-04
    @owasp A07 AC-SEC-LGN-01-06
    In plain words: the PostgreSQL version of the sign-in session store.
    @dependencies AdminSessionModel, SessionDatabaseRepository
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-09 | C-LGN01-02, C-LGN01-04 | A07 AC-SEC-LGN-01-06
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._shared = SessionDatabaseRepository(session)

    async def create(self, session: AdminSessionModel) -> AdminSessionModel:
        return await self._shared.insert(session)

    async def end_all_for_user(self, user_id: uuid.UUID, now: datetime) -> int:
        stmt = update(M).where(M.user_id == user_id, M.revoked_at.is_(None)).values(revoked_at=now)
        result: Any = await self._session.execute(stmt)
        return int(result.rowcount or 0)

    async def end_all_for_tenant(self, tenant_id: uuid.UUID, now: datetime) -> int:
        people = select(AdminUserModel.id).where(AdminUserModel.tenant_id == tenant_id)
        stmt = update(M).where(M.user_id.in_(people), M.revoked_at.is_(None)).values(revoked_at=now)
        result: Any = await self._session.execute(stmt)
        return int(result.rowcount or 0)

    async def find_by_refresh_hash(self, refresh_hash: str) -> AdminSessionModel | None:
        return await self._shared.get_by_refresh_hash(refresh_hash)

    async def rotate_refresh(self, session_id: uuid.UUID, access_hash: str, refresh_hash: str, access_expires_at: datetime) -> bool:
        return await self._shared.rotate(session_id, access_hash, refresh_hash, access_expires_at)

    async def mark_ended(self, session_id: uuid.UUID, now: datetime) -> None:
        await self._shared.revoke(session_id, now)

    async def touch_last_action(self, session_id: uuid.UUID, now: datetime, idle_expires_at: datetime) -> None:
        await self._shared.touch(session_id, now, idle_expires_at)
