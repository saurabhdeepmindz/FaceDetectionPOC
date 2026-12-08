"""
@file     libs/accounts/repositories/session/contract.py
@module   Session and credentials
@description
  Contract of the session store.
  In plain words: what the session service may ask of the session table; it only ever sees hashes.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/session/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.admin_session_model import AdminSessionModel


class SessionRepository(ABC):
    """
    @class SessionRepository
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-02
    In plain words: the contract of the session table; the database code is in `database.py` only.
    @dependencies AdminSessionModel
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-02 | no contract
    """

    @abstractmethod
    async def get_by_access_hash(self, access_hash: str) -> AdminSessionModel | None:
        """Find a session by the hash of its access value."""

    @abstractmethod
    async def get_by_refresh_hash(self, refresh_hash: str) -> AdminSessionModel | None:
        """Find a session by the hash of its current or previous refresh value (the caller tells which)."""

    @abstractmethod
    async def insert(self, session: AdminSessionModel) -> AdminSessionModel:
        """Store a new session."""

    @abstractmethod
    async def rotate(self, session_id: uuid.UUID, access_hash: str, refresh_hash: str, access_expires_at: datetime) -> bool:
        """Swap in new hashes, keep the old refresh hash as previous; False when the session is revoked or missing."""

    @abstractmethod
    async def revoke(self, session_id: uuid.UUID, now: datetime) -> None:
        """Mark the session revoked at `now` (the first revoke time is kept)."""

    @abstractmethod
    async def touch(self, session_id: uuid.UUID, now: datetime, idle_expires_at: datetime) -> None:
        """Record activity: set `last_seen_at` and the new idle limit of a live session."""
