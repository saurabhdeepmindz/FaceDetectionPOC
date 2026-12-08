"""
@file     libs/accounts/services/invitation_service.py
@module   Input handling
@description
  expires_at [security].
  In plain words: expires_at [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/services/invitation_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-08
@contract C-TEN09-02
"""

class InvitationService:
    """
    @class InvitationService
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-08
    @contract C-TEN09-02
    @owasp A07 AC-SEC-TEN-16-08
    In plain words: expires_at [security].
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-08 | C-TEN09-02 | A07 AC-SEC-TEN-16-08
    """

    def create_invitation(self):
        """
        @method InvitationService.create_invitation
        @story US-TEN09-002
        """
        # TODO: The link is random and long, only its hash is stored, compared by hash, written to no log
        raise NotImplementedError

    def replace_invitation(self):
        """
        @method InvitationService.replace_invitation
        @story US-TEN09-002
        """
        # TODO: The link is random and long, only its hash is stored, compared by hash, written to no log
        raise NotImplementedError

    def cancel(self):
        """
        @method InvitationService.cancel
        @story US-TEN09-002
        """
        # TODO: The link is random and long, only its hash is stored, compared by hash, written to no log
        raise NotImplementedError

class InvitationService:
    """
    @class InvitationService
    @story US-TEN09-003
    @subtask ST-TEN09-003-BE-02
    @contract C-TEN09-03
    @owasp A07 AC-SEC-TEN-16-08
    In plain words: Send an invitation again.
    @dependencies none
    Class RTM: US-TEN09-003 | ST-TEN09-003-BE-02 | C-TEN09-03 | A07 AC-SEC-TEN-16-08
    """

    def replace_invitation(self):
        """
        @method InvitationService.replace_invitation
        @story US-TEN09-003
        """
        # TODO: The link is random and long, only its hash is stored, compared by hash, written to no log
        raise NotImplementedError

class InvitationService:
    """
    @class InvitationService
    @story US-TEN09-004
    @subtask ST-TEN09-004-BE-02
    @contract C-TEN09-04
    @owasp A07 AC-SEC-TEN-16-08
    In plain words: Cancel an invitation.
    @dependencies none
    Class RTM: US-TEN09-004 | ST-TEN09-004-BE-02 | C-TEN09-04 | A07 AC-SEC-TEN-16-08
    """

    def cancel(self):
        """
        @method InvitationService.cancel
        @story US-TEN09-004
        """
        # TODO: The link is random and long, only its hash is stored, compared by hash, written to no log
        raise NotImplementedError

