"""
@file     libs/accounts/services/credential_link_service.py
@module   Audit and logging
@description
  Invitation and reset links are created, checked and used once.
  In plain words: Invitation and reset links are created, checked and used once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/credential_link_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-03
@contract C-LGN01-06
"""

class CredentialLinkService:
    """
    @class CredentialLinkService
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-03
    @contract C-LGN01-06
    @owasp A02 AC-SEC-LGN-01-07
    In plain words: Invitation and reset links are created, checked and used once.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-03 | C-LGN01-06 | A02 AC-SEC-LGN-01-07
    """

    def create_invitation(self):
        """
        @method CredentialLinkService.create_invitation
        @story US-LGN01-007
        """
        # TODO: A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it
        raise NotImplementedError

    def create_reset_link(self):
        """
        @method CredentialLinkService.create_reset_link
        @story US-LGN01-007
        """
        # TODO: A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it
        raise NotImplementedError

    def cancel_open_links(self):
        """
        @method CredentialLinkService.cancel_open_links
        @story US-LGN01-007
        """
        # TODO: A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it
        raise NotImplementedError

    def mark_used(self):
        """
        @method CredentialLinkService.mark_used
        @story US-LGN01-007
        """
        # TODO: A link is stored as a hash only and the value is drawn from the secure random source; the Super Administrator never sees it
        raise NotImplementedError

