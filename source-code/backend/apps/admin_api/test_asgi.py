"""
@file     apps/admin_api/test_asgi.py
@module   Admin API
@description
  Tests of the ASGI entry.
  In plain words: the entry builds the app from the environment and the routes answer; production with no keys refuses to start.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-05
"""
import base64
import importlib
import sys

import httpx
import pytest
from fastapi import FastAPI

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
ENTRY = "apps.admin_api.asgi"


def load():
    sys.modules.pop(ENTRY, None)
    return importlib.import_module(ENTRY)


def environment(monkeypatch, **values):
    for name in ("ENVIRONMENT", "DATABASE_URL", "PLATFORM_DATABASE_URL", "AUDIT_HMAC_KEY", "SECRET_CIPHER_KEY"):
        monkeypatch.delenv(name, raising=False)
    for name, value in values.items():
        monkeypatch.setenv(name, value)


class TestAsgiEntry:
    def test_the_entry_builds_the_app_from_the_environment(self, monkeypatch):
        """@tc TC-SEC01-020-J01"""
        environment(monkeypatch, ENVIRONMENT="test", AUDIT_HMAC_KEY="a" * 40, SECRET_CIPHER_KEY=KEY, PLATFORM_DATABASE_URL="postgresql+asyncpg://u:p@127.0.0.1:1/x")
        app = load().app
        assert isinstance(app, FastAPI)

        async def ask():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
                return await c.get("/admin/v1/auth/me")
        import asyncio
        assert asyncio.run(ask()).status_code == 401

    def test_without_a_database_link_no_account_routes_are_attached(self, monkeypatch):
        """@tc TC-SEC01-020-E01"""
        environment(monkeypatch, ENVIRONMENT="test")
        paths = {getattr(r, "path", None) for r in load().app.routes}
        assert "/admin/v1/auth/me" not in paths

    def test_production_with_an_open_setting_does_not_start(self, monkeypatch):
        """@tc TC-SEC01-020-S01"""
        environment(monkeypatch, ENVIRONMENT="production", DEBUG="true")
        with pytest.raises(Exception):  # noqa: B017
            load()
