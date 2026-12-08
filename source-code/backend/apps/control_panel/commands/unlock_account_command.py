"""
@file     apps/control_panel/commands/unlock_account_command.py
@module   Session and credentials
@description
  Host-side command: unlocks the sole Platform Super Administrator when that account is locked, and writes the audit entry.
  In plain words: run by the host on the server (not through the API), because the only super admin cannot unlock themselves.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/control_panel/commands/unlock_account_command.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-09
"""
import uuid
from typing import Any

from libs.accounts import UserRepository
from libs.audit import AuditAction
from libs.common import RoleCode, TenantScope

ACTOR = "host"


class UnlockAccountCommand:
    """
    @class UnlockAccountCommand
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-09
    In plain words: `run(username)` clears the failed count and the lock of a Platform Super Administrator; every use is in the audit log.
    @dependencies UserRepository, AuditService, UnitOfWorkService
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-09 | no contract
    """

    def __init__(self, users: UserRepository, audit: Any, unit_of_work: Any) -> None:
        self._users, self._audit, self._uow = users, audit, unit_of_work

    async def run(self, username: str) -> str:
        """
        @method UnlockAccountCommand.run
        @story US-SEC01-014
        Returns "unlocked", "not_found" or "not_super_admin" (the host sees the reason; nothing leaves the server).
        Only a platform account with the Platform Super Administrator role is unlocked here; all other users are
        unlocked by an administrator through the API. The audit entry is written after the unlock; if it cannot be
        written the error goes up so the host knows.
        """
        user = await self._users.get_by_username(str(username))
        if user is None:
            return "not_found"
        if user.tenant_id is not None or str(user.role_code) != str(int(RoleCode.PLATFORM_SUPER_ADMIN)):
            return "not_super_admin"
        user_id: uuid.UUID = user.id

        async def reset(_session: Any = None) -> None:
            await self._users.reset_failures(user_id)

        await self._uow.run(TenantScope.platform_wide(ACTOR), [reset])
        await self._audit.record(actor=ACTOR, action=AuditAction.UNLOCK, target=str(user_id), result="success",
                                 tenant_id=None, details={"via": "control_panel"})
        return "unlocked"
