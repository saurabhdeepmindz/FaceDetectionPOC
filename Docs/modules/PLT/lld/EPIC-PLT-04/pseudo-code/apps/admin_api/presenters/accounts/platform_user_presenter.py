"""
@file     apps/admin_api/presenters/accounts/platform_user_presenter.py
@module   Access control
@description
  Super Administrator: list platform administrators with role, second factor and state.
  In plain words: Super Administrator: list platform administrators with role, second factor and state. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/apps/admin_api/presenters/accounts/platform_user_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-001
@subtask  ST-PLT04-001-BE-08
@contract C-PLT04-01
"""

class PlatformUserPresenter:
    """
    @class PlatformUserPresenter
    @story US-PLT04-001
    @subtask ST-PLT04-001-BE-08
    @contract C-PLT04-01
    @owasp A02 AC-SEC-PLT-08-07
    @owasp A02 AC-SEC-PLT-08-09
    In plain words: Super Administrator: list platform administrators with role, second factor and state.
    @dependencies none
    Class RTM: US-PLT04-001 | ST-PLT04-001-BE-08 | C-PLT04-01 | A02 AC-SEC-PLT-08-07; A02 AC-SEC-PLT-08-09
    """

    def present(self):
        """
        @method PlatformUserPresenter.present
        @story US-PLT04-001
        """
        # TODO: Nobody, including the Super Administrator, sees the link or sets another password; the reply never carries it
        raise NotImplementedError

    def present_list(self):
        """
        @method PlatformUserPresenter.present_list
        @story US-PLT04-001
        """
        # TODO: Nobody, including the Super Administrator, sees the link or sets another password; the reply never carries it
        raise NotImplementedError

