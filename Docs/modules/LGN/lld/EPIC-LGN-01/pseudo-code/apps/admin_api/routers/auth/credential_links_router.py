"""
@file     apps/admin_api/routers/auth/credential_links_router.py
@module   Audit and logging
@description
  Invitation and reset links are created, checked and used once.
  In plain words: Invitation and reset links are created, checked and used once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/routers/auth/credential_links_router.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-01
@contract C-LGN01-06
"""

class credential_links_router:
    """
    @class credential_links_router
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-01
    @contract C-LGN01-06
    In plain words: Invitation and reset links are created, checked and used once.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-01 | C-LGN01-06
    """

    def check_link(self):
        """
        @method credential_links_router.check_link
        @story US-LGN01-007
        """
        # TODO: steps of credential_links_router.check_link as the LLD slice describes them
        raise NotImplementedError

class credential_links_router:
    """
    @class credential_links_router
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-01
    @contract C-LGN01-07
    In plain words: Person sets a new password from an invitation or an approved reset.
    @dependencies none
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-01 | C-LGN01-07
    """

    def set_password(self):
        """
        @method credential_links_router.set_password
        @story US-LGN01-008
        """
        # TODO: steps of credential_links_router.set_password as the LLD slice describes them
        raise NotImplementedError

class credential_links_router:
    """
    @class credential_links_router
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-01
    @contract C-LGN01-08, C-LGN01-09
    In plain words: Person registers the authenticator app and the first code signs them in.
    @dependencies none
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-01 | C-LGN01-08, C-LGN01-09
    """

    def start_mfa_setup(self):
        """
        @method credential_links_router.start_mfa_setup
        @story US-LGN01-009
        """
        # TODO: steps of credential_links_router.start_mfa_setup as the LLD slice describes them
        raise NotImplementedError

    def register_mfa(self):
        """
        @method credential_links_router.register_mfa
        @story US-LGN01-009
        """
        # TODO: steps of credential_links_router.register_mfa as the LLD slice describes them
        raise NotImplementedError

