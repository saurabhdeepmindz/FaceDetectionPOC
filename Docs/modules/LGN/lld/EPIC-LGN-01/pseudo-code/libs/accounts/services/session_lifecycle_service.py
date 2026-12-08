"""
@file     libs/accounts/services/session_lifecycle_service.py
@module   Session and credentials
@description
  Session is refreshed, ended after idle time and ended at sign-out.
  In plain words: Session is refreshed, ended after idle time and ended at sign-out. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/session_lifecycle_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-02
@contract C-LGN01-04, C-LGN01-05
"""

class SessionLifecycleService:
    """
    @class SessionLifecycleService
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-02
    @contract C-LGN01-04, C-LGN01-05
    @owasp A07 AC-SEC-LGN-01-09
    In plain words: Session is refreshed, ended after idle time and ended at sign-out.
    @dependencies none
    Class RTM: US-LGN01-004 | ST-LGN01-004-BE-02 | C-LGN01-04, C-LGN01-05 | A07 AC-SEC-LGN-01-09
    """

    def refresh(self):
        """
        @method SessionLifecycleService.refresh
        @story US-LGN01-004
        """
        # TODO: step 1: Read the refresh value from the cookie and find the session; unknown or ended is 401. (uses AdminSessionRepository.find_by_refresh_hash, SessionAuthenticationService.authenticate)
        # TODO: step 2: Compare now with the last action time; past the idle limit the session ends and the answer carries the idle time (control step for AC-SEC-LGN-01-09). (uses SessionLifecycleService.check_idle, AdminSessionRepository.mark_ended)
        # TODO: step 3: Check the account is active, not locked, the user not removed and the tenant not offboarded. (uses SessionLifecycleService.check_account_valid)
        # TODO: step 4: Issue new access and refresh values and mark the old refresh value used; a second use of an old value ends the session. (uses AdminSessionRepository.rotate_refresh, AuthCookieUtil.set_session)
        # TODO: step 5: Sign-out: mark the session ended, clear the cookies, write the audit entry. (uses SessionLifecycleService.sign_out, AuthCookieUtil.clear_session, AuthAuditService.record_sign_in)
        raise NotImplementedError

    def sign_out(self):
        """
        @method SessionLifecycleService.sign_out
        @story US-LGN01-004
        """
        # TODO: An idle or signed-out session is refused on the server; the refresh value is replaced on every use
        raise NotImplementedError

    def check_idle(self):
        """
        @method SessionLifecycleService.check_idle
        @story US-LGN01-004
        """
        # TODO: An idle or signed-out session is refused on the server; the refresh value is replaced on every use
        raise NotImplementedError

    def check_account_valid(self):
        """
        @method SessionLifecycleService.check_account_valid
        @story US-LGN01-004
        """
        # TODO: An idle or signed-out session is refused on the server; the refresh value is replaced on every use
        raise NotImplementedError

