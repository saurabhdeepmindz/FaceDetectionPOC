"""
@file     apps/admin_api/middleware/test_admin_body_size_middleware.py
@module   Input handling
@description
  Unit tests of the body size middleware of the console API.
  In plain words: a body above the bulk upload cap is refused with 413 and the standard error body, however it arrives.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/middleware/test_admin_body_size_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-03
"""
import asyncio
import json

import pytest
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.requests import Request
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.admin_api.middleware.admin_body_size_middleware import (
    MEBIBYTE,
    AdminBodySizeMiddleware,
    admin_body_cap_bytes,
)
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from config.security_settings import SecuritySettings


async def _echo_length(request: Request):
    return PlainTextResponse(str(len(await request.body())))


def _app(**overrides):
    settings = SecuritySettings(**{"environment": "test", **overrides})
    app = Starlette(routes=[Route("/up", _echo_length, methods=["POST"])], middleware=[Middleware(AdminBodySizeMiddleware, settings=settings)])
    ErrorPresenter.register(app)  # the standard error body, as in create_app
    return app, settings


def _cap(**overrides):
    return admin_body_cap_bytes(SecuritySettings(**{"environment": "test", **overrides}))


class TestAdminBodySizeMiddleware:
    """
    @class TestAdminBodySizeMiddleware
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-03
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_the_cap_comes_from_the_setting(self):
        """
        @tc -
        @story US-SEC01-011
        """
        assert _cap(max_request_megabytes=50) == 50 * MEBIBYTE
        assert _cap(max_request_megabytes=1) == MEBIBYTE

    def test_a_body_inside_the_cap_passes(self):
        """
        @tc -
        @story US-SEC01-011
        """
        app, _ = _app(max_request_megabytes=1)
        assert TestClient(app).post("/up", content=b"x" * 1000).text == "1000"

    def test_a_declared_length_above_the_cap_is_refused_before_the_body_is_read(self):
        """
        @tc -
        @story US-SEC01-011
        In plain words: 413 in the standard error body, and the route never runs.
        """
        app, _ = _app(max_request_megabytes=1)
        seen = []

        async def spy(scope, receive, send):
            seen.append(scope["type"])

        wrapped = AdminBodySizeMiddleware(spy, SecuritySettings(environment="test", max_request_megabytes=1))
        cap = wrapped.cap
        sent = []

        async def receive():
            raise AssertionError("the body must not be read")

        async def send(message):
            sent.append(message)

        scope = {"type": "http", "method": "POST", "path": "/up", "headers": [(b"content-length", str(cap + 1).encode())]}
        asyncio.run(wrapped(scope, receive, send))
        assert seen == [] and sent[0]["status"] == 413
        body = json.loads(sent[1]["body"])
        assert body["outcome"] == "error" and body["error"]["code"] == "PAYLOAD_TOO_LARGE" and body["data"] is None

    def test_a_body_exactly_at_the_cap_passes_and_one_byte_more_is_refused(self):
        """
        @tc -
        @story US-SEC01-011
        """
        app, settings = _app(max_request_megabytes=1)
        cap = admin_body_cap_bytes(settings)
        client = TestClient(app)
        assert client.post("/up", content=b"x" * cap).status_code == 200
        assert client.post("/up", content=b"x" * (cap + 1)).status_code == 413

    def test_a_streamed_body_without_a_length_is_counted_and_stopped(self):
        """
        @tc -
        @story US-SEC01-011
        In plain words: a client that sends no Content-Length cannot get past the cap by streaming.
        """
        app, settings = _app(max_request_megabytes=1)
        cap = admin_body_cap_bytes(settings)

        def chunks():
            for _ in range(5):
                yield b"y" * (cap // 3 + 1)

        response = TestClient(app).post("/up", content=chunks())
        assert response.status_code == 413
        assert response.json()["error"]["code"] == "PAYLOAD_TOO_LARGE"

    @pytest.mark.parametrize("bad", [b"abc", b"-1", b"1e9", b"1 2", b""])
    def test_a_bad_length_header_is_refused_with_400(self, bad):
        """
        @tc -
        @story US-SEC01-011
        """
        app, _ = _app(max_request_megabytes=1)
        sent = []

        async def send(message):
            sent.append(message)

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        scope = {"type": "http", "method": "POST", "path": "/up", "headers": [(b"content-length", bad)]}
        asyncio.run(app(scope, receive, send))
        assert sent[0]["status"] == 400
        assert json.loads(sent[1]["body"])["error"]["code"] == "INVALID_REQUEST"

    def test_other_scopes_go_on_unchanged(self):
        """
        @tc -
        @story US-SEC01-011
        """
        seen = []

        async def inner(scope, receive, send):
            seen.append(scope["type"])

        app = AdminBodySizeMiddleware(inner, SecuritySettings(environment="test"))
        asyncio.run(app({"type": "lifespan"}, None, None))
        assert seen == ["lifespan"]

    def test_the_error_carries_the_request_id_when_there_is_one(self):
        """
        @tc -
        @story US-SEC01-011
        """
        from apps.admin_api.middleware.request_id_middleware import request_id_var

        app, settings = _app(max_request_megabytes=1)
        sent = []

        async def send(message):
            sent.append(message)

        scope = {"type": "http", "method": "POST", "path": "/up", "headers": [(b"content-length", str(admin_body_cap_bytes(settings) + 1).encode())]}
        token = request_id_var.set("req-12345678")
        try:
            asyncio.run(app(scope, None, send))
        finally:
            request_id_var.reset(token)
        assert json.loads(sent[1]["body"])["request_id"] == "req-12345678"
