"""
@file     tests/api/test_telemetry_route.py
@module   Device API: telemetry
@description
  Tests of GET /v1/telemetry/summary and /series.
  In plain words: a key is needed; the tenant is the key's; the key reads as a Viewer (read only); the query names are passed on; a bad period is 400; no service is 503; a flood is 429.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004
@subtask  ST-TEN01-003-BE-15
@contract C-TEN01-03, C-TEN01-04
@owasp    A01 A03
"""
from types import SimpleNamespace

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import InvalidRequestException, Principal, RoleCode, UnauthorizedException

KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"recognize"}))


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Counter:
    def __init__(self, allowed=True) -> None:
        self.allowed = allowed

    async def hit(self, bucket, limit, window):
        return SimpleNamespace(allowed=self.allowed, remaining=3, retry_after=20)


class Dashboard:
    def __init__(self) -> None:
        self.calls = []

    async def summary(self, actor, query):
        self.calls.append(("summary", actor, query))
        if query["from"] == "bad":
            raise InvalidRequestException([("from", "invalid")])
        return {"has_data": True, "tiles": {"checks": 7}}

    async def series(self, actor, query):
        self.calls.append(("series", actor, query))
        return {"points": []}


def client(dashboard=True, guard=True, allowed=True):
    app = create_app()
    service = Dashboard()
    if guard:
        app.state.telemetry_guard = Guard()
    app.state.rate_limiter = RateLimitDependency(Counter(allowed), SecuritySettings(environment="test"))
    if dashboard:
        app.state.dashboard = service
    return TestClient(app, base_url="https://testserver"), service


def get(c, path="/v1/telemetry/summary", key="good", query=""):
    return c.get(path + query, headers={"X-API-Key": key})


class TestTelemetryRoute:
    def test_a_key_reads_the_summary_in_the_standard_envelope(self):
        """@tc TC-TEN01-003-P40"""
        c, service = client()
        reply = get(c, query="?from=2026-12-01&to=2026-12-07&gate=site-1")
        assert reply.status_code == 200 and reply.headers["cache-control"] == "no-store"
        body = reply.json()
        assert body["outcome"] == "ok" and body["error"] is None and body["data"]["tiles"] == {"checks": 7}
        kind, actor, query = service.calls[0]
        assert kind == "summary" and query == {"from": "2026-12-01", "to": "2026-12-07", "gate": "site-1", "step": None}
        assert reply.headers["x-ratelimit-remaining"] == "3"

    def test_the_series_route_calls_the_series(self):
        """@tc TC-TEN01-004-P40"""
        c, service = client()
        assert get(c, "/v1/telemetry/series", query="?step=hour").json()["data"] == {"points": []}
        assert service.calls[0][0] == "series" and service.calls[0][2]["step"] == "hour"

    def test_the_tenant_is_the_keys_and_the_key_reads_as_a_viewer(self):
        """@tc TC-TEN01-003-S40"""
        c, service = client()
        get(c, query="?tenant_id=other-tenant")
        actor = service.calls[0][1]
        assert actor.tenant_id == "tenant-a" and int(actor.role) == int(RoleCode.VIEWER)
        assert "tenant_id" not in service.calls[0][2]

    def test_no_key_and_a_wrong_key_are_401(self):
        """@tc TC-TEN01-003-S41"""
        c, _ = client()
        assert c.get("/v1/telemetry/summary").status_code == 401
        assert get(c, key="wrong").status_code == 401

    def test_a_bad_period_is_400_and_the_reply_is_the_standard_failure(self):
        """@tc TC-TEN01-003-S42"""
        c, _ = client()
        reply = get(c, query="?from=bad")
        assert reply.status_code == 400 and reply.json()["error"]["code"] == "INVALID_REQUEST"

    def test_no_dashboard_installed_fails_closed_with_503(self):
        """@tc TC-TEN01-003-S43"""
        c, _ = client(dashboard=False)
        assert get(c).status_code == 503

    def test_no_guard_installed_is_503_and_a_flood_is_429(self):
        """@tc TC-TEN01-003-S44"""
        c, _ = client(guard=False)
        assert get(c).status_code == 503
        c, _ = client(allowed=False)
        assert get(c).status_code == 429
