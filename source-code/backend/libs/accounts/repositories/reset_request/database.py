"""
@file     libs/accounts/repositories/reset_request/database.py
@module   Accounts
@description
  The PostgreSQL version of the reset request store.
  In plain words: one statement each; approving is a single conditional update, so a double click approves once.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-04
@contract C-LGN01-10
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.models.reset_request_model import ResetRequestModel
from libs.accounts.repositories.reset_request.contract import ResetRequestRepository

M = ResetRequestModel


class ResetRequestDatabaseRepository(ResetRequestRepository):
    """
    @class ResetRequestDatabaseRepository
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-04
    @contract C-LGN01-10
    In plain words: the PostgreSQL version of the reset request store.
    @dependencies ResetRequestModel, ResetRequestRepository
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-04 | C-LGN01-10
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, request: ResetRequestModel) -> ResetRequestModel:
        self._session.add(request)
        await self._session.flush()
        return request

    async def get(self, request_id: uuid.UUID) -> ResetRequestModel | None:
        return (await self._session.execute(select(M).where(M.id == request_id))).scalar_one_or_none()

    async def list_pending(self, not_before: datetime, limit: int) -> list[ResetRequestModel]:
        stmt = select(M).where(M.state == "pending", M.requested_at >= not_before).order_by(M.requested_at.desc(), M.id).limit(limit)
        return list((await self._session.execute(stmt)).scalars().all())

    async def replace_open_for_user(self, user_id: uuid.UUID, now: datetime) -> int:
        stmt = update(M).where(M.user_id == user_id, M.state == "pending").values(state="replaced", decided_at=now).returning(M.id)
        result: Any = await self._session.execute(stmt)
        return len(result.scalars().all())

    async def mark_approved(self, request_id: uuid.UUID, approver_id: uuid.UUID, now: datetime, not_before: datetime) -> bool:
        stmt = (update(M).where(M.id == request_id, M.state == "pending", M.requested_at >= not_before)
                .values(state="approved", decided_at=now, approver_id=approver_id).returning(M.id))
        result: Any = await self._session.execute(stmt)
        return result.scalar_one_or_none() is not None
