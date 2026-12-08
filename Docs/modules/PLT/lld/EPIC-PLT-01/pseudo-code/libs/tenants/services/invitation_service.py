"""
@file     libs/tenants/services/invitation_service.py
@module   Input handling
@description
  First administrator's invitation is sent and can be sent again.
  In plain words: First administrator's invitation is sent and can be sent again. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/invitation_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-01
@contract C-PLT01-06
"""

class InvitationService:
    """
    @class InvitationService
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-01
    @contract C-PLT01-06
    @owasp A05 AC-SEC-PLT-05-08
    In plain words: First administrator's invitation is sent and can be sent again.
    @dependencies none
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-01 | C-PLT01-06 | A05 AC-SEC-PLT-05-08
    """

    def send_first_admin_invitation(self):
        """
        @method InvitationService.send_first_admin_invitation
        @story US-PLT01-003
        """
        # TODO: step 1: Ask the account side to cancel open links and make one new one-time link for the first administrator (control step for AC-SEC-PLT-05-06). (uses FirstAdminPort.cancel_open_invitations, FirstAdminPort.issue_invitation, CredentialLinkService.create_invitation)
        # TODO: step 2: The mail goes to the address held on the account, line breaks removed, through the shared sender with a time limit and a limited number of growing retries (control step for AC-SEC-PLT-05-08). (uses InvitationMailService.send_link)
        # TODO: step 3: Record `invitation_sent`; on failure answer with a clear result without internal detail. (uses InvitationService.send_first_admin_invitation)
        # TODO: step 4: Resend: refuse with ALREADY_ACCEPTED when the password was already set. (uses FirstAdminPort.invitation_state, InvitationAlreadyAcceptedException)
        raise NotImplementedError

    def resend(self):
        """
        @method InvitationService.resend
        @story US-PLT01-003
        """
        # TODO: A slow or failing mail service ends in a clear result without internal detail
        raise NotImplementedError

