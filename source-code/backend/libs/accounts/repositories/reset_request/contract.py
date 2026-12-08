"""
@file     libs/accounts/repositories/reset_request/contract.py
@module   Accounts
@description
  The contract of the reset request store.
  In plain words: four calls: add, get, replace the open ones of a person, and mark one approved in one step.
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
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.reset_request_model import ResetRequestModel


class ResetRequestRepository(ABC):
    """
    @class ResetRequestRepository
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-04
    @contract C-LGN01-10
    In plain words: the contract of the reset_requests table; the database code is in `database.py` only.
    @dependencies ResetRequestModel
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-04 | C-LGN01-10
    """

    @abstractmethod
    async def add(self, request: ResetRequestModel) -> ResetRequestModel:
        """Store a new pending request."""

    @abstractmethod
    async def get(self, request_id: uuid.UUID) -> ResetRequestModel | None:
        """Find a request by id."""

    @abstractmethod
    async def list_pending(self, not_before: datetime, limit: int) -> list[ResetRequestModel]:
        """The pending requests made at or after `not_before`, newest first, at most `limit`."""

    @abstractmethod
    async def replace_open_for_user(self, user_id: uuid.UUID, now: datetime) -> int:
        """Mark every pending request of the person replaced; returns how many."""

    @abstractmethod
    async def mark_approved(self, request_id: uuid.UUID, approver_id: uuid.UUID, now: datetime, not_before: datetime) -> bool:
        """In one step: approve the request if it is still pending and was made at or after `not_before`. False when it was not (already decided or too old)."""
