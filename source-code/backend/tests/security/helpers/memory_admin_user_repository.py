"""
@file     tests/security/helpers/memory_admin_user_repository.py
@module   Tests
@description
  In-memory AdminUserRepository for tests.
  In plain words: a dictionary of users; the same calls as the database one.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-01
@contract -
"""
import uuid

from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.repositories.admin_user.contract import AdminUserRepository
from libs.common import ConflictException


class MemoryAdminUserRepository(AdminUserRepository):
    """
    @class MemoryAdminUserRepository
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-01
    In plain words: keeps AdminUserModel objects in a dictionary (tests only).
    @dependencies AdminUserRepository
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-01 | no contract
    """

    def __init__(self) -> None:
        self.users: dict[uuid.UUID, AdminUserModel] = {}

    def add(self, username: str, password_hash: str, role_code: int = 20001, tenant_id: uuid.UUID | None = None) -> AdminUserModel:
        user = AdminUserModel(id=uuid.uuid4(), tenant_id=tenant_id, username=username, password_hash=password_hash,
                              role_code=str(role_code), status="active", failed_count=0, locked_at=None)
        self.users[user.id] = user
        return user

    async def get_by_username(self, username):
        return next((u for u in self.users.values() if u.username == username), None)

    async def get_by_id(self, user_id):
        return self.users.get(user_id)

    async def get_first_for_tenant(self, tenant_id, role_code):
        return next((u for u in self.users.values() if u.tenant_id == tenant_id and u.role_code == role_code), None)

    async def create(self, user):
        if await self.get_by_username(user.username) is not None:
            raise ConflictException("user name already exists")
        self.users[user.id] = user
        return user

    async def bump_failed_attempts(self, user_id):
        self.users[user_id].failed_count += 1
        return self.users[user_id].failed_count

    async def set_locked(self, user_id, now):
        self.users[user_id].status, self.users[user_id].locked_at = "locked", now

    async def clear_attempts(self, user_id):
        u = self.users[user_id]
        u.status, u.failed_count, u.locked_at = "active", 0, None
