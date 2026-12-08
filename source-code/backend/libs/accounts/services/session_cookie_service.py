"""
@file     libs/accounts/services/session_cookie_service.py
@module   Session and credentials
@description
  Says how each session cookie is set: name with the __Secure- prefix, path, max age, HttpOnly, Secure, SameSite=Strict.
  In plain words: one place decides the cookie flags; no setting can turn one off.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/session_cookie_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-04
@owasp   A07 AC-SEC-PLT-40
"""
from libs.accounts.services.session_service import ACCESS, REFRESH

_COOKIES = {
    "access": {"name": "__Secure-fdapi_access", "path": "/admin/v1", "max_age": int(ACCESS.total_seconds())},
    "refresh": {"name": "__Secure-fdapi_refresh", "path": "/admin/v1/auth/refresh", "max_age": int(REFRESH.total_seconds())},
}


class SessionCookieService:
    """
    @class SessionCookieService
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-04
    @owasp A07 AC-SEC-PLT-40
    In plain words: returns HttpOnly, Secure, SameSite=Strict, path and max age for the access and refresh cookies.
    @dependencies none (the flags are fixed on purpose: a setting cannot weaken them)
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-04 | no contract | A07 AC-SEC-PLT-40
    """

    def attributes(self, kind: str) -> dict:
        """
        @method SessionCookieService.attributes
        @story US-SEC01-015
        Returns a new dictionary: name, path, max_age, secure, httponly, samesite. No domain is set, so only this
        host gets the cookie. An unknown kind raises ValueError.
        """
        if not isinstance(kind, str) or kind not in _COOKIES:
            raise ValueError("kind must be 'access' or 'refresh'")
        return {**_COOKIES[kind], "secure": True, "httponly": True, "samesite": "strict"}
