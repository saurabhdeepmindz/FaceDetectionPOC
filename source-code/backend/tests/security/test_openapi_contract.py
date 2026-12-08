"""
@file     tests/security/test_openapi_contract.py
@module   API documentation
@description
  Security contract test: every route of each app is described in the exported OpenAPI file, and the file
  describes no route the app does not have.
  In plain words: the published API description is the real list of routes; a route left out or invented fails the test.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  SW-2
@tc       TC-SEC01-028-S01
@owasp    A05 AC-SEC-PLT-29
"""
import json

import pytest

from scripts.export_openapi import APPS, build_app, export_all
from tests.security.helpers.route_inventory_helper import RouteInventoryHelper

pytestmark = pytest.mark.security

DOC_PATHS = {"/docs", "/redoc", "/openapi.json", "/docs/oauth2-redirect"}


def _routes(app):
    return {(e.method.lower(), e.path) for e in RouteInventoryHelper().list_routes(app) if e.path not in DOC_PATHS}


@pytest.fixture(scope="module")
def exported(tmp_path_factory):
    folder = tmp_path_factory.mktemp("openapi")
    export_all(folder)
    return {name: json.loads((folder / f"{name}.json").read_text(encoding="utf-8")) for name in APPS}


class TestOpenapiContract:
    @pytest.mark.parametrize("name", sorted(APPS))
    def test_every_route_is_in_the_file(self, name, exported):
        described = {(m, p) for p, ops in exported[name]["paths"].items() for m in ops}
        missing = _routes(build_app(name)) - described
        assert not missing, f"routes missing from {name}.json: {sorted(missing)}"

    @pytest.mark.parametrize("name", sorted(APPS))
    def test_the_file_describes_no_route_the_app_lacks(self, name, exported):
        described = {(m, p) for p, ops in exported[name]["paths"].items() for m in ops}
        invented = described - _routes(build_app(name))
        assert not invented, f"routes in {name}.json that the app does not have: {sorted(invented)}"
