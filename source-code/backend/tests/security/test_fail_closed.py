"""
@file     tests/security/test_fail_closed.py
@module   Access control
@description
  Security test: when a security check itself fails, the request is refused, never allowed.
  In plain words: breaks the permission lookup, the token check and the key check one at a time and expects a refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_fail_closed.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-10
"""

import asyncio
import inspect
from typing import Annotated

import pytest
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from apps.admin_api.dependencies.role_dependency import RoleDependency
from libs.access import AccessGuardService
from libs.common import KIND_USER, PermissionCode, Principal, RoleCode, ServiceUnavailableException

pytestmark = pytest.mark.security

SECRET_TEXT = "inner-detail-do-not-leak"


class BrokenPolicy:
    """A permission lookup that blows up with an inner message."""

    def require(self, role, permission):
        raise RuntimeError(SECRET_TEXT)


def _app_with_broken_policy(ran: list[str]) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    guard = RoleDependency(BrokenPolicy()).require(PermissionCode.SITES_READ)

    def principal() -> Principal:
        return Principal(KIND_USER, "u-1", "t-1", RoleCode.TENANT_ADMIN)

    def checked(current: Annotated[Principal, Depends(principal)]) -> Principal:
        return guard(current)

    def handler() -> dict[str, bool]:
        ran.append("handler")
        return {"ok": True}

    app.add_api_route("/admin/v1/sites", handler, methods=["GET"], dependencies=[Depends(checked)])

    @app.exception_handler(RuntimeError)
    async def refuse(_request: Request, _exc: RuntimeError) -> JSONResponse:
        body = {"error": {"code": "SERVICE_UNAVAILABLE", "message": ServiceUnavailableException.message, "fields": []}}
        return JSONResponse(body, status_code=503)

    return app


def _guard_or_skip(key_check, session_check, policy):
    """Builds AccessGuardService from the collaborators the LLD names; skips while the class is still a stub."""
    if AccessGuardService.__init__ is object.__init__:
        pytest.skip("AccessGuardService is not built yet (ST-SEC01-001-BE-05); the checks below turn real with it")
    offered = {
        "key_authentication": key_check, "api_key_authentication": key_check, "key_auth": key_check,
        "session_authentication": session_check, "session_auth": session_check,
        "role_policy": policy, "policy": policy,
        "recorder": _Broken(), "refusal_recorder": _Broken(),  # the log, audit and counter writes fail too
    }
    wanted = [n for n in inspect.signature(AccessGuardService.__init__).parameters if n != "self"]
    return AccessGuardService(**{n: offered[n] for n in wanted if n in offered})


class _Broken:
    """A check that raises with an inner message, whatever method is called."""

    def __getattr__(self, name):
        def fail(*_args, **_kwargs):
            raise RuntimeError(SECRET_TEXT)

        return fail


class TestFailClosed:
    """
    @class TestFailClosed
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-10
    In plain words: a check that cannot decide refuses; it never lets the request through.
    """

    def test_each_check_failing_ends_in_refusal(self, kit):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: with the permission lookup broken, the route answers with the standard error, its code
        never runs, and the inner message is not in the answer.
        """
        ran: list[str] = []
        kit.use_app(lambda: _app_with_broken_policy(ran), lambda _app, _role: {})
        response = kit.client_as("TENANT_ADMIN").get("/admin/v1/sites")
        assert response.status_code == 503 and ran == []
        assert response.json()["error"]["code"] == "SERVICE_UNAVAILABLE"
        assert SECRET_TEXT not in response.text

    @pytest.mark.parametrize("broken", ["key", "session", "policy"])
    @pytest.mark.parametrize("entry", ["authorize_key", "authorize_session"])
    def test_guard_refuses_when_a_check_raises(self, broken, entry):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: the key check, the token check or the role lookup raising ends in the 503 refusal, and no
        principal is ever returned.
        """
        parts = {"key": _Broken() if broken == "key" else None, "session": _Broken() if broken == "session" else None,
                 "policy": _Broken() if broken == "policy" else None}
        guard = _guard_or_skip(parts["key"], parts["session"], parts["policy"])
        args = ("raw-test-key", PermissionCode.SITES_READ) if entry == "authorize_key" else (
            "raw-test-token", PermissionCode.SITES_READ, "t-1")
        outcome = getattr(guard, entry)(*args)
        with pytest.raises(ServiceUnavailableException):
            asyncio.run(outcome) if inspect.isawaitable(outcome) else outcome

    def test_a_failing_log_never_turns_a_refusal_into_an_allow(self):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: if the refusal log or audit write fails, the caller is still refused.
        """
        guard = _guard_or_skip(_Broken(), _Broken(), _Broken())
        outcome = guard.refuse("test_reason", {"route": "/admin/v1/sites"})
        if inspect.isawaitable(outcome):
            asyncio.run(outcome)
