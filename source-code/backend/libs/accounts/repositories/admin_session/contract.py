"""
@file     libs/accounts/repositories/admin_session/contract.py
@module   Access control
@description
  AdminSessionRepository: the contract of the sign-in view of the session table.
  In plain words: create a session, end all sessions of a user, find by refresh value, rotate, end, touch; the database code is in database.py only.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/admin_session/contract.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-09
@contract C-LGN01-02, C-LGN01-04
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.admin_session_model import AdminSessionModel


class AdminSessionRepository(ABC):
    """
    @class AdminSessionRepository
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-09
    @contract C-LGN01-02, C-LGN01-04
    In plain words: the session writes of the sign-in; only hashes are stored, never the values given to the browser. Same table as SessionRepository (EPIC-SEC-01).
    @dependencies AdminSessionModel
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-09 | C-LGN01-02, C-LGN01-04
    """

    @abstractmethod
    async def create(self, session: AdminSessionModel) -> AdminSessionModel:
        """Store a new session (hashes and times)."""

    @abstractmethod
    async def end_all_for_user(self, user_id: uuid.UUID, now: datetime) -> int:
        """End every open session of the user (lock, reset, role change); returns how many were open."""

    @abstractmethod
    async def end_all_for_tenant(self, tenant_id: uuid.UUID, now: datetime) -> int:
        """End every open session of every account of the tenant (suspend, offboard); returns how many were open."""

    @abstractmethod
    async def find_by_refresh_hash(self, refresh_hash: str) -> AdminSessionModel | None:
        """The session whose current or previous refresh hash this is (a used old value shows a stolen copy)."""

    @abstractmethod
    async def rotate_refresh(self, session_id: uuid.UUID, access_hash: str, refresh_hash: str, access_expires_at: datetime) -> bool:
        """Swap in new hashes in one write; the old refresh hash is kept as the previous one. False when the session is ended."""

    @abstractmethod
    async def mark_ended(self, session_id: uuid.UUID, now: datetime) -> None:
        """End one session (sign-out, idle end); repeating it changes nothing."""

    @abstractmethod
    async def touch_last_action(self, session_id: uuid.UUID, now: datetime, idle_expires_at: datetime) -> None:
        """Record the time of the last action and push the idle end."""
