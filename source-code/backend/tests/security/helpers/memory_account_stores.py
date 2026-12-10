"""
@file     tests/security/helpers/memory_account_stores.py
@module   Session and credentials
@description
  In-memory stand-ins of the account, password history and link stores, with the rules of the database ones.
  In plain words: lets the password, lock-out and link security tests run without a database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-10
"""
import uuid
from datetime import datetime

from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.accounts.repositories.password_history.contract import PasswordHistoryRepository
from libs.accounts.repositories.user.contract import UserRepository
from libs.common import ConflictException

KEEP = 5


class MemoryUsers(UserRepository):
    """
    @class MemoryUsers
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-10
    In plain words: the in-memory account store (tests only).
    @dependencies UserRepository
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-10 | no contract
    """

    def __init__(self) -> None:
        self.rows: dict[uuid.UUID, AdminUserModel] = {}

    def add(self, username: str, password_hash: str, role: str = "TENANT_ADMIN", status: str = "active") -> AdminUserModel:
        row = AdminUserModel(id=uuid.uuid4(), username=username, password_hash=password_hash, role_code=role, status=status, failed_count=0)
        self.rows[row.id] = row
        return row

    async def get_by_username(self, username):
        return next((r for r in self.rows.values() if r.username.lower() == username.strip().lower() and r.status != "removed"), None)

    async def list_scope(self, role_codes, tenant_id, limit):
        hit = [r for r in self.rows.values() if str(r.role_code) in role_codes and (tenant_id is None or r.tenant_id == tenant_id) and r.status != "removed"]
        return sorted(hit, key=lambda r: r.username)[:limit]

    async def get(self, user_id):
        row = self.rows.get(user_id)
        return None if row is None or row.status == "removed" else row

    async def count_other_active_super_admins(self, user_id):
        return sum(1 for r in self.rows.values() if str(r.role_code) == "10001" and r.status == "active" and r.locked_at is None and r.id != user_id)

    async def count_other_active_tenant_admins(self, tenant_id, user_id):
        return sum(1 for r in self.rows.values() if str(r.role_code) == "20001" and r.tenant_id == tenant_id and r.status == "active" and r.locked_at is None and r.id != user_id)

    async def save_failure(self, user_id, now: datetime, lock_after: int):
        row = self.rows.get(user_id)
        if row is None:
            return None
        row.failed_count = (row.failed_count or 0) + 1
        if row.locked_at is None and row.failed_count >= lock_after:
            row.locked_at = now
        return row

    async def reset_failures(self, user_id):
        row = self.rows[user_id]
        row.failed_count, row.locked_at = 0, None

    async def create(self, user):
        if await self.get_by_username(user.username) is not None:
            raise ConflictException("user name already exists")
        user.id = user.id or uuid.uuid4()
        self.rows[user.id] = user
        return user

    async def delete_invited(self, user_id):
        row = self.rows.get(user_id)
        if row is None or row.status != "invited":
            return False
        del self.rows[user_id]
        return True

    async def set_status(self, user_id, status):
        self.rows[user_id].status = status

    async def set_role(self, user_id, role_code):
        self.rows[user_id].role_code = role_code

    async def set_password(self, user_id, password_hash, now):
        row = self.rows[user_id]
        row.password_hash, row.password_changed_at = password_hash, now
        row.status = "active" if row.status == "invited" else row.status


class MemoryHistory(PasswordHistoryRepository):
    """
    @class MemoryHistory
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-10
    In plain words: the in-memory password history, newest first, five kept (tests only).
    @dependencies PasswordHistoryRepository
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-10 | no contract
    """

    def __init__(self) -> None:
        self.rows: dict[uuid.UUID, list[str]] = {}

    async def last_hashes(self, user_id, count=KEEP):
        return list(self.rows.get(user_id, []))[:count]

    async def add(self, user_id, password_hash):
        self.rows[user_id] = ([password_hash] + self.rows.get(user_id, []))[:KEEP]


class MemoryLinks(InvitationLinkRepository):
    """
    @class MemoryLinks
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-10
    In plain words: the in-memory link store (tests only).
    @dependencies InvitationLinkRepository
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-10 | no contract
    """

    def __init__(self) -> None:
        self.rows: dict = {}

    async def add(self, link):
        link.id = link.id or uuid.uuid4()
        self.rows[link.id] = link
        return link

    async def get_by_hash(self, token_hash):
        return next((r for r in self.rows.values() if r.token_hash == token_hash), None)

    async def cancel_open(self, user_id, now):
        n = 0
        for r in self.rows.values():
            if r.user_id == user_id and r.used_at is None and r.cancelled_at is None:
                r.cancelled_at, n = now, n + 1
        return n

    async def mark_used(self, link_id, now):
        r = self.rows.get(link_id)
        if r is None or r.used_at or r.cancelled_at or r.expires_at <= now:
            return False
        r.used_at = now
        return True
