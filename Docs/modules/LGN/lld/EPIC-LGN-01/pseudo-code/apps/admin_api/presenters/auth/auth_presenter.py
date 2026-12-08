"""
@file     apps/admin_api/presenters/auth/auth_presenter.py
@module   Access control
@description
  Administrator's username and password are checked (step 1).
  In plain words: Administrator's username and password are checked (step 1). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/presenters/auth/auth_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-03
@contract C-LGN01-01
"""

class AuthPresenter:
    """
    @class AuthPresenter
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-03
    @contract C-LGN01-01
    In plain words: Administrator's username and password are checked (step 1).
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-03 | C-LGN01-01
    """

    def present_step_one(self):
        """
        @method AuthPresenter.present_step_one
        @story US-LGN01-001
        """
        # TODO: steps of AuthPresenter.present_step_one as the LLD slice describes them
        raise NotImplementedError

    def present_failure(self):
        """
        @method AuthPresenter.present_failure
        @story US-LGN01-001
        """
        # TODO: steps of AuthPresenter.present_failure as the LLD slice describes them
        raise NotImplementedError

class AuthPresenter:
    """
    @class AuthPresenter
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-14
    @contract C-LGN01-02
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-14 | C-LGN01-02
    """

    def present_signed_in(self):
        """
        @method AuthPresenter.present_signed_in
        @story US-LGN01-002
        """
        # TODO: steps of AuthPresenter.present_signed_in as the LLD slice describes them
        raise NotImplementedError

class AuthPresenter:
    """
    @class AuthPresenter
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-05
    @contract C-LGN01-08
    In plain words: Person registers the authenticator app and the first code signs them in.
    @dependencies none
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-05 | C-LGN01-08
    """

    def present_mfa_setup(self):
        """
        @method AuthPresenter.present_mfa_setup
        @story US-LGN01-009
        """
        # TODO: steps of AuthPresenter.present_mfa_setup as the LLD slice describes them
        raise NotImplementedError

