"""
@file     apps/admin_api/schemas/common/test_page_query_schema.py
@module   Input handling
@description
  Tests of PageQuerySchema.
  In plain words: a list epic extends it; limits, sort and filters are checked the same way for every list.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/schemas/common/test_page_query_schema.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-06
"""

import pytest

from apps.admin_api.schemas.common.page_query_schema import PageQuerySchema
from libs.common import InvalidRequestException


class UserPage(PageQuerySchema):
    ALLOWED_SORT = frozenset({"name", "created"})
    ALLOWED_FILTERS = frozenset({"status"})
    status: str | None = None


class TestPageQuerySchema:
    """
    @class TestPageQuerySchema
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-06
    In plain words: the unit tests of the shared page query.
    """

    def test_defaults_and_a_listed_query(self):
        page = UserPage.from_query({})
        assert (page.limit, page.cursor, page.sort, page.status) == (50, None, None, None)
        page = UserPage.from_query({"limit": "20", "sort": "-created", "status": "active", "cursor": "abc_DEF-1"})
        assert (page.limit, page.sort, page.status, page.cursor) == (20, "-created", "active", "abc_DEF-1")

    def test_a_list_epic_gets_nothing_it_did_not_allow(self):
        for params in ({"sort": "name"}, {"status": "x"}, {"limit": "0"}):
            with pytest.raises(InvalidRequestException):
                PageQuerySchema.from_query(params)

    def test_unlisted_sort_filter_and_oversize_limit_are_400(self):
        for params in ({"sort": "password_hash"}, {"role": "admin"}, {"limit": "201"}, {"limit": "-1"}, {"sort": ["name", "created"]}):
            with pytest.raises(InvalidRequestException) as caught:
                UserPage.from_query(params)
            assert caught.value.http_status == 400
