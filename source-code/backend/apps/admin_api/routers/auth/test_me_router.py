"""
@file     apps/admin_api/routers/auth/test_me_router.py
@module   Session and credentials
@description
  Tests of me_router.
  In plain words: role names, no session, nothing else in the answer, not cached.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-021
@subtask  ST-LGN01-021-BE-09
"""
import pytest
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.auth.me_router import build_me_router, role_name
from libs.common import Principal, RoleCode, UnauthorizedException


def client(role=RoleCode.PLATFORM_SUPER_ADMIN, kind="user", signed_in=True):
    async def principal_of(request: Request):
        if not signed_in:
            raise UnauthorizedException("no session")
        return Principal(kind=kind, subject_id="u-1", tenant_id="t-1" if kind == "user" and role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER) else None, role=role)

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_me_router(principal_of))
    return TestClient(app)


class TestMeRouter:
    @pytest.mark.parametrize("role,name", [
        (RoleCode.PLATFORM_SUPER_ADMIN, "platform_super_admin"), (RoleCode.PLATFORM_SUPPORT, "platform_support"),
        (RoleCode.TENANT_ADMIN, "tenant_admin"), (RoleCode.VIEWER, "tenant_viewer")])
    def test_gives_the_role_name_the_console_knows(self, role, name):
        """@tc TC-LGN01-021-J01"""
        r = client(role).get("/admin/v1/auth/me")
        assert r.status_code == 200 and r.json() == {"role": name}

    def test_the_answer_holds_the_role_only_and_is_not_cached(self):
        """@tc TC-LGN01-021-P01"""
        r = client(RoleCode.TENANT_ADMIN).get("/admin/v1/auth/me")
        assert set(r.json()) == {"role"} and r.headers["cache-control"] == "no-store"

    def test_no_session_is_the_standard_401(self):
        """@tc TC-LGN01-021-E01"""
        r = client(signed_in=False).get("/admin/v1/auth/me")
        assert r.status_code == 401 and r.json()["error"]["code"] == "UNAUTHORIZED"

    def test_a_key_or_a_role_the_console_does_not_know_is_refused(self):
        """@tc TC-LGN01-021-E01"""
        assert client(RoleCode.VIEWER, kind="key").get("/admin/v1/auth/me").status_code == 401
        assert client(role=None).get("/admin/v1/auth/me").status_code == 401
        with pytest.raises(UnauthorizedException):
            role_name(99999)
        with pytest.raises(UnauthorizedException):
            role_name("x")

    def test_only_get_is_served(self):
        """@tc TC-LGN01-021-P01"""
        assert client().post("/admin/v1/auth/me").status_code == 405
