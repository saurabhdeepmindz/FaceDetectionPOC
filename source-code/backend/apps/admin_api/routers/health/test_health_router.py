"""
@file     apps/admin_api/routers/health/test_health_router.py
@module   Operations
@description
  Tests of the admin API liveness route.
  In plain words: the route answers 200 with the one word, needs no sign-in, and the whole app serves it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API08-001
@subtask  ST-API08-001-BE-09
@contract none
@owasp    A05
"""
from fastapi import FastAPI
from fastapi.testclient import TestClient

from apps.admin_api.main import create_app
from apps.admin_api.routers.health import build_health_router
from config.security_settings import SecuritySettings


class TestHealthRouter:
    def test_live_answers_with_one_word(self) -> None:
        app = FastAPI()
        app.include_router(build_health_router())
        response = TestClient(app).get("/health/live")
        assert response.status_code == 200
        assert response.json() == {"status": "live"}

    def test_the_whole_app_serves_it_without_sign_in(self) -> None:
        client = TestClient(create_app(SecuritySettings(environment="development")))
        assert client.get("/health/live").json() == {"status": "live"}
