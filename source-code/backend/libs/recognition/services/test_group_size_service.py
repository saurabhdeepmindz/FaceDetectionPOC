"""
@file     libs/recognition/services/test_group_size_service.py
@module   Device API: recognition
@description
  Tests of the group size count and search mode.
  In plain words: counts are cached briefly per tenant and group; small groups scan exactly.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_group_size_service.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-07
"""

import asyncio

from libs.recognition import GroupSizeService, SearchModePolicy


class TestGroupSizeAndMode:
    """
    @class TestGroupSizeAndMode
    @story US-API02-004
    @subtask ST-API02-004-BE-07
    In plain words: the tests of the size count and the search mode.
    """

    def test_count_is_cached_per_tenant_and_group(self):
        """
        @tc TC-API02-004-J01
        @story US-API02-004
        """
        now, calls = [0.0], []

        async def counter(tenant, group):
            calls.append((tenant, group))
            return 7 if tenant == "a" else 9

        service = GroupSizeService(counter, lambda: now[0], 60)
        assert asyncio.run(service.count("a", "g")) == 7 and asyncio.run(service.count("a", "g")) == 7 and len(calls) == 1
        assert asyncio.run(service.count("b", "g")) == 9 and len(calls) == 2  # another tenant is not served from a's cache
        now[0] = 61.0
        asyncio.run(service.count("a", "g"))
        assert len(calls) == 3

    def test_mode_choice(self):
        """
        @tc TC-API02-004-P01
        @story US-API02-004
        """
        choose = SearchModePolicy().choose
        assert (choose(0), choose(4999), choose(5000), choose(120000)) == ("exact", "exact", "index", "index")
