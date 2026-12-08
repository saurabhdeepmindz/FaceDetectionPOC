"""
@file     libs/accounts/repositories/invitation_link/database.py
@module   Session and credentials
@description
  PostgreSQL version of the invitation_links store; `mark_used` is one conditional UPDATE so a link works once.
  In plain words: the database code of the link store; every value is a bound parameter.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/invitation_link/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.invitation_link_model import InvitationLinkModel
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository

M = InvitationLinkModel


class InvitationLinkDatabaseRepository(InvitationLinkRepository):
    """
    @class InvitationLinkDatabaseRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    In plain words: the PostgreSQL version of the link store.
    @dependencies InvitationLinkModel, InvitationLinkRepository
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-07 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, link: InvitationLinkModel) -> InvitationLinkModel:
        self._session.add(link)
        await self._session.flush()
        return link

    async def get_by_hash(self, token_hash: str) -> InvitationLinkModel | None:
        return (await self._session.execute(select(M).where(M.token_hash == token_hash))).scalar_one_or_none()

    async def cancel_open(self, user_id: uuid.UUID, now: datetime) -> int:
        stmt = update(M).where(M.user_id == user_id, M.used_at.is_(None), M.cancelled_at.is_(None)).values(cancelled_at=now)
        result: Any = await self._session.execute(stmt)
        return int(result.rowcount or 0)

    async def mark_used(self, link_id: uuid.UUID, now: datetime) -> bool:
        stmt = (
            update(M)
            .where(M.id == link_id, M.used_at.is_(None), M.cancelled_at.is_(None), M.expires_at > now)
            .values(used_at=now)
        )
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1
