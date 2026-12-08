"""
@file     libs/pipeline/services/test_gate_limits_adapter_service.py
@module   Device API: presence gate
@description
  Tests of the limits adapter.
  In plain words: tenant from the key only, a foreign group gives nothing, the fraction becomes percent.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/pipeline/services/test_gate_limits_adapter_service.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-05
@contract C-API04-03
"""

import pytest

from libs.pipeline import GateLimitsAdapterService
from libs.presence_gate import PresenceLimitsPolicy


class Port:
    def __init__(self) -> None:
        self.asked = []

    def read(self, tenant_id, group_id):
        self.asked.append((tenant_id, group_id))
        return {"min_face_ratio": 0.2, "max_yaw": 30.0} if (tenant_id, group_id) == ("t1", "g1") else {}


class TestGateLimitsAdapter:
    """
    @class TestGateLimitsAdapter
    @story US-API04-003
    @subtask ST-API04-003-BE-05
    In plain words: the tests of the limits adapter.
    """

    def test_the_ratio_becomes_percent_and_the_rest_passes_through(self):
        """
        @tc TC-API04-003-J01
        @story US-API04-003
        """
        got = GateLimitsAdapterService(Port()).read("t1", "g1")
        assert got == {"max_yaw": 30.0, "min_height_pct": 20.0}
        assert PresenceLimitsPolicy().resolve(got, "verify").min_height_pct == 20.0

    def test_a_foreign_or_missing_group_gives_the_standard_values(self):
        """
        @tc TC-API04-003-P01
        @story US-API04-003
        """
        port = Port()
        svc = GateLimitsAdapterService(port)
        assert svc.read("t2", "g1") == {} and svc.read("t1", None) == {} and svc.read("t1", 5) == {}  # type: ignore[arg-type]
        assert port.asked == [("t2", "g1"), ("t1", None), ("t1", None)]

    def test_no_tenant_is_refused_and_a_bad_ratio_is_ignored(self):
        """
        @tc TC-API04-003-S01
        @story US-API04-003
        @owasp A01 AC-SEC-API-04-02
        """
        svc = GateLimitsAdapterService(Port())
        for bad in ("", None):
            with pytest.raises(ValueError):
                svc.read(bad, "g1")  # type: ignore[arg-type]

        class Odd:
            def read(self, tenant_id, group_id):
                return {"min_face_ratio": 7}

        assert GateLimitsAdapterService(Odd()).read("t1", None) == {}
