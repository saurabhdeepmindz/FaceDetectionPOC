"""
@file     libs/accounts/repositories/user/database.py
@module   Session and credentials
@description
  Database code of the administrator account store (bound parameters only).
  In plain words: reads and writes the admin_users table.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/user/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import and_, case, delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.models.invitation_link_model import InvitationLinkModel
from libs.accounts.repositories.user.contract import UserRepository

M = AdminUserModel
REMOVED = "removed"  # a removed account is kept for the audit trail and is invisible to every read here
SUPER_ADMIN = "10001"
TENANT_ADMIN = "20001"


class UserDatabaseRepository(UserRepository):
    """
    @class UserDatabaseRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-02
    In plain words: the PostgreSQL version of the account store.
    @dependencies AdminUserModel, UserRepository
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_username(self, username: str) -> AdminUserModel | None:
        stmt = select(M).where(func.lower(M.username) == username.strip().lower(), M.status != REMOVED)
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def list_scope(self, role_codes: list[str], tenant_id: uuid.UUID | None, limit: int) -> list[AdminUserModel]:
        stmt = select(M).where(M.role_code.in_(role_codes), M.status != REMOVED)
        if tenant_id is not None:
            stmt = stmt.where(M.tenant_id == tenant_id)
        return list((await self._session.execute(stmt.order_by(M.created_at, M.username).limit(limit))).scalars())

    async def get(self, user_id: uuid.UUID) -> AdminUserModel | None:
        return (await self._session.execute(select(M).where(M.id == user_id, M.status != REMOVED))).scalar_one_or_none()

    async def count_other_active_super_admins(self, user_id: uuid.UUID) -> int:
        # every Super Administrator row is locked in id order (the target too), so two removals at the same time take turns and cannot both pass
        stmt = select(M.id, M.status, M.locked_at).where(M.role_code == SUPER_ADMIN).order_by(M.id).with_for_update()
        rows = (await self._session.execute(stmt)).all()
        return sum(1 for row in rows if row.id != user_id and row.status == "active" and row.locked_at is None)

    async def count_other_active_tenant_admins(self, tenant_id: uuid.UUID, user_id: uuid.UUID) -> int:
        # the tenant's Administrator rows are locked in id order, so two removals at the same time take turns
        stmt = select(M.id, M.status, M.locked_at).where(M.role_code == TENANT_ADMIN, M.tenant_id == tenant_id).order_by(M.id).with_for_update()
        rows = (await self._session.execute(stmt)).all()
        return sum(1 for row in rows if row.id != user_id and row.status == "active" and row.locked_at is None)

    async def save_failure(self, user_id: uuid.UUID, now: datetime, lock_after: int) -> AdminUserModel | None:
        count = M.failed_count + 1
        lock = case((and_(M.locked_at.is_(None), count >= lock_after), now), else_=M.locked_at)
        stmt = update(M).where(M.id == user_id).values(failed_count=count, locked_at=lock).returning(M)
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def reset_failures(self, user_id: uuid.UUID) -> None:
        await self._session.execute(update(M).where(M.id == user_id).values(failed_count=0, locked_at=None))

    async def delete_invited(self, user_id: uuid.UUID) -> bool:
        # the account only goes while it is still invited; its links go with it (they point at it)
        still = (await self._session.execute(select(M.id).where(M.id == user_id, M.status == "invited"))).scalar_one_or_none()
        if still is None:
            return False
        await self._session.execute(delete(InvitationLinkModel).where(InvitationLinkModel.user_id == user_id))
        result: Any = await self._session.execute(delete(M).where(M.id == user_id, M.status == "invited"))
        return int(result.rowcount or 0) == 1

    async def set_status(self, user_id: uuid.UUID, status: str) -> None:
        await self._session.execute(update(M).where(M.id == user_id).values(status=status))

    async def set_role(self, user_id: uuid.UUID, role_code: str) -> None:
        await self._session.execute(update(M).where(M.id == user_id).values(role_code=role_code))

    async def set_password(self, user_id: uuid.UUID, password_hash: str, now: datetime) -> None:
        # Setting the password accepts an invitation: an invited account becomes active, any other state stays as it is.
        accepted = case((M.status == "invited", "active"), else_=M.status)
        stmt = update(M).where(M.id == user_id).values(password_hash=password_hash, password_changed_at=now, status=accepted)
        await self._session.execute(stmt)
