"""
@file     tests/security/test_route_inventory_admin_api.py
@module   Access control
@description
  Security cases of the admin API guard.
  In plain words: every route is guarded or on the written list; step one alone, a failing store and a permission error all refuse.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-013
@subtask  ST-LGN01-013-BE-04
@contract -
"""
import uuid
from typing import Annotated

import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from apps.admin_api.dependencies.public_routes_dependency import PublicRouteList
from apps.admin_api.dependencies.session_dependency import SessionDependency
from apps.admin_api.main import create_app
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from config.security_settings import SecuritySettings
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.session_service import SessionService
from libs.common import (
    KIND_USER,
    FakeClock,
    ForbiddenException,
    Principal,
    RoleCode,
    SecureTokenService,
    UnauthorizedException,
)
from tests.api.auth_app_kit import AuthAppKit
from tests.security.helpers.memory_session_repository import MemorySessionRepository
from tests.security.helpers.route_inventory_helper import RouteInventoryHelper

pytestmark = pytest.mark.security
KEY = __import__('base64').urlsafe_b64encode(bytes(range(32))).decode()
ACCESS = "__Secure-fdapi_access"


class SessionBackedGuard:
    """The access guard over the real SessionService; a missing cookie, a bad one and any error are refusals."""

    def __init__(self, sessions, permission_error=False):
        self._sessions, self._permission_error = sessions, permission_error

    async def authorize_session(self, token, permission, route_tenant_id, request_ctx=None):
        if not token:
            raise UnauthorizedException("no session")
        row = await self._sessions.validate(token)
        if self._permission_error:
            raise ForbiddenException("permission")
        return Principal(KIND_USER, str(row.user_id), None, RoleCode.TENANT_ADMIN)


def _guarded_app(sessions, **kw) -> tuple[FastAPI, list]:
    ran: list = []
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    ErrorPresenter.register(app)
    dep = SessionDependency(SessionBackedGuard(sessions, **kw), "sites.read", cookie_name=ACCESS)

    @app.get("/admin/v1/sites")
    def sites(who: Annotated[Principal, Depends(dep)]):
        ran.append(who.subject_id)
        return {"ok": True}

    return app, ran


def _sessions(repo=None):
    return SessionService(repo or MemorySessionRepository(), SecureTokenService(), SessionTimePolicy(), FakeClock())


class TestRouteInventoryAdminApi:
    def test_every_route_guarded_or_listed(self):
        """@tc TC-LGN01-013-S01"""
        helper = RouteInventoryHelper()
        assert helper.unguarded(create_app(SecuritySettings(environment="test", docs_enabled=False)), PublicRouteList()) == []
        assert helper.unguarded(AuthAppKit().client.app, PublicRouteList()) == []
        full = create_app(SecuritySettings(environment="test", docs_enabled=False, audit_hmac_key="a" * 40, secret_cipher_key=KEY), factory=lambda: None)
        assert len(helper.list_routes(full)) > 8 and helper.unguarded(full, PublicRouteList()) == []
        app, _ = _guarded_app(_sessions())
        assert helper.unguarded(app, PublicRouteList()) == []

    def test_unlisted_route_fails_build(self):
        """@tc TC-LGN01-013-S02"""
        app, _ = _guarded_app(_sessions())

        @app.get("/admin/v1/forgotten")
        def forgotten():
            return {}

        found = RouteInventoryHelper().unguarded(app, PublicRouteList())
        assert [(r.method, r.path) for r in found] == [("GET", "/admin/v1/forgotten")]

    def test_step_one_only_refused(self):
        """@tc TC-LGN01-013-S01"""
        kit = AuthAppKit()
        kit.login()  # step 1 passed: only the step-one cookie exists
        app, ran = _guarded_app(kit.sessions)
        client = TestClient(app, base_url="https://testserver")
        client.cookies.set("__Secure-fdapi_step1", "something")
        assert client.get("/admin/v1/sites").status_code == 401 and ran == []

    def test_a_good_session_is_let_in(self):
        """@tc TC-LGN01-013-S01"""
        kit = AuthAppKit()
        made = __import__("asyncio").run(kit.sessions.create(uuid.uuid4()))
        app, ran = _guarded_app(kit.sessions)
        client = TestClient(app, base_url="https://testserver")
        client.cookies.set(ACCESS, made["access"])
        assert client.get("/admin/v1/sites").status_code == 200 and len(ran) == 1

    def test_session_store_down_refused(self):
        """@tc TC-LGN01-013-S02"""
        class Broken(MemorySessionRepository):
            async def get_by_access_hash(self, access_hash):
                raise ConnectionError("store down")
        app, ran = _guarded_app(_sessions(Broken()))
        client = TestClient(app, base_url="https://testserver", raise_server_exceptions=False)
        client.cookies.set(ACCESS, "any-value")
        r = client.get("/admin/v1/sites")
        assert r.status_code >= 400 and ran == [] and "store down" not in r.text

    def test_permission_error_refused(self):
        """@tc TC-LGN01-013-S01"""
        kit = AuthAppKit()
        made = __import__("asyncio").run(kit.sessions.create(uuid.uuid4()))
        app, ran = _guarded_app(kit.sessions, permission_error=True)
        client = TestClient(app, base_url="https://testserver")
        client.cookies.set(ACCESS, made["access"])
        assert client.get("/admin/v1/sites").status_code == 403 and ran == []
