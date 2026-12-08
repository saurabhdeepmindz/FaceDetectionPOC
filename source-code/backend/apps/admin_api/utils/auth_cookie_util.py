"""
@file     apps/admin_api/utils/auth_cookie_util.py
@module   Access control
@description
  AuthCookieUtil: sets and clears the sign-in cookies (step one, session, flow).
  In plain words: every cookie is HttpOnly, Secure and SameSite=Strict with a fixed name, path and age; the session pair is set by the existing presenter so its flags live in one place.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/utils/auth_cookie_util.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-13
@contract C-LGN01-01, C-LGN01-02, C-LGN01-04
"""
from typing import Any

from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter

STEP_ONE = {"name": "__Secure-fdapi_step1", "path": "/admin/v1/auth/code", "max_age": 300}
FLOW = {"name": "__Secure-fdapi_flow", "path": "/admin/v1/auth", "max_age": 900}


class AuthCookieUtil:
    """
    @class AuthCookieUtil
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-13
    @contract C-LGN01-01, C-LGN01-02, C-LGN01-04
    In plain words: `set_step_one` (5 minutes, only the code page), `set_session` (access and refresh), `set_flow` (the safe return path), `clear_session`.
    @dependencies SessionCookiePresenter
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-13 | C-LGN01-01, C-LGN01-02, C-LGN01-04
    """

    def __init__(self, session_cookies: SessionCookiePresenter) -> None:
        self._session = session_cookies

    def set_step_one(self, response: Any, value: str) -> None:
        """
        @method AuthCookieUtil.set_step_one
        @story US-LGN01-002
        The one-time step-one value; it is sent only to the code-check path and lives 5 minutes.
        """
        self._set(response, STEP_ONE, value)

    def set_session(self, response: Any, session: dict[str, Any]) -> None:
        """
        @method AuthCookieUtil.set_session
        @story US-LGN01-002
        Sets the access and refresh cookies and removes the step-one cookie (it is used up).
        """
        self._session.attach(response, session)
        response.delete_cookie(key=STEP_ONE["name"], path=STEP_ONE["path"], secure=True, httponly=True, samesite="strict")

    def set_flow(self, response: Any, return_path: str) -> None:
        """
        @method AuthCookieUtil.set_flow
        @story US-LGN01-002
        Keeps the return path (already checked by ReturnPathPolicy) for the length of one sign-in.
        """
        self._set(response, FLOW, return_path)

    def clear_session(self, response: Any) -> None:
        """
        @method AuthCookieUtil.clear_session
        @story US-LGN01-002
        Expires the session pair and the flow cookie.
        """
        self._session.clear(response)
        response.delete_cookie(key=FLOW["name"], path=FLOW["path"], secure=True, httponly=True, samesite="strict")

    def _set(self, response: Any, spec: dict, value: str) -> None:
        if not isinstance(value, str) or not value:
            raise ValueError("cookie value missing")
        self._session.set_plain(response, spec["name"], value, spec["path"], spec["max_age"])
