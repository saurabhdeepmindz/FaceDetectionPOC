"""
@file     libs/accounts/repositories/reset_request/fakes.py
@module   Accounts
@description
  An in-memory reset request store for tests.
  In plain words: the same rules as the database version, kept in a dict (tests only).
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

from libs.accounts.models.reset_request_model import ResetRequestModel
from libs.accounts.repositories.reset_request.contract import ResetRequestRepository


class MemoryResetRequests(ResetRequestRepository):
    """
    @class MemoryResetRequests
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-04
    @contract C-LGN01-10
    In plain words: the in-memory reset request store (tests only).
    @dependencies ResetRequestRepository
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-04 | C-LGN01-10
    """

    def __init__(self) -> None:
        self.rows: dict[uuid.UUID, ResetRequestModel] = {}

    async def add(self, request: ResetRequestModel) -> ResetRequestModel:
        request.id = request.id or uuid.uuid4()
        request.state = request.state or "pending"
        self.rows[request.id] = request
        return request

    async def get(self, request_id: uuid.UUID) -> ResetRequestModel | None:
        return self.rows.get(request_id)

    async def list_pending(self, not_before: datetime, limit: int) -> list[ResetRequestModel]:
        hit = [r for r in self.rows.values() if r.state == "pending" and r.requested_at >= not_before]
        return sorted(hit, key=lambda r: r.requested_at, reverse=True)[:limit]

    async def replace_open_for_user(self, user_id: uuid.UUID, now: datetime) -> int:
        hit = [r for r in self.rows.values() if r.user_id == user_id and r.state == "pending"]
        for row in hit:
            row.state, row.decided_at = "replaced", now
        return len(hit)

    async def mark_approved(self, request_id: uuid.UUID, approver_id: uuid.UUID, now: datetime, not_before: datetime) -> bool:
        row = self.rows.get(request_id)
        if row is None or row.state != "pending" or row.requested_at < not_before:
            return False
        row.state, row.decided_at, row.approver_id = "approved", now, approver_id
        return True
