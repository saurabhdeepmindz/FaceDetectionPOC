"""
@file     libs/accounts/services/code_step_service.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/code_step_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-03
@contract C-LGN01-02
"""

class CodeStepService:
    """
    @class CodeStepService
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-03
    @contract C-LGN01-02
    @owasp A07 AC-SEC-LGN-01-04
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-03 | C-LGN01-02 | A07 AC-SEC-LGN-01-04
    """

    def verify_and_sign_in(self):
        """
        @method CodeStepService.verify_and_sign_in
        @story US-LGN01-002
        """
        # TODO: step 1: Limit the call; check the step-1 value is present, open and unused, then mark it used; otherwise 401 UNAUTHORIZED. (uses RateLimitService.check, StepOneTokenService.consume)
        # TODO: step 2: Check the code is six digits and the return page has a sane type and length (control step for AC-SEC-LGN-01-13). (uses CodeRequestSchema.validate_code, CodeRequestSchema.validate_return_to)
        # TODO: step 3: If the account is locked, refuse with the generic invalid-credentials reply (401, same as a wrong code or password) even for the right code. (uses AdminUserRepository.get_by_id, AccountLockedException)
        # TODO: step 4: Refuse a code accepted once already, then verify with one step of tolerance; a wrong code adds one to the shared counter and answers with attempts left (control step for AC-SEC-LGN-01-05). (uses AcceptedCodeService.was_used, MfaService.verify_code, FailedAttemptService.register_failure, InvalidCodeException)
        # TODO: step 5: On success remember the code, make a new session (any earlier one ends) and set the cookies (control step for AC-SEC-LGN-01-08). (uses AcceptedCodeService.remember, SessionIssueService.issue_session, AuthCookieUtil.set_session)
        # TODO: step 6: Read the role from the account; the return page is accepted only if the role may open it (control step for AC-SEC-LGN-01-12). (uses ReturnPathPolicy.choose_redirect, ConsoleRoutes.pages_for, ConsoleRoutes.landing_for)
        # TODO: step 7: Write the audit entry and answer with role and `redirect_to`. (uses AuthAuditService.record_sign_in, AuthPresenter.present_signed_in)
        raise NotImplementedError

    def fail_code(self):
        """
        @method CodeStepService.fail_code
        @story US-LGN01-002
        """
        # TODO: A session is issued only after the right code, for both administrator roles, at every sign-in
        raise NotImplementedError

