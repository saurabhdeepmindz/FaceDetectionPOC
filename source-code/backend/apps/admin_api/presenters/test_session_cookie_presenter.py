"""
@file     apps/admin_api/presenters/test_session_cookie_presenter.py
@module   Session and credentials
@description
  Unit tests of the session cookie presenter.
  In plain words: both cookies are set with the flags of the cookie service, never in a body, and are cleared the same way.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/presenters/test_session_cookie_presenter.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-05
@owasp   A07 AC-SEC-PLT-40
"""
import pytest
from starlette.responses import JSONResponse

from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter

ATTRS = {
    "access": {"name": "__Secure-fdapi_access", "path": "/admin/v1", "max_age": 900, "secure": True, "httponly": True, "samesite": "strict"},
    "refresh": {"name": "__Secure-fdapi_refresh", "path": "/admin/v1/auth/refresh", "max_age": 28800, "secure": True, "httponly": True, "samesite": "strict"},
}


class FakeCookies:
    """Stand-in for SessionCookieService."""

    def __init__(self):
        self.asked = []

    def attributes(self, kind):
        self.asked.append(kind)
        return ATTRS[kind]


def _cookies(response):
    return [v.decode("latin-1") for k, v in response.raw_headers if k == b"set-cookie"]


class TestSessionCookiePresenter:
    """
    @class TestSessionCookiePresenter
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-05
    @owasp A07 AC-SEC-PLT-40
    In plain words: the tests of this piece (supporting, no TC id; the cookie security case is in tests/security/test_cookies.py).
    """

    def test_attach_sets_both_cookies_with_the_agreed_flags(self):
        """
        @tc -
        @story US-SEC01-015
        """
        response = JSONResponse({"ok": True})
        SessionCookiePresenter(FakeCookies()).attach(response, {"access": "A-token", "refresh": "R-token", "user_id": "u"})
        by_name = {c.split("=", 1)[0]: c for c in _cookies(response)}
        access, refresh = by_name["__Secure-fdapi_access"], by_name["__Secure-fdapi_refresh"]
        for cookie in (access, refresh):
            lowered = cookie.lower()
            assert "httponly" in lowered and "secure" in lowered and "samesite=strict" in lowered
        assert "Path=/admin/v1;" in access and "Max-Age=900" in access and "A-token" in access
        assert "Path=/admin/v1/auth/refresh" in refresh and "Max-Age=28800" in refresh and "R-token" in refresh

    def test_the_values_are_not_in_the_body(self):
        """
        @tc -
        @story US-SEC01-015
        """
        response = JSONResponse({"ok": True})
        SessionCookiePresenter(FakeCookies()).attach(response, {"access": "A-token", "refresh": "R-token"})
        assert b"A-token" not in response.body and b"R-token" not in response.body

    @pytest.mark.parametrize("session", [{}, {"access": "a"}, {"refresh": "r"}, {"access": "", "refresh": "r"}, {"access": None, "refresh": "r"}])
    def test_a_half_session_sets_nothing(self, session):
        """
        @tc -
        @story US-SEC01-015
        """
        response = JSONResponse({})
        with pytest.raises(ValueError):
            SessionCookiePresenter(FakeCookies()).attach(response, session)
        assert _cookies(response) == []

    def test_clear_expires_both_cookies_with_the_same_path_and_flags(self):
        """
        @tc -
        @story US-SEC01-015
        """
        response = JSONResponse({})
        SessionCookiePresenter(FakeCookies()).clear(response)
        cookies = _cookies(response)
        assert len(cookies) == 2
        for cookie, attrs in zip(sorted(cookies), sorted(ATTRS.values(), key=lambda a: a["name"]), strict=True):
            lowered = cookie.lower()
            assert cookie.startswith(attrs["name"] + '="";') or cookie.startswith(attrs["name"] + "=;")
            assert f"path={attrs['path']}".lower() in lowered and "max-age=0" in lowered
            assert "httponly" in lowered and "secure" in lowered and "samesite=strict" in lowered

    def test_the_cookie_service_is_asked_for_each_kind(self):
        """
        @tc -
        @story US-SEC01-015
        """
        cookies = FakeCookies()
        SessionCookiePresenter(cookies).attach(JSONResponse({}), {"access": "a", "refresh": "r"})
        assert cookies.asked == ["access", "refresh"]
