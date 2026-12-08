"""
@file     libs/tenants/services/test_tenant_list_service.py
@module   Platform tenants
@description
  Tests of the tenant list service.
  In plain words: a good filter reads one page from an offset; a bad filter is refused before any read.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-04
@contract C-PLT01-01
@owasp   A03 AC-SEC-PLT-05-02
"""
import asyncio

import pytest

from libs.common import InvalidRequestException, TenantScope
from libs.tenants.services.tenant_list_service import TenantListService

SCOPE = TenantScope.platform_wide("super-1")


class OneUnit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


class Tenants:
    def __init__(self):
        self.calls = []

    async def list_page(self, search, status, offset, limit):
        self.calls.append((search, status, offset, limit))
        return ["row"], 41


def kit():
    repo = Tenants()
    return TenantListService(OneUnit(), lambda session: repo), repo


class TestTenantListService:
    def test_a_good_filter_reads_one_page(self):
        """@tc TC-PLT01-001-J01"""
        service, repo = kit()
        assert asyncio.run(service.list(SCOPE, "  alpha ", "active", 50, 25)) == (["row"], 41)
        assert repo.calls == [("alpha", "active", 50, 25)]

    def test_no_filter_gives_the_first_page(self):
        """@tc TC-PLT01-001-J01"""
        service, repo = kit()
        asyncio.run(service.list(SCOPE, None, None, 0, 50))
        assert repo.calls == [(None, None, 0, 50)]

    @pytest.mark.parametrize("q,status,offset", [("a" * 101, None, 0), ("a" + chr(10) + "b", None, 0), (5, None, 0), (None, "gone", 0), (None, 5, 0), (None, None, -1), (None, None, True), (None, None, "2"), (None, None, 10_000_001)])
    def test_a_bad_filter_is_refused_and_nothing_is_read(self, q, status, offset):
        """@tc TC-PLT01-001-E01"""
        service, repo = kit()
        with pytest.raises(InvalidRequestException):
            asyncio.run(service.list(SCOPE, q, status, offset, 25))
        assert repo.calls == []
