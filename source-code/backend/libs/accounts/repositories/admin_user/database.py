"""
@file     libs/accounts/repositories/admin_user/database.py
@module   Access control
@description
  AdminUserDatabaseRepository: the PostgreSQL version.
  In plain words: short statements with bound values; a user name with quotes stays plain text.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/admin_user/database.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-08
@contract C-LGN01-01
"""
import uuid
from datetime import datetime

from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.enums.admin_role_enum import AccountState
from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.repositories.admin_user.contract import AdminUserRepository
from libs.common import ConflictException

M = AdminUserModel


class AdminUserDatabaseRepository(AdminUserRepository):
    """
    @class AdminUserDatabaseRepository
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-08
    @contract C-LGN01-01
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: the PostgreSQL version of the sign-in account store.
    @dependencies AdminUserModel, AdminUserRepository
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-08 | C-LGN01-01 | A03 AC-SEC-LGN-01-13
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_username(self, username: str) -> AdminUserModel | None:
        stmt = select(M).where(func.lower(M.username) == username.strip().lower(), M.status != "removed")
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def get_by_id(self, user_id: uuid.UUID) -> AdminUserModel | None:
        return (await self._session.execute(select(M).where(M.id == user_id, M.status != "removed"))).scalar_one_or_none()

    async def get_first_for_tenant(self, tenant_id: uuid.UUID, role_code: str) -> AdminUserModel | None:
        stmt = select(M).where(M.tenant_id == tenant_id, M.role_code == role_code).order_by(M.created_at, M.id).limit(1)
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def create(self, user: AdminUserModel) -> AdminUserModel:
        if await self.get_by_username(user.username) is not None:
            raise ConflictException("user name already exists")
        user.id = user.id or uuid.uuid4()
        self._session.add(user)
        await self._session.flush()
        return user

    async def bump_failed_attempts(self, user_id: uuid.UUID) -> int:
        stmt = update(M).where(M.id == user_id).values(failed_count=M.failed_count + 1).returning(M.failed_count)
        return int((await self._session.execute(stmt)).scalar_one_or_none() or 0)

    async def set_locked(self, user_id: uuid.UUID, now: datetime) -> None:
        await self._session.execute(update(M).where(M.id == user_id).values(status=AccountState.LOCKED.value, locked_at=now))

    async def clear_attempts(self, user_id: uuid.UUID) -> None:
        await self._session.execute(update(M).where(M.id == user_id).values(status=AccountState.ACTIVE.value, failed_count=0, locked_at=None))
