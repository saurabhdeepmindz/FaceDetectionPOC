"""
@file     apps/admin_api/routers/auth/test_auth_router.py
@module   Access control
@description
  Tests of the auth routes (login and code).
  In plain words: the two steps over HTTP: cookies, bodies, statuses.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001, US-LGN01-002
@subtask  ST-LGN01-001-BE-01
@contract -
"""
from tests.api.auth_app_kit import WRONG, AuthAppKit


def _setcookies(response):
    return [v.decode().lower() for k, v in response.headers.raw if k == b"set-cookie"]


class TestAuthRouter:
    def test_login_right_pair_sets_only_the_step_one_cookie(self):
        """@tc TC-LGN01-001-J01"""
        k = AuthAppKit()
        r = k.login()
        cookies = _setcookies(r)
        assert r.status_code == 200 and r.json() == {"mfa_required": True}
        assert len(cookies) == 1 and "fdapi_step1=" in cookies[0] and "path=/admin/v1/auth/code" in cookies[0]
        assert "httponly" in cookies[0] and "secure" in cookies[0] and not k.sessions_repo.rows

    def test_login_wrong_pair_is_401_with_attempts_left(self):
        """@tc TC-LGN01-001-P01"""
        k = AuthAppKit()
        r = k.login(password=WRONG)
        assert r.status_code == 401 and r.json()["code"] == "INVALID_CREDENTIALS" and r.json()["attempts_left"] == 4 and not _setcookies(r)

    def test_login_bad_type_is_400_and_names_the_field(self):
        """@tc TC-LGN01-001-S03"""
        k = AuthAppKit()
        r = k.client.post("/admin/v1/auth/login", json={"username": 7, "password": "x"})
        assert r.status_code == 400 and "username" in r.text

    def test_two_steps_give_a_session_and_the_landing_page(self):
        """@tc TC-LGN01-002-J01"""
        k = AuthAppKit()
        k.login()
        r = k.submit()
        cookies = " | ".join(_setcookies(r))
        assert r.status_code == 200 and r.json()["role"] == "tenant_admin" and r.json()["redirect_to"].startswith("/")
        assert "__secure-fdapi_access=" in cookies and "__secure-fdapi_refresh=" in cookies
        assert len(k.sessions_repo.rows) == 1

    def test_code_without_step_one_is_401(self):
        """@tc TC-LGN01-002-J02"""
        k = AuthAppKit()
        r = k.submit()
        assert r.status_code == 401 and not k.sessions_repo.rows

    def test_wrong_code_is_401_invalid_code(self):
        """@tc TC-LGN01-002-P02"""
        k = AuthAppKit()
        k.login()
        r = k.submit("000000" if k.code() != "000000" else "111111")
        assert r.status_code == 401 and r.json()["code"] == "INVALID_CODE" and r.json()["attempts_left"] == 4

    def test_bad_code_shape_is_400(self):
        """@tc TC-LGN01-002-S05"""
        k = AuthAppKit()
        k.login()
        assert k.submit("12ab56").status_code == 400
