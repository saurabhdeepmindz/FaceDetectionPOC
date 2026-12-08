"""
@file     apps/recognition_api/middleware/test_request_id_middleware.py
@module   Error handling
@description
  Tests of the request id middleware (both apps carry the same file).
  In plain words: checks that every reply carries a request id, that a safe caller id is kept, and that
  an unsafe one (line breaks, odd characters, too long) is replaced.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/test_request_id_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-01
"""
import importlib

import pytest
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.testclient import TestClient

MODULES = [
    "apps.recognition_api.middleware.request_id_middleware",
    "apps.admin_api.middleware.request_id_middleware",
]


def _client(module_name: str):
    module = importlib.import_module(module_name)

    async def show(request):
        return JSONResponse({"state": request.state.request_id, "context": module.request_id_var.get()})

    app = Starlette(routes=[Route("/x", show)])
    app.add_middleware(module.RequestIdMiddleware)
    return TestClient(app), module


@pytest.mark.parametrize("module_name", MODULES)
class TestRequestIdMiddleware:
    """
    @class TestRequestIdMiddleware
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_new_id_when_none_sent(self, module_name):
        """
        @tc -
        @story US-SEC01-026
        In plain words: a request with no id gets a new one, in the header, the context and the request state.
        """
        client, _ = _client(module_name)
        reply = client.get("/x")
        header = reply.headers["x-request-id"]
        assert len(header) == 32
        assert reply.json() == {"state": header, "context": header}

    def test_safe_id_is_kept_and_unsafe_replaced(self, module_name):
        """
        @tc -
        @story US-SEC01-026
        In plain words: a safe caller id comes back unchanged; one with odd characters or too long is replaced.
        """
        client, _ = _client(module_name)
        assert client.get("/x", headers={"X-Request-Id": "abc-123_DEF.456"}).headers["x-request-id"] == "abc-123_DEF.456"
        for bad in ("short", "has space in it", "x" * 65, "<script>alert(1)</script>"):
            got = client.get("/x", headers={"X-Request-Id": bad}).headers["x-request-id"]
            assert got != bad and len(got) == 32

    def test_context_is_cleared_after_the_request(self, module_name):
        """
        @tc -
        @story US-SEC01-026
        In plain words: the id does not leak into the next piece of work after the reply is sent.
        """
        client, module = _client(module_name)
        client.get("/x")
        assert module.request_id_var.get() is None

    def test_other_scopes_pass_through(self, module_name):
        """
        @tc -
        @story US-SEC01-026
        In plain words: start-up and shut-down messages are passed on untouched.
        """
        module = importlib.import_module(module_name)
        seen = []

        async def app(scope, receive, send):
            seen.append(scope["type"])

        import asyncio
        asyncio.run(module.RequestIdMiddleware(app)({"type": "lifespan"}, None, None))
        assert seen == ["lifespan"]
