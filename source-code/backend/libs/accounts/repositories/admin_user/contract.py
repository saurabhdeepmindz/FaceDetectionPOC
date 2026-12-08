"""
@file     libs/accounts/repositories/admin_user/contract.py
@module   Access control
@description
  AdminUserRepository: the contract of the sign-in view of the account table.
  In plain words: find an account, count a failed attempt, lock, clear; the database code is in database.py only.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/admin_user/contract.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-08
@contract C-LGN01-01
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.admin_user_model import AdminUserModel


class AdminUserRepository(ABC):
    """
    @class AdminUserRepository
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-08
    @contract C-LGN01-01
    In plain words: the sign-in reads and writes of the account; bound parameters only. The same table as UserRepository (EPIC-SEC-01); this contract uses the names of the sign-in LLD.
    @dependencies AdminUserModel
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-08 | C-LGN01-01
    """

    @abstractmethod
    async def get_by_username(self, username: str) -> AdminUserModel | None:
        """Find an account by user name, case ignored."""

    @abstractmethod
    async def get_by_id(self, user_id: uuid.UUID) -> AdminUserModel | None:
        """Find an account by id."""

    @abstractmethod
    async def get_first_for_tenant(self, tenant_id: uuid.UUID, role_code: str) -> AdminUserModel | None:
        """The oldest account of this role in this tenant (its first administrator), or None."""

    @abstractmethod
    async def create(self, user: AdminUserModel) -> AdminUserModel:
        """Adds one account; a user name that already exists raises ConflictException."""

    @abstractmethod
    async def bump_failed_attempts(self, user_id: uuid.UUID) -> int:
        """Add one failed attempt in one write and return the new count."""

    @abstractmethod
    async def set_locked(self, user_id: uuid.UUID, now: datetime) -> None:
        """Set the state locked and the lock time."""

    @abstractmethod
    async def clear_attempts(self, user_id: uuid.UUID) -> None:
        """Set the state active and the counter to zero in one write; repeating it changes nothing."""
