"""
@file     libs/accounts/services/mfa_service.py
@module   Session and credentials
@description
  TOTP, one use per time step.
  In plain words: TOTP, one use per time step. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/mfa_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-04
"""

class MfaService:
    """
    @class MfaService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-04
    @owasp A07 AC-SEC-PLT-42
    In plain words: TOTP, one use per time step.
    @dependencies MfaFactorRepository.mark_used, SecretCipherService.decrypt, pyotp
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-04 | no contract | A07 AC-SEC-PLT-42
    """

    def begin_enrolment(self, user):
        """
        @method MfaService.begin_enrolment
        @story US-SEC01-016
        """
        # TODO: Authenticator-app code at every sign-in for the named roles
        raise NotImplementedError

    def confirm_enrolment(self, user, code):
        """
        @method MfaService.confirm_enrolment
        @story US-SEC01-016
        """
        # TODO: Authenticator-app code at every sign-in for the named roles
        raise NotImplementedError

    def verify(self, user, code):
        """
        @method MfaService.verify
        @story US-SEC01-016
        """
        # TODO: step 1: Decrypt the secret, check TOTP with one step either side (uses `SecretCipherService.decrypt`, `pyotp`)
        # TODO: step 2: Store `last_used_step`; a repeat inside the window is refused (uses `MfaFactorRepository.mark_used`)
        raise NotImplementedError

