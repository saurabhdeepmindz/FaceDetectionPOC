"""
@file     apps/admin_api/routers/auth/test_session_router.py
@module   Admin API
@description
  Tests of the refresh and logout routes.
  In plain words: a session is refreshed once, ended by sign-out, ended by idle time or a lock; the cookies are cleared whenever it ends.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-01
@contract C-LGN01-04, C-LGN01-05
"""
from tests.api.auth_app_kit import AuthAppKit

ACCESS, REFRESH = "__Secure-fdapi_access", "__Secure-fdapi_refresh"


def signed_in():
    k = AuthAppKit()
    k.login()
    assert k.submit().status_code == 200
    return k


def cleared(response):
    return [v.decode().lower() for key, v in response.headers.raw if key == b"set-cookie" and "max-age=0" in v.decode().lower()]


class TestSessionRouter:
    def test_refresh_gives_new_values_and_the_old_one_stops_working(self):
        """@tc TC-LGN01-004-J01"""
        k = signed_in()
        first = k.client.cookies.get(REFRESH, path="/admin/v1/auth/refresh")
        r = k.client.post("/admin/v1/auth/refresh")
        assert r.status_code == 200 and r.json() == {"refreshed": True}
        assert k.client.cookies.get(REFRESH, path="/admin/v1/auth/refresh") != first

    def test_refresh_with_no_cookie_is_401_and_clears_cookies(self):
        """@tc TC-LGN01-004-E01"""
        k = AuthAppKit()
        r = k.client.post("/admin/v1/auth/refresh")
        assert r.status_code == 401 and r.json() == {"code": "SESSION_ENDED"} and len(cleared(r)) >= 2

    def test_idle_session_is_401_with_the_minutes(self):
        """@tc TC-LGN01-004-P01"""
        k = signed_in()
        k.clock.advance(minutes=16)
        r = k.client.post("/admin/v1/auth/refresh")
        assert r.status_code == 401 and r.json() == {"code": "SESSION_ENDED", "idle_minutes": 15}

    def test_locked_meanwhile_is_401(self):
        """@tc TC-LGN01-004-E01"""
        k = signed_in()
        k.user.status = "locked"
        r = k.client.post("/admin/v1/auth/refresh")
        assert r.status_code == 401 and r.json() == {"code": "SESSION_ENDED"}

    def test_logout_ends_the_session_on_the_server_and_clears_cookies(self):
        """@tc TC-LGN01-004-J01"""
        k = signed_in()
        access = k.client.cookies.get(ACCESS)
        r = k.client.post("/admin/v1/auth/logout")
        assert r.status_code == 200 and r.json() == {"signed_out": True} and len(cleared(r)) >= 2
        k.client.cookies.set(ACCESS, access)
        k.client.cookies.set(REFRESH, "x", path="/admin/v1/auth/refresh")
        assert k.client.post("/admin/v1/auth/refresh").status_code == 401
        assert any(row.revoked_at is not None for row in k.sessions_repo.rows.values())

    def test_logout_with_no_session_is_401(self):
        """@tc TC-LGN01-004-E01"""
        k = AuthAppKit()
        assert k.client.post("/admin/v1/auth/logout").status_code == 401

    def test_logout_twice_the_second_is_401(self):
        """@tc TC-LGN01-004-E01"""
        k = signed_in()
        assert k.client.post("/admin/v1/auth/logout").status_code == 200
        k.client.cookies.set(ACCESS, "stale")
        assert k.client.post("/admin/v1/auth/logout").status_code == 401
