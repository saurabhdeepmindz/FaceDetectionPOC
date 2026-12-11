"""
@file     apps/recognition_api/dependencies/test_signed_request_dependency.py
@module   Access control
@description
  The route guard accepts a signed call as well as a key.
  In plain words: a call with X-Signature goes to the signed check and needs the recognise scope; a call with only a key still goes the old way; a refusal is recorded.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none (R121)
@lld-synced v0.1
@status   built
@story    US-API10-009
@subtask  ST-API10-009-BE-02
"""
from datetime import UTC, datetime
from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.api_key_dependency import ApiKeyDependency
from libs.common import KIND_KEY, ForbiddenException, Principal, UnauthorizedException
from libs.devices import DeviceSigningService

KEY_ID = "fdd_abcDEF123"


class Clock:
    def now_utc(self):
        return datetime.now(UTC)


class Lookup:
    async def find_by_key_id(self, key_id):
        return {"key_hash": "x", "tenant_id": "t-9", "status": "active", "scopes": ["recognize"]} if key_id == KEY_ID else None


class KeyGuard:
    async def authorize_key(self, raw_key, permission, request_ctx=None):
        if raw_key != "good.key":
            raise UnauthorizedException("key refused")
        return Principal(KIND_KEY, "good", "t-1", scopes=frozenset({"recognize"}))


def _client(permission="recognize", refused=None):
    service = DeviceSigningService(b"k" * 32, Lookup(), Clock())

    async def refuse(reason, ctx):
        refused.append(reason)

    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    dep = ApiKeyDependency(KeyGuard(), permission, service, refuse)

    @app.post("/v1/faces/verify")
    def handler(principal: Annotated[Principal, Depends(dep)]):
        return {"tenant": principal.tenant_id}

    @app.exception_handler(UnauthorizedException)
    async def unauthorized(_r: Request, exc: UnauthorizedException):
        return JSONResponse({"error": {"code": exc.code}}, status_code=401)

    @app.exception_handler(ForbiddenException)
    async def forbidden(_r: Request, exc: ForbiddenException):
        return JSONResponse({"error": {"code": exc.code}}, status_code=403)

    return TestClient(app), service


def _headers(service, body=b'{"a":1}', stamp=None):
    stamp = stamp or int(datetime.now(UTC).timestamp())
    sig = DeviceSigningService.sign(service.secret_for(KEY_ID), stamp, "POST", "/v1/faces/verify", body)
    return {"X-Device-Key-Id": KEY_ID, "X-Timestamp": str(stamp), "X-Signature": sig}


class TestSignedRequestDependency:
    """
    @class TestSignedRequestDependency
    @story US-API10-009
    @subtask ST-API10-009-BE-02
    In plain words: the door of the device API takes either a key or a signed call.
    """

    def test_signed_call_reaches_the_handler(self):
        """
        @tc TC-API10-009-J01
        @story US-API10-009
        In plain words: a good signed call is let in with the device's tenant.
        """
        client, service = _client()
        response = client.post("/v1/faces/verify", content=b'{"a":1}', headers=_headers(service))
        assert response.status_code == 200 and response.json() == {"tenant": "t-9"}

    def test_api_key_call_still_works(self):
        """
        @tc TC-API10-009-J02
        @story US-API10-009
        In plain words: without X-Signature the old key path is used, unchanged.
        """
        client, _ = _client()
        assert client.post("/v1/faces/verify", headers={"X-API-Key": "good.key"}).json() == {"tenant": "t-1"}

    def test_bad_signature_is_refused_and_recorded(self):
        """
        @tc TC-API10-009-J03
        @story US-API10-009
        In plain words: a changed body gives 401 and one refusal entry; the handler does not run.
        """
        refused = []
        client, service = _client(refused=refused)
        response = client.post("/v1/faces/verify", content=b'{"a":2}', headers=_headers(service))
        assert response.status_code == 401 and refused == ["signature refused"]

    def test_signed_call_needs_the_scope(self):
        """
        @tc TC-API10-009-J04
        @story US-API10-009
        In plain words: a device may only recognise, so a route that needs enrol refuses it with 403.
        """
        refused = []
        client, service = _client(permission="enroll", refused=refused)
        response = client.post("/v1/faces/verify", content=b'{"a":1}', headers=_headers(service))
        assert response.status_code == 403 and refused == ["key_without_scope"]
