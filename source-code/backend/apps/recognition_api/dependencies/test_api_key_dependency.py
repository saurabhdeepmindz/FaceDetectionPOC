"""
@file     apps/recognition_api/dependencies/test_api_key_dependency.py
@module   Access control
@description
  ApiKeyDependency: reads X-API-Key and makes one call to the access guard.
  In plain words: the route gets the key's principal, or the refusal the guard raised; the handler never runs on refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/test_api_key_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-08
"""

from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.api_key_dependency import ApiKeyDependency
from libs.common import KIND_KEY, Principal, UnauthorizedException


class FakeGuard:
    """Access guard stand-in: records the call and returns a key principal for the one good key."""

    def __init__(self):
        self.calls = []

    async def authorize_key(self, raw_key, permission, request_ctx=None):
        self.calls.append((raw_key, str(permission), request_ctx))
        if raw_key != "good.key":
            raise UnauthorizedException("key refused")
        return Principal(KIND_KEY, "good", "t-1", scopes=frozenset({"recognize"}))


def _client(guard, ran):
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    dep = ApiKeyDependency(guard, "recognize")

    @app.get("/v1/faces/{face_id}")
    def handler(face_id: str, principal: Annotated[Principal, Depends(dep)]):
        ran.append(face_id)
        return {"tenant": principal.tenant_id}

    @app.exception_handler(UnauthorizedException)
    async def refuse(_request: Request, exc: UnauthorizedException):
        return JSONResponse({"error": {"code": exc.code, "message": exc.message, "fields": []}}, status_code=401)

    return TestClient(app)


class TestApiKeyDependency:
    """
    @class TestApiKeyDependency
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-08
    In plain words: the route guard of the device API; one header in, one guard call, a principal or a refusal out.
    """

    def test_good_key_reaches_the_handler_with_the_principal(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the header value goes to the guard once, with the permission and the route template.
        """
        guard, ran = FakeGuard(), []
        response = _client(guard, ran).get("/v1/faces/f1", headers={"X-API-Key": "good.key"})
        assert response.status_code == 200 and response.json() == {"tenant": "t-1"} and ran == ["f1"]
        assert len(guard.calls) == 1
        raw, permission, ctx = guard.calls[0]
        assert (raw, permission) == ("good.key", "recognize") and ctx["route"] == "/v1/faces/{face_id}"

    def test_missing_or_wrong_key_is_refused_and_handler_does_not_run(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: with no header, or a wrong one, the answer is 401 and the handler never runs.
        """
        guard, ran = FakeGuard(), []
        client = _client(guard, ran)
        assert client.get("/v1/faces/f1").status_code == 401
        assert client.get("/v1/faces/f1", headers={"X-API-Key": "bad.key"}).status_code == 401
        assert ran == [] and guard.calls[0][0] is None

    def test_carries_the_guard_mark(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the route inventory can see this dependency as a guard.
        """
        assert ApiKeyDependency(FakeGuard(), "recognize").is_access_guard is True
