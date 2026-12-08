"""
@file     libs/pipeline/services/test_liveness_only_pipeline_service.py
@module   Device API: live person
@description
  Tests of the standalone live-person pipeline.
  In plain words: it reuses the capture stage, never embeds, and refuses a spoof with its code.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/pipeline/services/test_liveness_only_pipeline_service.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-10
"""

import pytest

from libs.common import ForbiddenException
from libs.pipeline import (
    CaptureStageService,
    GateVerdict,
    LivenessOnlyPipelineService,
    PhotoRejectedException,
    TenantCheckPolicy,
)
from tests.security.helpers.memory_enrollment_kit import OkDecoder, OkGate, OkLive


def service(live=None, gate=None):
    return LivenessOnlyPipelineService(CaptureStageService(OkDecoder(), gate or OkGate(), live or OkLive()))


class TestLivenessOnlyPipeline:
    """
    @class TestLivenessOnlyPipeline
    @story US-API03-001
    @subtask ST-API03-001-BE-10
    In plain words: the tests of the standalone live-person pipeline.
    """

    def test_live_person_verdict_returned_and_check_always_runs(self):
        """
        @tc TC-API03-001-J01
        @story US-API03-001
        """
        live = OkLive()
        out = service(live).run("t", ["QUJD", "REVG"], None, None)
        assert out["is_live"] is True and out["tier"] == "burst" and live.calls == 1 and "template" not in str(out)

    def test_spoof_and_gate_failure_are_refused_with_their_code(self):
        """
        @tc TC-API03-001-P01
        @story US-API03-001
        """
        with pytest.raises(PhotoRejectedException) as spoof:
            service(live=OkLive(ok=False)).run("t", ["QUJD", "REVG"], None, None)
        assert spoof.value.code == "SPOOF_DETECTED_PASSIVE_PAD"
        with pytest.raises(PhotoRejectedException) as blur:
            service(gate=OkGate(GateVerdict(False, "TOO_BLURRY", "Blurred.", "Retake."))).run("t", ["QUJD", "REVG"], None, None)
        assert blur.value.code == "TOO_BLURRY"


class Switch:
    def __init__(self, on: bool) -> None:
        self.policy = TenantCheckPolicy(0.42, 0.3, True, True, 1, on, False, False, False)

    def read(self, tenant_id):
        return self.policy


class TestStandaloneSwitch:
    """
    @class TestStandaloneSwitch
    @story US-API03-001
    @subtask ST-API03-001-BE-11
    In plain words: the tests of the tenant switch of the standalone call.
    """

    def test_switch_off_is_forbidden_and_nothing_runs(self):
        """
        @tc TC-API03-001-P02
        @story US-API03-001
        """
        live = OkLive()
        pipeline = LivenessOnlyPipelineService(CaptureStageService(OkDecoder(), OkGate(), live), Switch(False))
        with pytest.raises(ForbiddenException):
            pipeline.run("t", ["QUJD", "REVG"], None, None)
        assert live.calls == 0

    def test_switch_on_runs(self):
        """
        @tc TC-API03-001-J03
        @story US-API03-001
        """
        pipeline = LivenessOnlyPipelineService(CaptureStageService(OkDecoder(), OkGate(), OkLive()), Switch(True))
        assert pipeline.run("t", ["QUJD", "REVG"], None, None)["is_live"] is True
