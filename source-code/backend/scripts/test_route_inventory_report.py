"""
@file     scripts/test_route_inventory_report.py
@module   Acceptance
@description
  Tests of the route inventory report.
  In plain words: guarded, public and open routes are told apart, an open route fails the run, and both real APIs pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@pseudo-source none (R123)
@lld-synced v0.1
@status   built
@story    US-API09-007
@subtask  ST-API09-007-BE-01
"""
import importlib

from fastapi import Depends, FastAPI

from scripts.route_inventory_report import APPS, inventory, main, render


class Guard:
    is_access_guard = True

    def __call__(self):
        return "p"


def _app(leave_open):
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

    @app.get("/health/live")
    def live():
        return {}

    @app.get("/v1/sites", dependencies=[Depends(Guard())])
    def sites():
        return []

    if leave_open:
        @app.get("/v1/forgotten")
        def forgotten():
            return []

    return app


class TestRouteInventoryReport:
    """
    @class TestRouteInventoryReport
    @story US-API09-007
    @subtask ST-API09-007-BE-01
    In plain words: the report of who may use which route.
    """

    def test_access_is_told_for_each_route(self):
        """
        @tc TC-API09-007-P01
        @story US-API09-007
        In plain words: a guard shows as guarded, the health route as public, a forgotten route as OPEN, and the text says FAIL.
        """
        rows = {r["path"]: r["access"] for r in inventory(_app(True))}
        assert rows == {"/health/live": "public", "/v1/forgotten": "OPEN", "/v1/sites": "guarded"}
        assert "FAIL (1 open route(s))" in render([("x", inventory(_app(True)))])
        assert "PASS" in render([("x", inventory(_app(False)))])

    def test_both_real_apps_have_no_open_route(self):
        """
        @tc TC-API09-007-S01
        @story US-API09-007
        In plain words: the device API and the admin API pass, and the group-limit routes of R122 are listed as guarded.
        """
        sections = [(name, inventory(importlib.import_module(module).create_app())) for name, module in APPS]
        assert all(r["access"] != "OPEN" for _, rows in sections for r in rows)
        from apps.admin_api.routers.workspace import build_policy_router
        from libs.policy import GroupGateLimitService

        async def who(request):
            return None

        app = FastAPI()
        app.include_router(build_policy_router(object(), who, GroupGateLimitService(None, None, None)))
        rows = {(r["method"], r["path"]): r["access"] for r in inventory(app)}
        assert {rows[("GET", "/admin/v1/policy/groups")], rows[("PUT", "/admin/v1/policy/groups/{group_id}")], rows[("DELETE", "/admin/v1/policy/groups/{group_id}")]} == {"guarded"}

    def test_main_exits_zero_and_writes_the_file(self, tmp_path):
        """
        @tc TC-API09-007-J01
        @story US-API09-007
        In plain words: the command prints the report, writes it where asked and exits 0 when nothing is open.
        """
        out = tmp_path / "inventory.md"
        assert main(["--out", str(out)]) == 0
        assert "## device API" in out.read_text(encoding="utf-8")
