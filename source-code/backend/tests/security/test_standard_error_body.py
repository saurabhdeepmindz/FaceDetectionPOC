"""
@file     tests/security/test_standard_error_body.py
@module   Security test set
@description
  contract test of C-SEC01-01.
  In plain words: every route of both real apps answers a refused or broken request with the standard
  failure body and nothing that leaks inner detail.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_standard_error_body.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-02
@contract C-SEC01-01
"""
import re

import pytest
from starlette.testclient import TestClient

from tests.security.helpers.route_inventory_helper import RouteInventoryHelper
from tests.security.helpers.standard_error_check import problems, real_apps

SAMPLE_ID = "00000000-0000-4000-8000-000000000000"
QUERY_TEXT = "probe_value_5821"
BAD_BODY = '{"unexpected": [1, 2,'


def _routes() -> list:
    """(module, method, path) for each route of the real apps; one skipped case while the apps are skeletons."""
    entries = [pytest.param((module, e.method, e.path), id=f"{module.split('.')[1]}:{e.method} {e.path}")
               for module, app in real_apps() for e in RouteInventoryHelper().list_routes(app)]
    skip = pytest.mark.skip(reason="apps/*/main.py create_app is still a skeleton (the lead wires the apps)")
    return entries or [pytest.param((None, None, None), marks=skip, id="apps-not-wired")]


@pytest.fixture(params=_routes())
def route(request) -> tuple[str, str, str]:
    return request.param


def _client(module: str) -> TestClient:
    app = dict(real_apps())[module]
    return TestClient(app, raise_server_exceptions=False)


def _check(response) -> list[str]:
    try:
        body = response.json()
    except ValueError:
        body = None
    return problems(response.status_code, response.headers.get("content-type", ""), body, response.text,
                    [QUERY_TEXT, "unexpected"])


class TestStandardErrorBody:
    """
    @class TestStandardErrorBody
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-02
    @contract C-SEC01-01
    In plain words: the contract test of the standard failure body, run over every route.
    """

    @pytest.mark.security
    def test_every_route_error_body_is_standard(self, route):
        """
        @tc -
        @story US-SEC01-028
        In plain words: each route, called with no credential and then with a broken body, either
        succeeds (a public route) or fails with the standard failure body; the query text is not echoed.
        """
        module, method, path = route
        client = _client(module)
        target = re.sub(r"\{[^}]+\}", SAMPLE_ID, path) + f"?probe={QUERY_TEXT}"
        calls = [client.request(method, target)]
        if method in {"POST", "PUT", "PATCH"}:
            calls.append(client.request(method, target, content=BAD_BODY, headers={"content-type": "application/json"}))
        for response in calls:
            if response.status_code >= 400:
                assert _check(response) == [], f"{method} {path}: {_check(response)}"
            assert response.status_code < 500 or _check(response) == []

    @pytest.mark.security
    def test_an_unknown_route_and_a_wrong_method_are_standard_too(self):
        """
        @tc -
        @story US-SEC01-028
        In plain words: a path that does not exist and a method a route does not allow also answer
        with the standard failure body, not the framework default text.
        """
        apps = real_apps()
        if not apps:
            pytest.skip("apps/*/main.py create_app is still a skeleton (the lead wires the apps); runs then")
        for module, _ in apps:
            client = _client(module)
            for response in (client.get(f"/no-such-route-{QUERY_TEXT}"), client.request("TRACE", "/health/live")):
                assert response.status_code >= 400
                assert _check(response) == [], f"{module}: {_check(response)}"
