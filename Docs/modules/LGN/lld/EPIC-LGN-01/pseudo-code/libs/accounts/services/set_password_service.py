"""
@file     libs/accounts/services/set_password_service.py
@module   Audit and logging
@description
  Person sets a new password from an invitation or an approved reset.
  In plain words: Person sets a new password from an invitation or an approved reset. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/set_password_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-03
@contract C-LGN01-07
"""

class SetPasswordService:
    """
    @class SetPasswordService
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-03
    @contract C-LGN01-07
    @owasp A02 AC-SEC-LGN-01-14
    In plain words: Person sets a new password from an invitation or an approved reset.
    @dependencies none
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-03 | C-LGN01-07 | A02 AC-SEC-LGN-01-14
    """

    def set_password(self):
        """
        @method SetPasswordService.set_password
        @story US-LGN01-008
        """
        # TODO: step 1: Read the flow value; an ended flow is LINK_INVALID. (uses FlowValueService.read)
        # TODO: step 2: Check both fields and the rule; name the broken rule and keep the old password (control step for AC-SEC-LGN-01-06). (uses SetPasswordRequestSchema.validate_lengths, SetPasswordRequestSchema.validate_match, PasswordPolicy.check_rule, PasswordPolicy.is_reused, PasswordPolicy.is_common, PasswordHistoryRepository.last_five)
        # TODO: step 3: In one unit of work store the new hash, add it to the history and mark the link used (or leave it open until the app is registered, for a combined reset). (uses UnitOfWork.run, UserService.store_password_hash, PasswordHistoryRepository.add, CredentialLinkService.mark_used)
        # TODO: step 4: Answer with no-store headers; the password is in no log, address or reply (control step for AC-SEC-LGN-01-14). (uses NoStoreResponseUtil.apply, SetPasswordService.next_step)
        # TODO: step 5: Set-up: make a secret from the secure random source, hold it pending in the flow, answer once with the text and the otpauth address. (uses MfaEnrolmentService.start_setup, SecureTokenService.new_token, FlowValueService.hold_pending_secret, MfaEnrolmentService.build_otpauth_uri)
        # TODO: step 6: Register: check six digits; verify against the pending secret; a wrong code adds one to the counter. (uses MfaRegisterRequestSchema.validate_code, MfaService.verify_code, FailedAttemptService.register_failure)
        # TODO: step 7: In one unit of work store the encrypted secret, end earlier factors, create the session and end the flow. (uses UnitOfWork.run, MfaSecretCipher.encrypt, MfaFactorRepository.replace_factor, SessionIssueService.issue_session, FlowValueService.end)
        # TODO: step 8: Write the audit entries for password set and registration. (uses AuthAuditService.record_password_set, AuthAuditService.record_registration)
        raise NotImplementedError

    def next_step(self):
        """
        @method SetPasswordService.next_step
        @story US-LGN01-008
        """
        # TODO: A password or link value is in no response, log line or address; the set-password reply is not stored by the browser
        raise NotImplementedError

