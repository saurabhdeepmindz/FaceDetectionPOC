"""
@file     tests/api/test_base_address_redirect.py
@module   Configuration and delivery
@description
  Tests of the base address of both APIs.
  In plain words: with the documentation pages on, "/" sends the browser to "/docs"; with them off (production) it stays a plain 404.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-02
"""
import pytest
from fastapi.testclient import TestClient

from apps.admin_api.main import create_app as admin_app
from apps.recognition_api.main import create_app as recognition_app
from config.security_settings import SecuritySettings

APPS = [admin_app, recognition_app]


class TestBaseAddressRedirect:
    """
    @class TestBaseAddressRedirect
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-02
    In plain words: the tests of the redirect from the base address.
    """

    @pytest.mark.parametrize("make", APPS)
    def test_the_base_address_goes_to_the_docs_page_when_docs_are_on(self, make):
        """
        @story US-SEC01-021
        In plain words: "/" answers with a redirect to "/docs", and the redirect is not listed in the API description.
        """
        client = TestClient(make(SecuritySettings(environment="test", docs_enabled=True)), follow_redirects=False)
        reply = client.get("/")
        assert reply.status_code in (302, 307) and reply.headers["location"] == "/docs"
        assert "/" not in client.get("/openapi.json").json()["paths"]

    @pytest.mark.parametrize("make", APPS)
    def test_the_base_address_stays_a_404_when_docs_are_off(self, make):
        """
        @story US-SEC01-021
        In plain words: with the pages closed, "/" is a plain not-found, as before.
        """
        client = TestClient(make(SecuritySettings(environment="test", docs_enabled=False)), follow_redirects=False)
        assert client.get("/").status_code == 404
