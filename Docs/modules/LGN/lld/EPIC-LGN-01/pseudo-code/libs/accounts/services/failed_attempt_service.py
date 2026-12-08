"""
@file     libs/accounts/services/failed_attempt_service.py
@module   Input handling
@description
  Account is locked after five wrong attempts and unlocked only by an administrator.
  In plain words: Account is locked after five wrong attempts and unlocked only by an administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/failed_attempt_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-01
@contract C-LGN01-01, C-LGN01-02, C-LGN01-03
"""

class FailedAttemptService:
    """
    @class FailedAttemptService
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-01
    @contract C-LGN01-01, C-LGN01-02, C-LGN01-03
    @owasp A07 AC-SEC-LGN-01-01
    In plain words: Account is locked after five wrong attempts and unlocked only by an administrator.
    @dependencies none
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-01 | C-LGN01-01, C-LGN01-02, C-LGN01-03 | A07 AC-SEC-LGN-01-01
    """

    def register_failure(self):
        """
        @method FailedAttemptService.register_failure
        @story US-LGN01-003
        """
        # TODO: step 1: On a wrong password or a wrong code add one to the counter in the same write that records the attempt (control step for AC-SEC-LGN-01-01). (uses AdminUserRepository.bump_failed_attempts, FailedAttemptService.register_failure)
        # TODO: step 2: If the count reaches the limit read from settings, set the state locked and write the audit entry. (uses AuthSettingsService.current, AccountLockPolicy.limit_reached, AdminUserRepository.set_locked, AuthAuditService.record_lock)
        # TODO: step 3: On every sign-in and code call check the state first; a locked account gets the same generic invalid-credentials reply as a wrong password (401), even with the right values; the lock is audited and alerted and the owner is sent a mailed recovery notice. (uses AccountLockPolicy.is_locked, AccountLockedException)
        # TODO: step 4: Unlock: load the target inside the caller's tenant scope; unknown or other-tenant is 404. (uses TenantScopeService.resolve_tenant, UnlockService.load_target)
        # TODO: step 5: Check the caller against rule L-D3; refuse and log otherwise (control step for AC-SEC-LGN-01-10). (uses ApproverRulePolicy.may_manage, ForbiddenUnlockException)
        # TODO: step 6: Set the state active and the counter to zero in one write; write the audit entry; a repeat call changes nothing. (uses AdminUserRepository.clear_attempts, AuthAuditService.record_unlock)
        # TODO: step 7: A successful sign-in sets the counter to zero. (uses FailedAttemptService.register_success)
        raise NotImplementedError

    def register_success(self):
        """
        @method FailedAttemptService.register_success
        @story US-LGN01-003
        """
        # TODO: The fifth wrong attempt locks the account until an administrator unlocks it; passwords and codes count together; the right values are refused while locked; the lock is audited
        raise NotImplementedError

