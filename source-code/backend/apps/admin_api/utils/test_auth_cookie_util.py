"""
@file     apps/admin_api/utils/test_auth_cookie_util.py
@module   Access control
@description
  Tests of AuthCookieUtil.
  In plain words: flags, paths, ages, and that the step-one cookie is removed when the session starts.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-13
@contract -
"""
import pytest
from fastapi import Response

from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from libs.accounts.services.session_cookie_service import SessionCookieService


def _util():
    return AuthCookieUtil(SessionCookiePresenter(SessionCookieService()))


def _headers(response):
    return [v.decode() for k, v in response.raw_headers if k == b"set-cookie"]


class TestAuthCookieUtil:
    def test_step_one_cookie_flags_path_and_age(self):
        """@tc TC-LGN01-002-J01"""
        r = Response()
        _util().set_step_one(r, "abc")
        h = _headers(r)[0].lower()
        assert "__secure-fdapi_step1=abc" in h and "httponly" in h and "secure" in h and "samesite=strict" in h
        assert "path=/admin/v1/auth/code" in h and "max-age=300" in h and "domain" not in h

    def test_session_sets_both_cookies_and_drops_step_one(self):
        """@tc TC-LGN01-002-P01"""
        r = Response()
        _util().set_session(r, {"access": "a1", "refresh": "r1"})
        h = " | ".join(_headers(r)).lower()
        assert "__secure-fdapi_access=a1" in h and "__secure-fdapi_refresh=r1" in h
        assert 'fdapi_step1=""' in h or "fdapi_step1=;" in h

    def test_every_cookie_is_httponly_secure_strict(self):
        """@tc TC-LGN01-002-S03"""
        r = Response()
        u = _util()
        u.set_step_one(r, "s")
        u.set_session(r, {"access": "a", "refresh": "b"})
        u.set_flow(r, "/dashboard")
        for h in _headers(r):
            assert "httponly" in h.lower() and "secure" in h.lower() and "samesite=strict" in h.lower()

    def test_flow_cookie_keeps_the_return_path(self):
        """@tc TC-LGN01-002-P02"""
        r = Response()
        _util().set_flow(r, "/dashboard")
        assert "fdapi_flow=/dashboard" in _headers(r)[0] or "fdapi_flow=\"/dashboard\"" in _headers(r)[0]

    def test_clear_expires_session_and_flow(self):
        """@tc TC-LGN01-004-P01"""
        r = Response()
        _util().clear_session(r)
        h = " | ".join(_headers(r)).lower()
        assert h.count("max-age=0") == 3 and "fdapi_flow" in h

    @pytest.mark.parametrize("bad", ["", None, 5])
    def test_empty_value_is_refused(self, bad):
        """@tc TC-LGN01-002-S03"""
        with pytest.raises(ValueError):
            _util().set_step_one(Response(), bad)
