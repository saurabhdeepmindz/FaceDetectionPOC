"""
@file     tests/security/test_docs_profile.py
@module   API documentation
@description
  Security test: the live documentation pages exist only when docs are switched on in the test or development
  profile; the production profile answers 404 for /docs, /redoc and /openapi.json, even when docs_enabled is set.
  In plain words: nobody can read the API pages on a production server.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-synced v0.1
@status   built
@story    US-SEC01-022
@subtask  SW-4
@tc       TC-SEC01-022-S01
@owasp    A05 AC-SEC-PLT-29
"""
import importlib

import pytest
from fastapi.testclient import TestClient

from config.security_settings import SecuritySettings

pytestmark = pytest.mark.security

MODULES = ("apps.admin_api.main", "apps.recognition_api.main")
PAGES = ("/docs", "/redoc", "/openapi.json")


def _client(module, **settings):
    if settings.get("environment") == "production":  # a production start needs its real services named (the recognition API refuses otherwise)
        settings.update(pipeline_stand_ins=False, database_url="postgresql+asyncpg://u:p@localhost/x", redis_url="rediss://localhost", audit_hmac_key="k" * 32)
    app = importlib.import_module(module).create_app(SecuritySettings(**settings))
    return TestClient(app, base_url="https://testserver")


class TestDocsProfile:
    @pytest.mark.parametrize("module", MODULES)
    @pytest.mark.parametrize("page", PAGES)
    def test_production_answers_404(self, module, page):
        assert _client(module, environment="production").get(page).status_code == 404

    @pytest.mark.parametrize("page", PAGES)
    def test_admin_production_answers_404_even_when_docs_enabled_is_set(self, page):
        assert _client("apps.admin_api.main", environment="production", docs_enabled=True).get(page).status_code == 404

    def test_recognition_production_serves_docs_when_explicitly_enabled(self):
        client = _client("apps.recognition_api.main", environment="production", docs_enabled=True)
        assert all(client.get(page).status_code == 200 for page in PAGES)

    @pytest.mark.parametrize("module", MODULES)
    def test_test_profile_with_docs_enabled_serves_the_pages(self, module):
        client = _client(module, environment="test", docs_enabled=True)
        assert all(client.get(page).status_code == 200 for page in PAGES)

    @pytest.mark.parametrize("module", MODULES)
    def test_test_profile_without_docs_enabled_stays_closed(self, module):
        assert _client(module, environment="test").get("/openapi.json").status_code == 404
