"""
@file     libs/accounts/policies/account_lock_policy.py
@module   Session and credentials
@description
  (5th wrong attempt locks).
  In plain words: (5th wrong attempt locks). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/account_lock_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-03
"""

class AccountLockPolicy:
    """
    @class AccountLockPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-03
    @owasp A07 AC-SEC-PLT-36
    In plain words: (5th wrong attempt locks).
    @dependencies UnlockAccountCommand, UserRepository.save_failure, UserService
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-03 | no contract | A07 AC-SEC-PLT-36
    """

    def is_locked(self, user):
        """
        @method AccountLockPolicy.is_locked
        @story US-SEC01-014
        """
        # TODO: Lock after 5 wrong sign-ins until an administrator unlocks
        raise NotImplementedError

    def register_failure(self, user):
        """
        @method AccountLockPolicy.register_failure
        @story US-SEC01-014
        """
        # TODO: step 1: Add one to `failed_count`; at 5 set `locked_at`; a correct sign-in resets the count (uses `UserRepository.save_failure`)
        # TODO: step 2: Locked until `unlock` by an administrator (`UserService.unlock_account`) or the host command (uses `UserService`, `UnlockAccountCommand`)
        raise NotImplementedError

    def unlock(self, user):
        """
        @method AccountLockPolicy.unlock
        @story US-SEC01-014
        """
        # TODO: Lock after 5 wrong sign-ins until an administrator unlocks
        raise NotImplementedError

