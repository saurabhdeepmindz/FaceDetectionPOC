"""
@file     apps/admin_api/presenters/session_cookie_presenter.py
@module   Session and credentials
@description
  Puts the session cookies on a response and clears them again; the cookie attributes come from the cookie service.
  In plain words: the access and refresh values travel only in HttpOnly cookies, never in a body.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/presenters/session_cookie_presenter.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-05
@owasp   A07 AC-SEC-PLT-40
"""
from typing import Any

KINDS = ("access", "refresh")


class SessionCookiePresenter:
    """
    @class SessionCookiePresenter
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-05
    @owasp A07 AC-SEC-PLT-40
    In plain words: `attach` sets the two cookies, `clear` removes them; the attributes (name, path, max age,
    HttpOnly, Secure, SameSite) are asked of the cookie service for each kind, so they are set in one place.
    @dependencies SessionCookieService (injected)
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-05 | no contract | A07 AC-SEC-PLT-40
    """

    def __init__(self, cookies: Any) -> None:
        self._cookies = cookies

    def attach(self, response: Any, session: dict[str, Any]) -> None:
        """
        @method SessionCookiePresenter.attach
        @story US-SEC01-015
        Sets the access and the refresh cookie from `session["access"]` and `session["refresh"]`. A missing
        value is an error (a half session is never sent).
        """
        values = {kind: session.get(kind) for kind in KINDS}
        if not all(isinstance(v, str) and v for v in values.values()):
            raise ValueError("session values missing")
        for kind in KINDS:
            attrs = self._cookies.attributes(kind)
            response.set_cookie(
                key=attrs["name"], value=values[kind], max_age=attrs["max_age"], path=attrs["path"],
                secure=attrs["secure"], httponly=attrs["httponly"], samesite=attrs["samesite"],
            )

    def set_plain(self, response: Any, name: str, value: str, path: str, max_age: int) -> None:
        """
        @method SessionCookiePresenter.set_plain
        @story US-LGN01-002
        Sets one short-lived sign-in cookie (step one, flow) with the same fixed flags: HttpOnly, Secure, SameSite=Strict.
        """
        response.set_cookie(key=name, value=value, max_age=max_age, path=path, secure=True, httponly=True, samesite="strict")

    def clear(self, response: Any) -> None:
        """
        @method SessionCookiePresenter.clear
        @story US-SEC01-015
        Expires both cookies with the same name, path and flags they were set with.
        """
        for kind in KINDS:
            attrs = self._cookies.attributes(kind)
            response.delete_cookie(
                key=attrs["name"], path=attrs["path"], secure=attrs["secure"], httponly=attrs["httponly"], samesite=attrs["samesite"]
            )
