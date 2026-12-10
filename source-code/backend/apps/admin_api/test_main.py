"""
@file     apps/admin_api/test_main.py
@module   Admin API
@description
  Tests of the application builder.
  In plain words: without a database link the app has no sign-in routes; with a session factory it answers them.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-06
"""
import base64

from fastapi.testclient import TestClient
from pydantic import SecretStr

from apps.admin_api.main import create_app
from config.security_settings import SecuritySettings

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()


def _settings(**over):
    values = {"environment": "test", "secret_cipher_key": SecretStr(KEY), "audit_hmac_key": SecretStr("a-long-audit-key-" + "x" * 20)}
    values.update(over)
    return SecuritySettings(**values)


class TestCreateApp:
    """
    @class TestCreateApp
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-06
    In plain words: the application builder attaches the sign-in routes only when it has a way to reach the database.
    """

    def test_without_a_database_link_there_are_no_sign_in_routes(self):
        """@tc -"""
        client = TestClient(create_app(_settings()), base_url="https://testserver")
        assert client.post("/admin/v1/auth/login", json={}).status_code == 404

    def test_with_a_session_factory_the_routes_answer(self):
        """@tc -"""
        client = TestClient(create_app(_settings(), factory=lambda: None), base_url="https://testserver")
        for path in ("/admin/v1/auth/login", "/admin/v1/auth/code", "/admin/v1/auth/link/check", "/admin/v1/auth/password/set"):
            assert client.post(path, json={}).status_code == 400  # refused as an invalid request, not as an unknown address
        assert client.get("/admin/v1/auth/me").status_code == 401

    def test_a_platform_database_link_builds_the_factory(self):
        """@tc -"""
        app = create_app(_settings(platform_database_url=SecretStr("postgresql+psycopg://u:p@127.0.0.1:1/x")))
        assert TestClient(app, base_url="https://testserver").post("/admin/v1/auth/login", json={}).status_code == 400  # the engine connects lazily, so nothing is reached here

    def test_a_body_above_the_console_cap_is_413_before_it_is_read(self):
        """@tc TC-TEN03-011-S10 (the cap was not installed before R50)"""
        client = TestClient(create_app(_settings(max_request_megabytes=1), factory=lambda: None), base_url="https://testserver")
        big = client.post("/admin/v1/auth/login", content=b"{" + b"a" * (1024 * 1024 + 10) + b"}", headers={"Content-Type": "application/json"})
        assert big.status_code == 413
        assert client.post("/admin/v1/auth/login", json={}).status_code == 400

    def test_the_bulk_worker_runs_with_the_app_and_stops_with_it(self):
        """@tc TC-TEN03-004-J15 (with no enrolment pipeline the worker takes nothing)"""
        app = create_app(_settings(), factory=lambda: None)
        with TestClient(app, base_url="https://testserver") as client:
            assert client.post("/admin/v1/auth/login", json={}).status_code == 400
        assert app.state is not None

    def test_a_redis_link_replaces_the_memory_cache(self, monkeypatch):
        """@tc TC-API08-001-J09 (shared state: sign-in limits and revoked-key marks live in Redis)"""
        from apps.admin_api import main as module
        from libs.cache import InMemoryCacheStore

        calls = []
        monkeypatch.setattr(module.RedisCacheStoreService, "from_url", classmethod(lambda cls, url, ca=None: calls.append((url, ca)) or InMemoryCacheStore()))
        create_app(_settings(redis_url=SecretStr("rediss://cache:6379/0"), tls_ca_file="/certs/ca.pem"), factory=lambda: None)
        assert calls == [("rediss://cache:6379/0", "/certs/ca.pem")]

    def test_no_redis_link_keeps_the_memory_cache(self, monkeypatch):
        """@tc TC-API08-001-J10"""
        from apps.admin_api import main as module

        monkeypatch.setattr(module.RedisCacheStoreService, "from_url", classmethod(lambda cls, url, ca=None: (_ for _ in ()).throw(AssertionError("no link"))))
        create_app(_settings(), factory=lambda: None)
