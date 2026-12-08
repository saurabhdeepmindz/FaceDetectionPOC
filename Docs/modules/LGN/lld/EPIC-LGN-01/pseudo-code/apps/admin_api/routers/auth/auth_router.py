"""
@file     apps/admin_api/routers/auth/auth_router.py
@module   Access control
@description
  Administrator's username and password are checked (step 1).
  In plain words: Administrator's username and password are checked (step 1). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/routers/auth/auth_router.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-01
@contract C-LGN01-01
"""

class auth_router:
    """
    @class auth_router
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-01
    @contract C-LGN01-01
    In plain words: Administrator's username and password are checked (step 1).
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-01 | C-LGN01-01
    """

    def login(self):
        """
        @method auth_router.login
        @story US-LGN01-001
        """
        # TODO: steps of auth_router.login as the LLD slice describes them
        raise NotImplementedError

class auth_router:
    """
    @class auth_router
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-01
    @contract C-LGN01-02
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-01 | C-LGN01-02
    """

    def submit_code(self):
        """
        @method auth_router.submit_code
        @story US-LGN01-002
        """
        # TODO: steps of auth_router.submit_code as the LLD slice describes them
        raise NotImplementedError

class auth_router:
    """
    @class auth_router
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-01
    @contract C-LGN01-04, C-LGN01-05
    In plain words: Session is refreshed, ended after idle time and ended at sign-out.
    @dependencies none
    Class RTM: US-LGN01-004 | ST-LGN01-004-BE-01 | C-LGN01-04, C-LGN01-05
    """

    def refresh_session(self):
        """
        @method auth_router.refresh_session
        @story US-LGN01-004
        """
        # TODO: steps of auth_router.refresh_session as the LLD slice describes them
        raise NotImplementedError

    def logout(self):
        """
        @method auth_router.logout
        @story US-LGN01-004
        """
        # TODO: steps of auth_router.logout as the LLD slice describes them
        raise NotImplementedError

