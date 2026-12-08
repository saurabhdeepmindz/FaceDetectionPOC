"""
@file     libs/accounts/repositories/password_history/contract.py
@module   Session and credentials
@description
  Contract of the password history store.
  In plain words: what the password service may ask of the password_history table.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/password_history/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-06
"""
import uuid
from abc import ABC, abstractmethod


class PasswordHistoryRepository(ABC):
    """
    @class PasswordHistoryRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-06
    In plain words: the contract of the password_history table; hashes only, newest first, five kept.
    @dependencies none
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-06 | no contract
    """

    @abstractmethod
    async def last_hashes(self, user_id: uuid.UUID, count: int = 5) -> list[str]:
        """The newest `count` hashes of the user, newest first."""

    @abstractmethod
    async def add(self, user_id: uuid.UUID, password_hash: str) -> None:
        """Store a hash and drop the older ones so that only the newest five stay."""
