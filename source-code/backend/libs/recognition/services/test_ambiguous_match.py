"""
@file     libs/recognition/services/test_ambiguous_match.py
@module   Device API: recognition
@description
  Tests of the ambiguous-match flag of identify (R108).
  In plain words: a match whose runner-up is almost as close is flagged, so the terminal can ask for a second look; a clear match, a miss and a one-person group are not flagged.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R108)
@lld-synced v0.2
@status   built
@story    US-API02-018
@subtask  ST-API02-018-BE-01
"""
import asyncio
import math

from apps.recognition_api.presenters.identify_response_presenter import IdentifyResponsePresenter
from libs.common import TenantScope
from libs.recognition import GroupSizeService, IdentifyService
from tests.security.helpers.memory_enrollment_kit import MemoryUnitOfWork
from tests.security.helpers.memory_recognition_kit import MemorySearch

A = TenantScope.for_tenant("tenant-a", "k1")


def at(similarity: float) -> tuple[float, float]:
    """A unit vector whose cosine with (1, 0) is `similarity`."""
    return similarity, math.sqrt(1 - similarity ** 2)


def run(faces: dict[str, float], top_k=None, threshold=None):
    search = MemorySearch()
    for name, similarity in faces.items():
        search.add("tenant-a", "g1", name, at(similarity))

    async def counter(tenant, group):
        return len(faces)

    service = IdentifyService(MemoryUnitOfWork(), search, GroupSizeService(counter))
    return asyncio.run(service.identify(A, "g1", (1.0, 0.0), top_k, 0.42, 0.3, threshold))


class TestAmbiguousMatch:
    def test_a_runner_up_inside_the_margin_flags_the_match(self):
        """@tc TC-API02-018-J01"""
        out = run({"E-1": 0.90, "E-2": 0.88})
        assert out.matched and out.ambiguous

    def test_a_clear_match_is_not_flagged(self):
        """@tc TC-API02-018-J02"""
        out = run({"E-1": 0.90, "E-2": 0.60})
        assert out.matched and not out.ambiguous

    def test_the_margin_edge(self):
        """@tc TC-API02-018-J03"""
        assert not run({"E-1": 0.90, "E-2": 0.85}).ambiguous  # 0.05 apart: outside the 0.04 margin
        assert run({"E-1": 0.90, "E-2": 0.87}).ambiguous

    def test_a_miss_is_never_ambiguous(self):
        """@tc TC-API02-018-J04"""
        out = run({"E-1": 0.30, "E-2": 0.29})
        assert not out.matched and not out.ambiguous

    def test_a_group_of_one_is_not_ambiguous(self):
        """@tc TC-API02-018-J05"""
        assert not run({"E-1": 0.90}).ambiguous

    def test_top_k_one_still_sees_the_runner_up_but_returns_one_candidate(self):
        """@tc TC-API02-018-J06"""
        out = run({"E-1": 0.90, "E-2": 0.89}, top_k=1)
        assert out.ambiguous and [c["external_user_id"] for c in out.candidates] == ["E-1"]


class TestPresented:
    def _body(self, ambiguous, matched=True, scopes=("recognize",)):
        result = {"matched": matched, "ambiguous_match": ambiguous, "candidates": [{"tenant_id": "t", "group_id": "g", "external_user_id": "E-1", "similarity": 0.9}],
                  "liveness": {"is_live": True, "tier": "burst", "score": 0.9, "reason": None}, "timings_ms": {}, "checks_not_run": []}
        return IdentifyResponsePresenter().present(result, "req", "t", "g", scopes)["data"]

    def test_the_flag_is_in_the_reply_and_names_nobody(self):
        """@tc TC-API02-018-P01"""
        data = self._body(True)
        assert data["ambiguous_match"] is True and data["candidates"] == [] and data["best_match"]["external_user_id"] == "E-1"

    def test_no_flag_when_not_matched_or_not_ambiguous(self):
        """@tc TC-API02-018-P02"""
        assert self._body(False)["ambiguous_match"] is False
        assert self._body(True, matched=False)["ambiguous_match"] is False

    def test_the_runner_up_is_shown_only_to_an_administrator_key(self):
        """@tc TC-API02-018-S01"""
        assert self._body(True, scopes=("admin",))["candidates"] != [] and self._body(True)["candidates"] == []
