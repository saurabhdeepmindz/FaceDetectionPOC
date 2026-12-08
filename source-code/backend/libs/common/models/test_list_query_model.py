"""
@file     libs/common/models/test_list_query_model.py
@module   Input handling
@description
  Unit tests of ListQueryModel; TC-SEC01-005-S02 (a sort or filter name that is not on the list is refused; limit 1 to 200, default 50, refused not clipped; opaque cursor).
  In plain words: a list route takes only the sort and filter names its contract lists, a limit in range and an opaque cursor.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/test_list_query_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-02
"""
from typing import Literal

import pytest
from fastapi import FastAPI, Query
from starlette.testclient import TestClient

from config.security_settings import SecuritySettings
from libs.common import InvalidRequestException, RequestLimitService
from libs.common.models.list_query_model import DEFAULT_LIMIT, MAX_LIMIT, ListQueryModel


class ThingQuery(ListQueryModel):
    ALLOWED_SORT = frozenset({"created_at", "name"})
    ALLOWED_FILTERS = frozenset({"status"})
    status: Literal["active", "suspended"] | None = None
    internal_note: str | None = None  # a field the contract does not list as a filter


def _parse(**params):
    return ThingQuery.from_query(params)


def _refused(**params):
    with pytest.raises(InvalidRequestException) as caught:
        _parse(**params)
    return caught.value


def _fields(exc):
    return [i["field"] for i in exc.issues]


class TestListQueryModel:
    """
    @class TestListQueryModel
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-02
    @owasp A03 AC-SEC-PLT-16
    In plain words: the unit tests of the list query rules (the security-suite case is TC-SEC01-005-S02).
    """

    def test_tc_sec01_005_s02(self):
        """
        @tc TC-SEC01-005-S02
        @story US-SEC01-005
        @ac AC-SEC01-005-02
        In plain words: a listed sort and filter pass; an unlisted sort, an unlisted filter and an unknown name are 400.
        """
        ok = _parse(sort="-name", status="active")
        assert (ok.sort, ok.status, ok.limit) == ("-name", "active", DEFAULT_LIMIT)
        for sort in ("password_hash", "name;DROP TABLE x", "NAME", "-", "--name", "created_at,name", "../name", "name desc"):
            assert "sort" in _fields(_refused(sort=sort)), sort
        assert "internal_note" in _fields(_refused(internal_note="x"))  # declared but not a listed filter
        assert _fields(_refused(unknown="1"))  # a name nobody declared
        assert "status" in _fields(_refused(status="deleted"))

    def test_the_limit_is_1_to_200_with_default_50_and_is_refused_not_clipped(self):
        """
        @tc -
        @story US-SEC01-005
        """
        assert (DEFAULT_LIMIT, MAX_LIMIT) == (50, 200)
        assert _parse().limit == 50 and _parse(limit="1").limit == 1 and _parse(limit="200").limit == 200
        for bad in ("0", "-1", "201", "1000000", "abc", "1.5", "", " ", "1e2", "٣", "0x10", "+5", "5 "):
            assert "limit" in _fields(_refused(limit=bad)), bad

    def test_the_effective_page_size_follows_the_setting_cap(self):
        """
        @tc -
        @story US-SEC01-011
        In plain words: a route holds the asked size to the `max_page_size` setting (default 100) through RequestLimitService.
        """
        limits = RequestLimitService(SecuritySettings(environment="test"))
        assert _parse(limit="200").effective_limit(limits) == 100
        assert _parse().effective_limit(limits) == 50 and _parse(limit="7").effective_limit(limits) == 7

    def test_the_cursor_is_opaque_and_plain(self):
        """
        @tc -
        @story US-SEC01-005
        """
        assert _parse(cursor="abc_DEF-123").cursor == "abc_DEF-123"
        for bad in ("a b", "a'b", "a;b", "<x>", "x" * 513, "../x", "a%00b", "é"):
            assert "cursor" in _fields(_refused(cursor=bad)), bad

    def test_a_subclass_with_no_sort_list_refuses_every_sort(self):
        """
        @tc -
        @story US-SEC01-005
        """
        class Bare(ListQueryModel):
            pass

        with pytest.raises(InvalidRequestException):
            Bare.from_query({"sort": "name"})
        assert Bare.from_query({}).limit == 50

    def test_a_repeated_name_is_refused_not_merged(self):
        """
        @tc -
        @story US-SEC01-005
        """
        with pytest.raises(InvalidRequestException):
            ThingQuery.from_query({"status": ["active", "suspended"]})

    def test_the_standard_error_names_the_field_and_never_the_value(self):
        """
        @tc -
        @story US-SEC01-005
        """
        app = FastAPI()
        from apps.admin_api.presenters.error_presenter import ErrorPresenter

        ErrorPresenter.register(app)

        @app.get("/things")
        def things(q: ThingQuery = Query()) -> dict:  # noqa: B008
            return {"sort": q.sort, "limit": q.limit}

        client = TestClient(app, raise_server_exceptions=False)
        assert client.get("/things?sort=name&limit=10").json() == {"sort": "name", "limit": 10}
        hostile = "password_hash'; DROP TABLE x; --"
        response = client.get("/things", params={"sort": hostile})
        assert response.status_code == 400 and response.json()["error"]["code"] == "INVALID_REQUEST"
        assert hostile not in response.text and "DROP" not in response.text
        assert client.get("/things?nothing=1").status_code == 400
