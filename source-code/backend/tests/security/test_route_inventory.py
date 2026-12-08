"""
@file     tests/security/test_route_inventory.py
@module   Access control
@description
  Security test: every route of both apps has a guard or is on the written public list.
  In plain words: lists every route and fails when one is open without being on the public list.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_route_inventory.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-10
"""

import importlib

import pytest
from fastapi import Depends, FastAPI

from libs.access import PublicRoutePolicy
from tests.security.helpers.route_inventory_helper import RouteInventoryHelper

pytestmark = pytest.mark.security


class _Guard:
    """A guard stand-in carrying the mark the real guards carry."""

    is_access_guard = True

    def __call__(self) -> str:
        return "principal"


def _sample_app(*, leave_open: bool) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    guard = _Guard()

    @app.get("/health/live")
    def live() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/v1/sites", dependencies=[Depends(guard)])
    def sites() -> list[str]:
        return []

    if leave_open:

        @app.get("/v1/forgotten")
        def forgotten() -> list[str]:
            return []

    return app


def _real_apps() -> list[FastAPI]:
    apps: list[FastAPI] = []
    for module in ("apps.recognition_api.main", "apps.admin_api.main"):
        try:
            apps.append(importlib.import_module(module).create_app())
        except NotImplementedError:
            pytest.skip(f"{module}.create_app is still a skeleton (the lead wires the apps); inventory runs then")
    return apps


class TestRouteInventory:
    """
    @class TestRouteInventory
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-10
    In plain words: no route may be open unless it is on the written public list.
    """

    def test_every_route_has_guard_or_public_entry(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: every route of both real apps has a guard or is one of the six public routes.
        """
        helper = RouteInventoryHelper()
        for app in _real_apps():
            assert helper.unguarded(app, PublicRoutePolicy()) == []

    def test_a_route_without_guard_is_caught(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the inventory itself works: an open route that is not public is reported by name.
        """
        helper = RouteInventoryHelper()
        found = helper.unguarded(_sample_app(leave_open=True), PublicRoutePolicy())
        assert [(r.method, r.path) for r in found] == [("GET", "/v1/forgotten")]

    def test_guarded_and_public_routes_pass(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a route with a guard and a route on the public list are both accepted.
        """
        helper = RouteInventoryHelper()
        assert helper.unguarded(_sample_app(leave_open=False), PublicRoutePolicy()) == []

    def test_list_routes_marks_each_route(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: list_routes gives one entry per method and path and says which have a guard.
        """
        entries = {(r.method, r.path): r for r in RouteInventoryHelper().list_routes(_sample_app(leave_open=True))}
        assert entries[("GET", "/v1/sites")].guarded is True
        assert entries[("GET", "/health/live")].guarded is False
        assert entries[("GET", "/v1/forgotten")].guarded is False

    def test_guard_nested_in_another_dependency_counts(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a guard reached through another dependency still counts as a guard.
        """
        app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

        def tenant(principal: str = Depends(_Guard())) -> str:
            return principal

        @app.get("/v1/nested")
        def nested(scope: str = Depends(tenant)) -> str:
            return scope

        assert RouteInventoryHelper().unguarded(app, PublicRoutePolicy()) == []

    def test_a_public_route_not_on_the_list_is_caught(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a route that looks public but is not on the written list is still reported.
        """
        app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

        @app.post("/admin/v1/auth/new-open-door")
        def door() -> dict[str, str]:
            return {}

        found = RouteInventoryHelper().unguarded(app, PublicRoutePolicy())
        assert [r.path for r in found] == ["/admin/v1/auth/new-open-door"]
