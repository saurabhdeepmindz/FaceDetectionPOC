"""
@file     libs/accounts/services/failed_attempt_service.py
@module   Access control
@description
  FailedAttemptService: counts wrong passwords and wrong codes together and locks the account at the limit.
  In plain words: the fifth wrong try (limit from the settings, 3 to 20) locks the account until an administrator unlocks it; a right sign-in sets the counter to zero.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/failed_attempt_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-01
@contract C-LGN01-03
"""
from collections.abc import Awaitable, Callable
from typing import Any

from libs.accounts.enums.admin_role_enum import AccountState
from libs.accounts.repositories.admin_user.contract import AdminUserRepository
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.common import ClockService


class FailedAttemptService:
    """
    @class FailedAttemptService
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-01
    @contract C-LGN01-03
    @owasp A07 AC-SEC-LGN-01-01
    In plain words: `register_failure` adds one and locks at the limit; `register_success` clears the counter; `is_locked` reads the state.
    The unlock by an administrator (rule L-D3, ForbiddenUnlockException) belongs to a later sprint of US-LGN01-003.
    @dependencies AdminUserRepository, AuthSettingsService, AuthAuditService, ClockService
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-01 | C-LGN01-03 | A07 AC-SEC-LGN-01-01
    """

    def __init__(self, users: AdminUserRepository, settings: AuthSettingsService, audit: AuthAuditService, clock: ClockService,
                 on_locked: Callable[[Any], Awaitable[None]] | None = None) -> None:
        self._users, self._settings, self._audit, self._clock = users, settings, audit, clock
        self._on_locked = on_locked  # the recovery notice (US-LGN01-017); a failure here never changes the sign-in answer

    @staticmethod
    def is_locked(user: object) -> bool:
        """True when the account state is locked (a locked account is refused even with the right values)."""
        return getattr(user, "status", None) == AccountState.LOCKED.value

    async def register_failure(self, user: object) -> dict:
        """
        @method FailedAttemptService.register_failure
        @story US-LGN01-003
        One write adds one to the shared counter; at the limit the state becomes locked and the lock is audited once.
        Returns {"locked": bool, "attempts_left": int}.
        """
        limit = (await self._settings.current())["lock_limit"]
        count = await self._users.bump_failed_attempts(user.id)
        if count < limit:
            return {"locked": False, "attempts_left": limit - count}
        if not self.is_locked(user):
            await self._users.set_locked(user.id, self._clock.now_utc())
            await self._audit.record_lock(user.id, user.tenant_id)
            if self._on_locked is not None:
                try:
                    await self._on_locked(user)
                except Exception:  # noqa: BLE001  (the notice is a courtesy; the lock and the reply stand)
                    pass
        return {"locked": True, "attempts_left": 0}

    async def register_success(self, user: object) -> None:
        """
        @method FailedAttemptService.register_success
        @story US-LGN01-003
        A full sign-in sets the counter to zero.
        """
        if getattr(user, "failed_count", 0):
            await self._users.clear_attempts(user.id)
