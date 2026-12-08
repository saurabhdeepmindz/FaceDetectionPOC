"""
@file     apps/admin_api/presenters/session_cookie_presenter.py
@module   Session and credentials
@description
  Session and credentials: session life, refresh rotation and cookies.
  In plain words: Session and credentials: session life, refresh rotation and cookies. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/presenters/session_cookie_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-05
"""

class SessionCookiePresenter:
    """
    @class SessionCookiePresenter
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-05
    In plain words: Session and credentials: session life, refresh rotation and cookies.
    @dependencies none
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-05 | no contract
    """

    def attach(self, response, session):
        """
        @method SessionCookiePresenter.attach
        @story US-SEC01-015
        """
        # TODO: steps of SessionCookiePresenter.attach as the LLD slice describes them
        raise NotImplementedError

    def clear(self, response):
        """
        @method SessionCookiePresenter.clear
        @story US-SEC01-015
        """
        # TODO: steps of SessionCookiePresenter.clear as the LLD slice describes them
        raise NotImplementedError

