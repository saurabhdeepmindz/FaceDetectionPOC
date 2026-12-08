"""
@file     tests/security/test_cookies.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-40 (TC-SEC01-015-S02, with S01 for the lifetime): what the browser is told about the session cookies.
  In plain words: the Set-Cookie lines say HttpOnly, Secure, SameSite=Strict, a narrow path and the right life; the values never reach the page or the body.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_cookies.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-06
"""
from pathlib import Path

from starlette.responses import JSONResponse

from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from libs.accounts.services.session_cookie_service import SessionCookieService

SESSION = {"access": "A" * 43, "refresh": "R" * 43}


def _issue():
    response = JSONResponse({"signed_in": True})
    SessionCookiePresenter(SessionCookieService()).attach(response, SESSION)
    return response


def _cookies(response) -> dict[str, str]:
    lines = [v.decode("latin-1") for k, v in response.raw_headers if k == b"set-cookie"]
    return {line.split("=", 1)[0]: line for line in lines}


class TestCookies:
    """
    @class TestCookies
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-06
    @owasp A07 AC-SEC-PLT-40
    In plain words: the security tests of the cookie flags (TC-SEC01-015-S02).
    """

    def test_session_cookies_are_httponly_secure_and_strict(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: page scripts cannot read them, they go only over secure transport, and they are not sent on cross-site requests.
        """
        cookies = _cookies(_issue())
        assert set(cookies) == {"__Secure-fdapi_access", "__Secure-fdapi_refresh"}
        for line in cookies.values():
            parts = [p.strip().lower() for p in line.split(";")]
            assert "httponly" in parts and "secure" in parts and "samesite=strict" in parts
            assert not any(p.startswith("domain=") for p in parts)  # host only
            assert not any(p in ("samesite=none", "samesite=lax") for p in parts)

    def test_paths_and_life_follow_the_lld(self):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015
        @ac AC-SEC01-015-01
        In plain words: the access cookie lives 15 minutes on /admin/v1; the refresh cookie 8 hours on its own route only.
        """
        cookies = _cookies(_issue())
        access, refresh = cookies["__Secure-fdapi_access"].lower(), cookies["__Secure-fdapi_refresh"].lower()
        assert "path=/admin/v1;" in access + ";" and "max-age=900" in access
        assert "path=/admin/v1/auth/refresh" in refresh and "max-age=28800" in refresh

    def test_the_values_are_in_the_cookies_only_and_not_in_the_body(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: the page never sees the session values: not in the body and not in any other header.
        """
        response = _issue()
        assert SESSION["access"] not in response.body.decode() and SESSION["refresh"] not in response.body.decode()
        others = [v.decode("latin-1") for k, v in response.raw_headers if k != b"set-cookie"]
        assert not any(SESSION["access"] in v or SESSION["refresh"] in v for v in others)

    def test_sign_out_expires_both_cookies_with_the_same_flags(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: removing a cookie uses the same name, path and flags, or the browser would keep it.
        """
        response = JSONResponse({"signed_out": True})
        SessionCookiePresenter(SessionCookieService()).clear(response)
        cookies = _cookies(response)
        assert set(cookies) == {"__Secure-fdapi_access", "__Secure-fdapi_refresh"}
        for line in cookies.values():
            lowered = line.lower()
            assert "max-age=0" in lowered and "httponly" in lowered and "secure" in lowered and "samesite=strict" in lowered

    def test_a_half_session_is_never_sent(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        """
        for broken in ({"access": "A" * 43}, {"refresh": "R" * 43}, {"access": "", "refresh": "R"}, {}):
            response = JSONResponse({})
            try:
                SessionCookiePresenter(SessionCookieService()).attach(response, broken)
            except ValueError:
                pass
            else:
                raise AssertionError("a half session was sent")
            assert not _cookies(response)

    def test_no_code_sets_a_session_cookie_by_hand(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: the only code in the apps that sets a cookie is the presenter, so no route can set a weaker one.
        """
        apps = Path(__file__).resolve().parents[2] / "apps"
        offenders = []
        for path in apps.rglob("*.py"):
            if path.name.startswith("test_") or "__pycache__" in path.parts:
                continue
            if "set_cookie(" in path.read_text(encoding="utf-8") and path.name != "session_cookie_presenter.py":
                offenders.append(str(path.relative_to(apps)))
        assert offenders == []
