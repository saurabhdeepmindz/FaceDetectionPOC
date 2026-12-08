"""
@file     libs/accounts/services/invitation_mail_service.py
@module   Input handling
@description
  Super Administrator: add a platform administrator and send the invitation.
  In plain words: Super Administrator: add a platform administrator and send the invitation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/services/invitation_mail_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-002
@subtask  ST-PLT04-002-BE-08
@contract C-PLT04-02
"""

class InvitationMailService:
    """
    @class InvitationMailService
    @story US-PLT04-002
    @subtask ST-PLT04-002-BE-08
    @contract C-PLT04-02
    @owasp A10 AC-SEC-PLT-08-11
    @owasp A05 AC-SEC-PLT-08-11
    In plain words: Super Administrator: add a platform administrator and send the invitation.
    @dependencies none
    Class RTM: US-PLT04-002 | ST-PLT04-002-BE-08 | C-PLT04-02 | A10 AC-SEC-PLT-08-11; A05 AC-SEC-PLT-08-11
    """

    def send_invitation(self):
        """
        @method InvitationMailService.send_invitation
        @story US-PLT04-002
        """
        # TODO: The e-mail goes only to the typed address, with timeout and retries that wait longer and stop
        raise NotImplementedError

