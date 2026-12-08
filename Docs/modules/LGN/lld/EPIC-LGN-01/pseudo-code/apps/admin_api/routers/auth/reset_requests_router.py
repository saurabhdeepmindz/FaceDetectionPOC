"""
@file     apps/admin_api/routers/auth/reset_requests_router.py
@module   Configuration and delivery
@description
  Person asks for an administrator-approved reset of the password or the app.
  In plain words: Person asks for an administrator-approved reset of the password or the app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/routers/auth/reset_requests_router.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-01
@contract C-LGN01-10
"""

class reset_requests_router:
    """
    @class reset_requests_router
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-01
    @contract C-LGN01-10
    In plain words: Person asks for an administrator-approved reset of the password or the app.
    @dependencies none
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-01 | C-LGN01-10
    """

    def request_reset(self):
        """
        @method reset_requests_router.request_reset
        @story US-LGN01-010
        """
        # TODO: steps of reset_requests_router.request_reset as the LLD slice describes them
        raise NotImplementedError

class reset_requests_router:
    """
    @class reset_requests_router
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-01
    @contract C-LGN01-11
    In plain words: Named approver approves a reset and the one-time link is sent.
    @dependencies none
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-01 | C-LGN01-11
    """

    def approve_reset(self):
        """
        @method reset_requests_router.approve_reset
        @story US-LGN01-011
        """
        # TODO: steps of reset_requests_router.approve_reset as the LLD slice describes them
        raise NotImplementedError

