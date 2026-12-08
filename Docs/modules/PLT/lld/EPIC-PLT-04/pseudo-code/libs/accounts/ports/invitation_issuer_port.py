"""
@file     libs/accounts/ports/invitation_issuer_port.py
@module   Platform security
@description
  Super Administrator: add a platform administrator and send the invitation.
  In plain words: Super Administrator: add a platform administrator and send the invitation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/ports/invitation_issuer_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-002
@subtask  ST-PLT04-002-BE-01
@contract C-PLT04-02
"""

class InvitationIssuerPort:
    """
    @class InvitationIssuerPort
    @story US-PLT04-002
    @subtask ST-PLT04-002-BE-01
    @contract C-PLT04-02
    @owasp A07 AC-SEC-PLT-08-07
    In plain words: Super Administrator: add a platform administrator and send the invitation.
    @dependencies none
    Class RTM: US-PLT04-002 | ST-PLT04-002-BE-01 | C-PLT04-02 | A07 AC-SEC-PLT-08-07
    """

    def issue(self):
        """
        @method InvitationIssuerPort.issue
        @story US-PLT04-002
        """
        # TODO: Invitation is one-time, unguessable, expires, works only for the invited account (hash stored)
        raise NotImplementedError

    def cancel_open(self):
        """
        @method InvitationIssuerPort.cancel_open
        @story US-PLT04-002
        """
        # TODO: Invitation is one-time, unguessable, expires, works only for the invited account (hash stored)
        raise NotImplementedError

