"""
@file     apps/admin_api/presenters/test_error_presenter.py
@module   Error handling
@description
  Tests of the error presenter and the handler registration.
  In plain words: every failure of a real FastAPI app, including 404 and 405, comes out as the standard body.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/presenters/test_error_presenter.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-04
@contract C-SEC01-01
"""
import pytest
from fastapi import FastAPI
from pydantic import BaseModel
from starlette.testclient import TestClient

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from libs.cache import RateLimitedException
from libs.common import ConflictException

PROBE = "probe_value_5821"


class _Body(BaseModel):
    count: int


def _app() -> FastAPI:
    app = FastAPI()
    ErrorPresenter.register(app)

    @app.get("/conflict")
    def conflict() -> dict:
        raise ConflictException("Pick another name.")

    @app.get("/limited")
    def limited() -> dict:
        raise RateLimitedException(retry_after=12, limit=600)

    @app.get("/admin/v1/auth/conflict")
    def auth_conflict() -> dict:
        raise ConflictException("Pick another name.")

    @app.get("/admin/v1/authentic")
    def not_auth() -> dict:
        raise ConflictException("x")

    @app.post("/admin/v1/auth/body")
    def auth_body(item: _Body) -> dict:
        return {"count": item.count}

    @app.get("/boom")
    def boom() -> dict:
        raise RuntimeError("SELECT secret FROM t at /app/x.py")

    @app.post("/body")
    def body(item: _Body) -> dict:
        return {"count": item.count}

    return app


@pytest.fixture
def client() -> TestClient:
    return TestClient(_app(), raise_server_exceptions=False)


class TestErrorPresenter:
    """
    @class TestErrorPresenter
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-04
    In plain words: the registered handlers answer every failure with the standard body.
    """

    @pytest.mark.parametrize(("method", "url", "status", "code"), [
        ("GET", "/conflict", 409, "CONFLICT"), ("GET", "/boom", 500, "INTERNAL_ERROR"),
        ("GET", "/missing", 404, "NOT_FOUND"), ("DELETE", "/conflict", 405, "METHOD_NOT_ALLOWED")])
    def test_status_and_code(self, client, method, url, status, code):
        """
        @tc -
        @story US-SEC01-026
        In plain words: a rule error, an unknown error, an unknown path and a wrong method each give the right body.
        """
        response = client.request(method, f"{url}?q={PROBE}")
        body = response.json()
        assert response.status_code == status and body["error"]["code"] == code
        assert list(body) == ["request_id", "outcome", "data", "error"] and body["outcome"] == "error"
        assert set(body["error"]) == {"code", "message", "hint"}
        assert PROBE not in response.text and "/app" not in response.text and "SELECT" not in response.text

    def test_validation_error_and_request_id(self, client):
        """
        @tc -
        @story US-SEC01-026
        In plain words: a bad body is 400 INVALID_REQUEST that names the field and the rule but does not echo the value; a safe incoming request id is returned.
        """
        response = client.post("/body", json={"count": PROBE}, headers={"x-request-id": "abc-12345678"})
        assert response.status_code == 400 and PROBE not in response.text
        assert response.json()["error"]["code"] == "INVALID_REQUEST"
        assert response.json()["error"]["fields"] == [{"field": "count", "rule": "int_parsing"}]
        assert response.json()["request_id"] == "abc-12345678"
        assert client.get("/missing").json()["request_id"]

    def test_wrong_method_keeps_allow_header(self, client):
        """
        @tc -
        @story US-SEC01-026
        In plain words: the Allow header of a 405 is kept.
        """
        assert "GET" in client.delete("/conflict").headers["allow"]

    def test_rate_limited_refusal_keeps_retry_after_and_limit(self, client):
        """
        @tc -
        @story US-SEC01-011
        In plain words: 429 in the standard body, with Retry-After and the limit headers.
        """
        response = client.get("/limited")
        assert response.status_code == 429
        assert response.json()["error"]["code"] == "RATE_LIMITED"
        assert response.headers["retry-after"] == "12"
        assert response.headers["x-ratelimit-limit"] == "600" and response.headers["x-ratelimit-remaining"] == "0"


class TestNoStoreOnAuthPaths:
    """
    @class TestNoStoreOnAuthPaths
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-09
    In plain words: the error replies of the paths under /admin/v1/auth/ are not kept by a browser; other paths are unchanged.
    """

    def test_an_auth_error_says_no_store(self, client):
        """@tc TC-LGN01-008-S02"""
        r = client.get("/admin/v1/auth/conflict")
        assert r.status_code == 409 and r.headers["cache-control"] == "no-store" and r.headers["pragma"] == "no-cache"

    def test_a_validation_error_under_auth_says_no_store(self, client):
        """@tc TC-LGN01-008-S02"""
        r = client.post("/admin/v1/auth/body", json={"count": "x"})
        assert r.status_code == 400 and r.headers["cache-control"] == "no-store"

    def test_another_path_is_unchanged(self, client):
        """@tc TC-LGN01-008-S02"""
        for path in ("/conflict", "/admin/v1/authentic"):
            assert "cache-control" not in client.get(path).headers

