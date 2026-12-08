"""
@file     tests/security/test_limits.py
@module   Input handling
@description
  Security test of limits: an oversize body is a 413, a page size is capped, and a key over its rate limit gets a 429 with Retry-After.
  In plain words: push each limit one step over and see the refusal; at the limit everything still works.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_limits.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-07
@owasp   A04 AC-SEC-PLT-21
"""

import pytest
from fastapi import FastAPI, Request, Response
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.admin_api.middleware.admin_body_size_middleware import AdminBodySizeMiddleware
from apps.admin_api.presenters.error_presenter import ErrorPresenter as AdminPresenter
from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.middleware.body_size_middleware import BodySizeMiddleware, body_cap_bytes
from apps.recognition_api.presenters.error_presenter import ErrorPresenter as RecognitionPresenter
from config.security_settings import SecuritySettings
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.common import KIND_KEY, Principal, RequestLimitService
from tests.security.helpers.standard_error_check import problems

MEBIBYTE = 1024 * 1024


def _body_app(middleware, presenter, settings):
    ran = []

    async def upload(request: Request):
        ran.append(len(await request.body()))
        return PlainTextResponse("ok")

    app = Starlette(routes=[Route("/up", upload, methods=["POST"])], middleware=[Middleware(middleware, settings=settings)])
    presenter.register(app)
    return TestClient(app, raise_server_exceptions=False), ran


class TestLimits:
    """
    @class TestLimits
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-07
    @owasp A04 AC-SEC-PLT-21
    In plain words: size, page and rate limits.
    """

    @pytest.mark.security
    def test_oversize_body_413(self):
        """
        @tc TC-SEC01-011-S01
        @story US-SEC01-011
        @ac AC-SEC01-011-01
        In plain words: on both apps a body one byte over the cap is a 413 in the standard error body and the route does
        not run, whether the length is declared or the body arrives in pieces; a body exactly at the cap is served.
        """
        cases = [
            (BodySizeMiddleware, RecognitionPresenter, SecuritySettings(environment="test", max_image_megabytes=1), body_cap_bytes(SecuritySettings(environment="test", max_image_megabytes=1))),
            (AdminBodySizeMiddleware, AdminPresenter, SecuritySettings(environment="test", max_request_megabytes=1), MEBIBYTE),
        ]
        for middleware, presenter, settings, cap in cases:
            client, ran = _body_app(middleware, presenter, settings)
            assert client.post("/up", content=b"x" * cap).status_code == 200
            assert ran == [cap]
            ran.clear()
            declared = client.post("/up", content=b"x" * (cap + 1))
            assert declared.status_code == 413 and declared.json()["error"]["code"] == "PAYLOAD_TOO_LARGE"
            assert problems(413, declared.headers["content-type"], declared.json(), declared.text, []) == []

            def pieces():
                for _ in range((cap // 65536) + 2):
                    yield b"x" * 65536

            streamed = client.post("/up", content=pieces())  # no Content-Length: sent in chunks
            assert streamed.status_code == 413 and streamed.json()["error"]["code"] == "PAYLOAD_TOO_LARGE"
            assert ran == [], f"{middleware.__name__}: the route ran for an oversize body"

    @pytest.mark.security
    def test_page_size_capped(self):
        """
        @tc TC-SEC01-011-S01
        @story US-SEC01-011
        @ac AC-SEC01-011-01
        In plain words: a list route that takes its page size from RequestLimitService never returns more than the cap,
        whatever the caller asks; a page size of zero, below zero or not a number is a 400. (The real list routes are
        built in S24 and S25; they use this same service.)
        """
        limits = RequestLimitService(SecuritySettings(environment="test", max_page_size=100))
        app = FastAPI()
        AdminPresenter.register(app)

        @app.get("/items")
        def items(limit: str | None = None) -> dict:
            size = limits.cap_page_size(None if limit is None else (int(limit) if limit.lstrip("-").isdigit() else limit))
            return {"returned": len([0] * min(size, 100000))}

        client = TestClient(app, raise_server_exceptions=False)
        assert client.get("/items").json() == {"returned": 50}
        assert client.get("/items?limit=100").json() == {"returned": 100}
        for asked in ("101", "100000", "999999999999"):
            assert client.get(f"/items?limit={asked}").json() == {"returned": 100}, asked
        for bad in ("0", "-5", "abc", "1.5", ""):
            response = client.get(f"/items?limit={bad}")
            assert response.status_code == 400 and response.json()["error"]["code"] == "INVALID_REQUEST", bad

    @pytest.mark.security
    def test_rate_limit_429_with_retry_after(self):
        """
        @tc TC-SEC01-011-S01
        @story US-SEC01-011
        @ac AC-SEC01-011-01
        In plain words: with a limit of 3 a minute, the fourth request of one key is a 429 with Retry-After and the limit
        headers; another key is not affected; after the window the key works again; with the store down the key limit
        still holds (in this process).
        """
        store, state = InMemoryCacheStore(), {"clock": 1000.0}
        settings = SecuritySettings(environment="test", rate_limit_per_minute=3)
        service = RateLimitService(store, settings, lambda: state["clock"])
        dependency = RateLimitDependency(service, settings)
        app = FastAPI()
        RecognitionPresenter.register(app)
        ran = []

        @app.get("/identify")
        async def identify(request: Request, response: Response) -> dict:
            key = request.headers.get("x-test-key", "k1")
            await dependency(Principal(kind=KIND_KEY, subject_id=key, tenant_id="11111111-1111-4111-8111-111111111111"), response)
            ran.append(key)
            return {"ok": True}

        client = TestClient(app, raise_server_exceptions=False)
        answers = [client.get("/identify") for _ in range(5)]
        assert [a.status_code for a in answers] == [200, 200, 200, 429, 429]
        assert [a.headers["x-ratelimit-remaining"] for a in answers[:3]] == ["2", "1", "0"]
        blocked = answers[3]
        assert blocked.headers["retry-after"] == "60" and blocked.headers["x-ratelimit-limit"] == "3"
        assert blocked.json()["error"]["code"] == "RATE_LIMITED"
        assert problems(429, blocked.headers["content-type"], blocked.json(), blocked.text, []) == []
        assert len(ran) == 3, "a limited request reached the route"
        assert client.get("/identify", headers={"x-test-key": "k2"}).status_code == 200
        store.now = 61  # window over
        assert client.get("/identify").status_code == 200
        store.fail = True  # the store is down: counting goes on in this process
        codes = [client.get("/identify", headers={"x-test-key": "k3"}).status_code for _ in range(4)]
        assert codes == [200, 200, 200, 429]

    @pytest.mark.security
    def test_a_sign_in_limit_refuses_when_the_store_is_down(self):
        """
        @tc TC-SEC01-011-S01
        @story US-SEC01-011
        @ac AC-SEC01-011-01
        In plain words: the sign-in limit fails closed: a broken counter never means unlimited guesses.
        """
        store = InMemoryCacheStore()
        service = RateLimitService(store, SecuritySettings(environment="test"))
        app = FastAPI()
        AdminPresenter.register(app)

        @app.post("/sign-in")
        def sign_in(request: Request) -> dict:
            service.enforce("signin:ip:203.0.113.9", 5, 900, fail_closed=True)
            return {"ok": True}

        client = TestClient(app, raise_server_exceptions=False)
        assert [client.post("/sign-in").status_code for _ in range(6)] == [200] * 5 + [429]
        store.fail = True
        down = client.post("/sign-in")
        assert down.status_code == 503 and down.json()["error"]["code"] == "SERVICE_UNAVAILABLE"
