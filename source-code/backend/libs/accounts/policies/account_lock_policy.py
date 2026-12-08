"""
@file     libs/accounts/policies/account_lock_policy.py
@module   Session and credentials
@description
  Locks an account after 5 wrong sign-ins in a row. The lock does not lapse with time; an administrator unlocks it (UserService.unlock_account) or the host command does. A correct sign-in resets the count.
  In plain words: the fifth wrong try locks; only an unlock opens it again.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/account_lock_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-03
@owasp   A07 AC-SEC-PLT-36
"""

from libs.accounts.repositories.user import UserRepository
from libs.common import ClockService

LOCK_AFTER = 5


class AccountLockPolicy:
    """
    @class AccountLockPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-03
    @owasp A07 AC-SEC-PLT-36
    In plain words: `is_locked(user)` reads the lock; `register_failure(user)` counts one wrong try in one database
    statement and returns True when the account is now locked; `register_success(user)` clears the count; `unlock(user)`
    clears count and lock (the administrator route is `UserService.unlock_account`, which audits it).
    @dependencies UserRepository.save_failure, UserRepository.reset_failures, ClockService
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-03 | no contract | A07 AC-SEC-PLT-36
    """

    def __init__(self, users: UserRepository, clock: ClockService, lock_after: int = LOCK_AFTER) -> None:
        self._users, self._clock, self._lock_after = users, clock, lock_after

    def is_locked(self, user: object) -> bool:
        """
        @method AccountLockPolicy.is_locked
        @story US-SEC01-014
        A user that has a lock time, or whose status says locked, is locked; time passing never changes that.
        """
        return getattr(user, "locked_at", None) is not None or getattr(user, "status", None) == "locked"

    async def register_failure(self, user: object) -> bool:
        """
        @method AccountLockPolicy.register_failure
        @story US-SEC01-014
        One wrong sign-in. The count and the lock are set by the database in one statement, so two tries at the same
        moment cannot both read 4. Returns True when the account is locked after this try.
        """
        saved = await self._users.save_failure(user.id, self._clock.now_utc(), self._lock_after)
        return saved is not None and self.is_locked(saved)

    async def register_success(self, user: object) -> None:
        """
        @method AccountLockPolicy.register_success
        @story US-SEC01-014
        A correct sign-in of an account that is not locked clears the count. A locked account is not touched here.
        """
        if not self.is_locked(user) and (getattr(user, "failed_count", 0) or 0) > 0:
            await self._users.reset_failures(user.id)

    async def unlock(self, user: object) -> None:
        """
        @method AccountLockPolicy.unlock
        @story US-SEC01-014
        Clears the count and the lock (the host command path; an administrator uses `UserService.unlock_account`).
        """
        await self._users.reset_failures(user.id)
