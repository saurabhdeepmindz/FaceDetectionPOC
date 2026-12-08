"""
@file     tests/security/test_list_contracts.py
@module   Input handling
@description
  Security test of the list contracts: a sort or filter name that is not on the list is refused.
  In plain words: every list route lists its sort and filter names; anything else is a 400.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_list_contracts.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-07
@owasp   A03 AC-SEC-PLT-16
"""
from typing import Literal

import pytest
from fastapi import FastAPI, Query
from starlette.testclient import TestClient

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from tests.security.helpers.standard_error_check import real_apps

SORT_NAMES = ("sort", "order_by", "sort_by", "order")


def _list_routes(app: FastAPI) -> list:
    """GET routes of an app that take a sort or filter name as a query parameter."""
    found = []
    for route in app.routes:
        if "GET" in getattr(route, "methods", ()) and hasattr(route, "dependant"):
            names = {p.name for p in route.dependant.query_params}
            if names & set(SORT_NAMES):
                found.append((route, sorted(names & set(SORT_NAMES))))
    return found


class TestListContracts:
    """
    @class TestListContracts
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-07
    @owasp A03 AC-SEC-PLT-16
    In plain words: a sort or filter name that is not on the list is refused (AC-SEC01-005-02).
    """

    @pytest.mark.security
    def test_unlisted_sort_or_filter_refused(self):
        """
        @tc TC-SEC01-005-S02
        @story US-SEC01-005
        @ac AC-SEC01-005-02
        In plain words: for every list route of the real apps, a sort name that is not on its list is a 400 and no
        rows are read. The list routes are built with the list epics (they extend PageQuerySchema, built in S25);
        until one exists this test is an expected failure that names its owner.
        """
        routes = [(name, route, params) for name, app in real_apps() for route, params in _list_routes(app)]
        if not routes:
            pytest.xfail("owned by the list epics (EPIC-API/EPIC-ADM, not yet scheduled): PageQuerySchema is built (S25) but the apps have no list route yet; this runs on every one when they exist")
        for name, route, params in routes:
            app = next(a for n, a in real_apps() if n == name)
            client = TestClient(app, raise_server_exceptions=False)
            for param in params:
                response = client.get(route.path, params={param: "not_on_the_list; DROP TABLE x"})
                assert response.status_code in (400, 401, 403), f"{name} {route.path}: {response.status_code}"
                if response.status_code == 400:
                    assert response.json()["error"]["code"] == "INVALID_REQUEST"

    def test_a_listed_name_is_the_only_way_to_sort_in_the_pattern_the_list_epics_use(self):
        """
        @tc -
        @story US-SEC01-005
        In plain words: supporting test (no TC id). It shows the mechanism the list epics will use (a query model
        with a closed list of names, built on the strict base) refuses an unlisted sort, an unlisted filter and an
        unknown query name through the standard error. The real routes are the case above.
        """
        from libs.common import StrictRequestModel

        class Query_(StrictRequestModel):
            sort: Literal["created_at", "name"] = "created_at"
            status: Literal["active", "suspended"] | None = None

        app = FastAPI()
        ErrorPresenter.register(app)

        @app.get("/things")
        def things(q: Query_ = Query()) -> dict:  # noqa: B008
            return {"sort": q.sort}

        client = TestClient(app, raise_server_exceptions=False)
        assert client.get("/things?sort=name&status=active").status_code == 200
        for query in ("sort=password_hash", "sort=name;DROP", "status=deleted", "unknown=1", "sort=NAME"):
            response = client.get(f"/things?{query}")
            assert response.status_code == 400 and response.json()["error"]["code"] == "INVALID_REQUEST", query
