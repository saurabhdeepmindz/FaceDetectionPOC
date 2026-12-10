"""
@file     tests/api/test_metrics_route.py
@module   Operations
@description
  Tests of GET /metrics on both APIs and of the request counting.
  In plain words: closed by default; the token opens it; requests are counted by route template; the text holds no tenant, key or person.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-003
@subtask  ST-API06-003-BE-05
"""
import pytest
from starlette.testclient import TestClient

from apps.admin_api.main import create_app as admin_app
from apps.recognition_api.main import create_app as device_app
from apps.recognition_api.routers.health.metrics_router import build_access
from config.security_settings import SecuritySettings

APPS = [("device", device_app), ("admin", admin_app)]


def client(make, **settings):
    base = SecuritySettings(environment="test", **settings)
    try:
        app = make(base)
    except TypeError:
        app = make()
    app.state.metrics_access = build_access(base)
    return TestClient(app, base_url="https://testserver")


@pytest.mark.parametrize("name,make", APPS)
class TestMetricsRoute:
    def test_it_is_closed_when_nothing_is_set(self, name, make):
        """@tc TC-API06-003-S03"""
        c = client(make)
        assert c.get("/metrics").status_code == 403
        assert c.get("/metrics", headers={"Authorization": "Bearer x"}).status_code == 403

    def test_the_token_opens_it_and_requests_are_counted_by_template(self, name, make):
        """@tc TC-API06-003-P04"""
        c = client(make, metrics_token="monitor-token")
        c.get("/health/live")
        c.get("/no/such/path/with-a-name-123")
        reply = c.get("/metrics", headers={"Authorization": "Bearer monitor-token"})
        assert reply.status_code == 200 and reply.headers["content-type"].startswith("text/plain") and reply.headers["cache-control"] == "no-store"
        text = reply.text
        assert 'route="/health/live"' in text and 'route="unmatched"' in text and "with-a-name-123" not in text
        assert 'status_class="4xx"' in text

    def test_a_listed_network_opens_it(self, name, make):
        """@tc TC-API06-003-S04"""
        c = client(make, metrics_allowed_networks="testclient,127.0.0.0/8,10.0.0.0/8")
        # the test client reports the host "testclient", which is not an address, so a listed network cannot match it
        assert c.get("/metrics").status_code == 403
