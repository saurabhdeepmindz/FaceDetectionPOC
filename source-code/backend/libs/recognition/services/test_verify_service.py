"""
@file     libs/recognition/services/test_verify_service.py
@module   Device API: recognition
@description
  Tests of the verify service.
  In plain words: only the named employee is compared; not enrolled looks the same for another tenant; a non-match is normal; no vector in the result.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_verify_service.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-09
"""

import asyncio

import pytest

from libs.common import TenantScope
from libs.recognition import UserNotEnrolledException
from tests.security.helpers.memory_recognition_kit import verify_service

A, B = TenantScope.for_tenant("tenant-a", "k1"), TenantScope.for_tenant("tenant-b", "k2")
FACE, SAME, OTHER = (1.0, 0.0), (1.0, 0.0), (0.0, 1.0)


def run(service, scope, vector, external="E-1", threshold=None):
    return asyncio.run(service.verify(scope, "g1", external, vector, 0.42, 0.3, threshold))


class TestVerifyService:
    """
    @class TestVerifyService
    @story US-API02-001
    @subtask ST-API02-001-BE-09
    In plain words: the tests of the verify service.
    """

    def test_only_named_employee_compared(self):
        """
        @tc TC-API02-001-J01
        @story US-API02-001
        """
        service, search, uow = verify_service()
        search.add("tenant-a", "g1", "E-1", FACE)
        search.add("tenant-a", "g1", "E-2", OTHER)
        result = run(service, A, SAME)
        assert result.matched is True and result.similarity == 1.0 and search.calls == [("tenant-a", "g1", "E-1")]
        assert uow.scopes == [A]

    def test_not_enrolled_same_for_other_tenant(self):
        """
        @tc TC-API02-001-J02
        @story US-API02-001
        @owasp A01 AC-SEC-API-02-16
        """
        service, search, _ = verify_service()
        search.add("tenant-b", "g1", "E-9", FACE)  # exists only in another tenant
        with pytest.raises(UserNotEnrolledException) as other:
            run(service, A, SAME, "E-9")
        with pytest.raises(UserNotEnrolledException) as nowhere:
            run(service, A, SAME, "NOBODY")
        assert (other.value.code, other.value.message, other.value.hint) == (nowhere.value.code, nowhere.value.message, nowhere.value.hint)

    def test_non_match_is_normal(self):
        """
        @tc TC-API02-001-J03
        @story US-API02-001
        """
        service, search, _ = verify_service()
        search.add("tenant-a", "g1", "E-1", FACE)
        result = run(service, A, OTHER)
        assert result.matched is False and result.similarity == 0.0

    def test_no_vector_in_result(self):
        """
        @tc TC-API02-001-J04
        @story US-API02-001
        """
        service, search, _ = verify_service()
        search.add("tenant-a", "g1", "E-1", FACE)
        assert not {"vector", "embedding", "template"} & set(run(service, A, SAME).__dataclass_fields__)

    def test_request_threshold_can_only_tighten(self):
        """
        @tc TC-API02-001-P03
        @story US-API02-001
        """
        service, search, _ = verify_service()
        search.add("tenant-a", "g1", "E-1", (0.6, 0.8))
        assert run(service, A, (1.0, 0.0), threshold=0.1).matched is True and run(service, A, (1.0, 0.0), threshold=0.1).request_threshold_changed is True
        assert run(service, A, (1.0, 0.0), threshold=0.9).matched is False
