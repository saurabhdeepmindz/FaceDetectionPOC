"""
@file     libs/recognition/services/test_identify_service.py
@module   Device API: recognition
@description
  Tests of the identify service.
  In plain words: the best face of the group is compared with the threshold; only the key's group is searched; top_k is held to 1 to 10.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_identify_service.py
@lld-synced v0.1
@status   built
@story    US-API02-003
@subtask  ST-API02-003-BE-05
"""

import asyncio

from libs.common import TenantScope
from libs.recognition import GroupSizeService, IdentifyService
from tests.security.helpers.memory_enrollment_kit import MemoryUnitOfWork
from tests.security.helpers.memory_recognition_kit import MemorySearch

A = TenantScope.for_tenant("tenant-a", "k1")


def build(top_sizes=10):
    search = MemorySearch()

    async def counter(tenant, group):
        return top_sizes

    return IdentifyService(MemoryUnitOfWork(), search, GroupSizeService(counter)), search


def run(service, vector=(1.0, 0.0), group="g1", top_k=None, threshold=None):
    return asyncio.run(service.identify(A, group, vector, top_k, 0.42, 0.3, threshold))


class TestIdentifyService:
    """
    @class TestIdentifyService
    @story US-API02-003
    @subtask ST-API02-003-BE-05
    In plain words: the tests of the identify service.
    """

    def test_matched_above_threshold(self):
        """
        @tc TC-API02-003-J01
        @story US-API02-003
        """
        service, search = build()
        search.add("tenant-a", "g1", "E-1", (1.0, 0.0))
        search.add("tenant-a", "g1", "E-2", (0.6, 0.8))
        out = run(service)
        assert out.matched is True and [c["external_user_id"] for c in out.candidates] == ["E-1", "E-2"]
        assert all(c["tenant_id"] == "tenant-a" and c["group_id"] == "g1" for c in out.candidates)

    def test_not_matched_best_score(self):
        """
        @tc TC-API02-003-P01
        @story US-API02-003
        """
        service, search = build()
        search.add("tenant-a", "g1", "E-1", (0.0, 1.0))
        out = run(service)
        assert out.matched is False and out.candidates[0]["similarity"] == 0.0

    def test_top_k_range(self):
        """
        @tc TC-API02-003-J02
        @story US-API02-003
        """
        service, search = build()
        for i in range(15):
            search.add("tenant-a", "g1", f"E-{i}", (1.0, 0.0))
        assert len(run(service).candidates) == 3  # default
        assert len(run(service, top_k=50).candidates) == 10 and len(run(service, top_k=0).candidates) == 1

    def test_other_group_and_tenant_never_returned(self):
        """
        @tc TC-API02-003-P02
        @story US-API02-003
        @owasp A01 AC-SEC-API-02-15
        """
        service, search = build()
        search.add("tenant-a", "g2", "OTHER-GROUP", (1.0, 0.0))
        search.add("tenant-b", "g1", "OTHER-TENANT", (1.0, 0.0))
        out = run(service)
        assert out.candidates == [] and out.matched is False  # an empty group never matches

    def test_request_threshold_can_only_tighten(self):
        """
        @tc TC-API02-003-J03
        @story US-API02-003
        """
        service, search = build()
        search.add("tenant-a", "g1", "E-1", (0.6, 0.8))
        assert run(service, threshold=0.9).matched is False
        assert run(service, threshold=0.01).threshold_used == 0.42
