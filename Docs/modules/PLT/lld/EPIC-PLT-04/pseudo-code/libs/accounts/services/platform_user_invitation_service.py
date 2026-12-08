"""
@file     libs/accounts/services/platform_user_invitation_service.py
@module   Input handling
@description
  Super Administrator: add a platform administrator and send the invitation.
  In plain words: Super Administrator: add a platform administrator and send the invitation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/services/platform_user_invitation_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-002
@subtask  ST-PLT04-002-BE-07
@contract C-PLT04-02, C-PLT04-03
"""

class PlatformUserInvitationService:
    """
    @class PlatformUserInvitationService
    @story US-PLT04-002
    @subtask ST-PLT04-002-BE-07
    @contract C-PLT04-02, C-PLT04-03
    @owasp A04 AC-SEC-PLT-08-06
    @owasp A04 AC-SEC-PLT-08-13
    In plain words: Super Administrator: add a platform administrator and send the invitation.
    @dependencies none
    Class RTM: US-PLT04-002 | ST-PLT04-002-BE-07 | C-PLT04-02, C-PLT04-03 | A04 AC-SEC-PLT-08-06; A04 AC-SEC-PLT-08-13
    """

    def add_user(self):
        """
        @method PlatformUserInvitationService.add_user
        @story US-PLT04-002
        """
        # TODO: step 1: Guard: Super Administrator only; Idempotency-Key checked (same key, same result) (uses Reuse PlatformRoleDependency, repeat protection (EPIC-SEC-01))
        # TODO: step 2: Validate name, e-mail, role (uses PlatformUserCreateSchema.validate_fields)
        # TODO: step 3: Refuse a used e-mail (case ignored; empty tenant counts as one value) (uses DatabaseUserRepository.find_platform_by_email)
        # TODO: step 4: Open one unit of work: create the user (Invite pending, second factor Not registered) (uses DatabaseUserRepository (add))
        # TODO: step 5: Issue the one-time invitation, only a hash stored, valid 7 days (uses InvitationIssuerPort.issue)
        # TODO: step 6: Write the audit entry (uses PlatformAuditRecorder.record_action)
        # TODO: step 7: Send the e-mail to the typed address; on failure undo all and answer 503 (uses InvitationMailService.send_invitation)
        # TODO: step 8: Commit and return the user without link or password (uses PlatformUserPresenter.present)
        raise NotImplementedError

    def resend_invitation(self):
        """
        @method PlatformUserInvitationService.resend_invitation
        @story US-PLT04-002
        """
        # TODO: A double click or retry of Send invitation makes one user; repeated resends are limited
        raise NotImplementedError

class PlatformUserInvitationService:
    """
    @class PlatformUserInvitationService
    @story US-PLT04-003
    @subtask ST-PLT04-003-BE-02
    @contract C-PLT04-03
    @owasp A04 AC-SEC-PLT-08-06
    @owasp A04 AC-SEC-PLT-08-13
    In plain words: Super Administrator: send the invitation again.
    @dependencies none
    Class RTM: US-PLT04-003 | ST-PLT04-003-BE-02 | C-PLT04-03 | A04 AC-SEC-PLT-08-06; A04 AC-SEC-PLT-08-13
    """

    def resend_invitation(self):
        """
        @method PlatformUserInvitationService.resend_invitation
        @story US-PLT04-003
        """
        # TODO: A double click or retry of Send invitation makes one user; repeated resends are limited
        raise NotImplementedError

