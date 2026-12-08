"""
@file     libs/accounts/services/login_flow_service.py
@module   Access control
@description
  Administrator's username and password are checked (step 1).
  In plain words: Administrator's username and password are checked (step 1). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/login_flow_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-04
@contract C-LGN01-01
"""

class LoginFlowService:
    """
    @class LoginFlowService
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-04
    @contract C-LGN01-01
    @owasp A07 AC-SEC-LGN-01-02
    In plain words: Administrator's username and password are checked (step 1).
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-04 | C-LGN01-01 | A07 AC-SEC-LGN-01-02
    """

    def start_sign_in(self):
        """
        @method LoginFlowService.start_sign_in
        @story US-LGN01-001
        """
        # TODO: step 1: Limit the call by source and by username; a passed limit is 429 with the standard body (control step for AC-SEC-LGN-01-03). (uses RateLimitService.check)
        # TODO: step 2: Check type and length of both fields; markup and quotes stay plain text; name the wrong field (control step for AC-SEC-LGN-01-13). (uses LoginRequestSchema.validate_username, LoginRequestSchema.validate_password)
        # TODO: step 3: Find the account; if none, run a dummy hash check so the time is alike (control step for AC-SEC-LGN-01-02). (uses AdminUserRepository.get_by_username, LoginFlowService.dummy_check)
        # TODO: step 4: Compare the password with the stored hash. On a mismatch add one to the shared counter, lock at the limit and answer with the one wrong-pair body and the attempts left. (uses SignInService.verify_password, FailedAttemptService.register_failure, InvalidCredentialsException)
        # TODO: step 5: On a match issue the one-time step-1 value bound to the account and answer `mfa_required`; no session yet (control step for AC-SEC-LGN-01-04). (uses StepOneTokenService.issue, AuthPresenter.present_step_one, AuthCookieUtil.set_step_one)
        # TODO: step 6: Write the audit entry for success or failure, without the password. (uses AuthAuditService.record_sign_in)
        raise NotImplementedError

    def dummy_check(self):
        """
        @method LoginFlowService.dummy_check
        @story US-LGN01-001
        """
        # TODO: A wrong username and a wrong password give the same text, status and shape; the attempts-left figure does not show whether the account exists
        raise NotImplementedError

    def attempts_left(self):
        """
        @method LoginFlowService.attempts_left
        @story US-LGN01-001
        """
        # TODO: A wrong username and a wrong password give the same text, status and shape; the attempts-left figure does not show whether the account exists
        raise NotImplementedError

