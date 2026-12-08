"""
@file     libs/accounts/services/host_unlock_service.py
@module   Accounts
@description
  Unlocks a Platform Super Administrator from the host (the way back when the only one is locked).
  In plain words: `unlock_super_admin(username)` clears the lock of a super administrator only, audits it as done from the host, and answers whether anything was unlocked; any other role is refused so this cannot be used around rule L-D3.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-09
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
from typing import Any

from libs.common import RoleCode

SUPER = int(RoleCode.PLATFORM_SUPER_ADMIN)


class HostUnlockService:
    """
    @class HostUnlockService
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-09
    @contract C-LGN01-03
    @owasp A01 A07 AC-SEC-LGN-01-03
    In plain words: the run needs the database of the platform role, so only someone who holds the host's secrets can do it; it leaves one audit entry and no address.
    @dependencies AdminUserRepository, AuthAuditService
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-09 | C-LGN01-03 | A01 A07 AC-SEC-LGN-01-03
    """

    def __init__(self, users: Any, audit: Any) -> None:
        self._users, self._audit = users, audit

    async def unlock_super_admin(self, username: str) -> bool:
        """True when a locked super administrator was unlocked; False for an unknown name, another role, or one that is not locked."""
        person = await self._users.get_by_username(username)
        if person is None or int(person.role_code) != SUPER:
            return False
        if getattr(person, "locked_at", None) is None and getattr(person, "status", None) != "locked":
            return False
        await self._users.reset_failures(person.id)
        await self._audit.record_unlock(person.id, person.id, person.tenant_id)
        return True
