"""
@file     libs/accounts/services/test_session_cookie_service.py
@module   Session and credentials
@description
  Unit tests of SessionCookieService; TC-SEC01-015-S02 (HttpOnly, Secure, SameSite=Strict, prefix, paths, max age).
  In plain words: the session cookies cannot be read by page scripts, go only over secure transport and are not sent on cross-site requests.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_session_cookie_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-04
"""
import pytest

from libs.accounts.services.session_cookie_service import SessionCookieService
from libs.accounts.services.session_service import ACCESS, REFRESH


class TestSessionCookieService:
    """
    @class TestSessionCookieService
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-04
    @owasp A07 AC-SEC-PLT-40
    In plain words: the unit tests of the cookie attributes (the security-suite case is TC-SEC01-015-S02).
    """

    def test_tc_sec01_015_s02(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: both cookies are HttpOnly, Secure, SameSite=Strict, carry the __Secure- prefix and a narrow path.
        """
        service = SessionCookieService()
        for kind in ("access", "refresh"):
            attrs = service.attributes(kind)
            assert attrs["httponly"] is True and attrs["secure"] is True and attrs["samesite"] == "strict"
            assert attrs["name"].startswith("__Secure-") and attrs["path"].startswith("/admin/v1")
        access, refresh = service.attributes("access"), service.attributes("refresh")
        assert (access["name"], access["path"], access["max_age"]) == ("__Secure-fdapi_access", "/admin/v1", 900)
        assert (refresh["name"], refresh["path"], refresh["max_age"]) == ("__Secure-fdapi_refresh", "/admin/v1/auth/refresh", 28800)

    def test_the_max_age_is_the_session_lifetime_of_each_value(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the cookie lives as long as the value it holds, no longer.
        """
        service = SessionCookieService()
        assert service.attributes("access")["max_age"] == int(ACCESS.total_seconds())
        assert service.attributes("refresh")["max_age"] == int(REFRESH.total_seconds())

    def test_the_two_cookies_differ_in_name_and_the_refresh_path_is_narrower(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the refresh value goes only to the refresh route.
        """
        service = SessionCookieService()
        access, refresh = service.attributes("access"), service.attributes("refresh")
        assert access["name"] != refresh["name"]
        assert refresh["path"].startswith(access["path"]) and len(refresh["path"]) > len(access["path"])
        assert "domain" not in access and "domain" not in refresh  # host-only cookie: no sub-domain gets it

    def test_a_changed_copy_does_not_change_the_next_answer(self):
        """
        @tc -
        @story US-SEC01-015
        """
        service = SessionCookieService()
        service.attributes("access")["httponly"] = False
        service.attributes("access")["samesite"] = "none"
        assert service.attributes("access")["httponly"] is True and service.attributes("access")["samesite"] == "strict"

    @pytest.mark.parametrize("kind", ["", "ACCESS", "session", None, 5, "access ", "admin"])
    def test_an_unknown_kind_is_refused(self, kind):
        """
        @tc -
        @story US-SEC01-015
        """
        with pytest.raises(ValueError):
            SessionCookieService().attributes(kind)

    def test_no_environment_can_switch_a_flag_off(self, monkeypatch):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the flags do not depend on a setting, so a mistaken setting cannot weaken them.
        """
        for value in ("development", "test", "production"):
            monkeypatch.setenv("ENVIRONMENT", value)
            attrs = SessionCookieService().attributes("refresh")
            assert (attrs["httponly"], attrs["secure"], attrs["samesite"]) == (True, True, "strict")
