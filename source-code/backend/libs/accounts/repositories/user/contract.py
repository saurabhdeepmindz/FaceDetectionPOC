"""
@file     libs/accounts/repositories/user/contract.py
@module   Session and credentials
@description
  Contract of the administrator account store.
  In plain words: what the sign-in and user services may ask of the account table.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/user/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.admin_user_model import AdminUserModel


class UserRepository(ABC):
    """
    @class UserRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-02
    In plain words: the contract of the account table; the database code is in `database.py` only.
    @dependencies AdminUserModel
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-02 | no contract
    """

    @abstractmethod
    async def get_by_username(self, username: str) -> AdminUserModel | None:
        """Find an account by user name (case ignored); None when there is none."""

    @abstractmethod
    async def list_scope(self, role_codes: list[str], tenant_id: uuid.UUID | None, limit: int) -> list[AdminUserModel]:
        """Accounts with one of these roles, of one tenant when `tenant_id` is given (any tenant or none when it is None); oldest first, at most `limit`."""

    @abstractmethod
    async def count_other_active_super_admins(self, user_id: uuid.UUID) -> int:
        """How many Super Administrators other than `user_id` are active and not locked; the rows are locked for the rest of the unit of work so two removals cannot both pass."""

    @abstractmethod
    async def count_other_active_tenant_admins(self, tenant_id: uuid.UUID, user_id: uuid.UUID) -> int:
        """How many Administrators of this tenant other than `user_id` are active and not locked; the tenant's Administrator rows are locked for the rest of the unit of work so two removals cannot both pass."""

    @abstractmethod
    async def get(self, user_id: uuid.UUID) -> AdminUserModel | None:
        """Find an account by id; None when there is none."""

    @abstractmethod
    async def save_failure(self, user_id: uuid.UUID, now: datetime, lock_after: int) -> AdminUserModel | None:
        """Add one failed sign-in in one step; set `locked_at` to `now` when the count reaches `lock_after`."""

    @abstractmethod
    async def reset_failures(self, user_id: uuid.UUID) -> None:
        """Set the failed count to zero and clear the lock (after a good sign-in or a host-run unlock)."""

    @abstractmethod
    async def delete_invited(self, user_id: uuid.UUID) -> bool:
        """Remove an account that is still only invited, with its links; False when there is none or it has been used."""

    @abstractmethod
    async def set_status(self, user_id: uuid.UUID, status: str) -> None:
        """Set the account state (active, invited or disabled)."""

    @abstractmethod
    async def set_role(self, user_id: uuid.UUID, role_code: str) -> None:
        """Change the role; it applies on the next request."""

    @abstractmethod
    async def set_password(self, user_id: uuid.UUID, password_hash: str, now: datetime) -> None:
        """Store the new password hash and the time it was changed (never the password itself)."""
