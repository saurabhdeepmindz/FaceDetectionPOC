"""
@file     libs/pipeline/services/test_live_person_stage_service.py
@module   Device API: live person
@description
  Tests of the live-person stage adapter.
  In plain words: the liveness library inside the capture stage; a failing store refuses; a single photo needs the tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/pipeline/services/test_live_person_stage_service.py
@lld-synced v0.1
@status   built
@story    US-API03-002
@subtask  ST-API03-002-BE-08
@contract C-API03-01
"""

import base64

import pytest

from libs.common import FakeClock, ForbiddenException, ServiceUnavailableException
from libs.liveness import (
    BurstLivenessService,
    ChallengeService,
    InfraredHookService,
    LivenessCheckService,
    SinglePhotoLivenessService,
)
from libs.ml_runtime import BurstSignals, DecodedImage, InfraredStats, ModelScore
from libs.pipeline import CaptureStageService, LivePersonStageService, PhotoRejectedException
from tests.security.helpers.memory_challenge_store import MemoryChallengeStore
from tests.security.helpers.memory_enrollment_kit import OkDecoder, OkGate

IMG = DecodedImage(10, 10, b"x")
PHOTO = base64.b64encode(b"abc").decode()


class Model:
    def __init__(self, score: float) -> None:
        self.value = score

    def score(self, image):
        return ModelScore(self.value, self.value >= 0.5)


class Signals:
    def burst_signals(self, images):
        return BurstSignals(0.7, 0.3, 0.4, 0.01, 0.01)


class Stats:
    def __init__(self, contrast=30.0) -> None:
        self.contrast = contrast

    def infrared_stats(self, image):
        return InfraredStats(self.contrast, 120.0, True)


class BrokenStore:
    def put(self, *a):
        raise OSError("down")

    def take(self, *a):
        raise OSError("down")


def stage(score=0.9, weaker=True, store=None, contrast=30.0):
    clock = FakeClock()
    challenges = ChallengeService(store or MemoryChallengeStore(clock), clock)
    ir = InfraredHookService(Stats(contrast))
    checker = LivenessCheckService(BurstLivenessService(Model(score), Signals()), SinglePhotoLivenessService(Model(score)), ir)
    return LivePersonStageService(checker, challenges, ir, weaker), challenges


class TestLivePersonStage:
    """
    @class TestLivePersonStage
    @story US-API03-002
    @subtask ST-API03-002-BE-08
    In plain words: the tests of the stage adapter.
    """

    def test_burst_pass_and_spoof(self):
        """
        @tc TC-API03-002-J02
        @story US-API03-002
        """
        ok = stage()[0].check([IMG, IMG], "burst")
        bad = stage(score=0.2)[0].check([IMG, IMG], "burst")
        assert (ok.is_live, ok.tier, ok.code) == (True, "burst", None)
        assert (bad.is_live, bad.code) == (False, "SPOOF_DETECTED_MULTI_FRAME_PAD") and bad.message and "model" not in bad.message.lower()

    def test_infrared_tier_measures_the_infrared_image(self):
        """
        @tc TC-API03-002-P02
        @story US-API03-002
        """
        assert stage()[0].check([IMG], "infrared").is_live is True
        flat = stage(contrast=2.0)[0].check([IMG], "infrared")
        assert (flat.is_live, flat.tier, flat.code) == (False, "infrared", "IR_FLAT_SURFACE_SPOOF")

    def test_single_photo_needs_the_tenant_permission(self):
        """
        @tc TC-API03-002-J04
        @story US-API03-002
        """
        assert stage(weaker=True)[0].check([IMG], "single").tier == "single"
        with pytest.raises(ForbiddenException):
            stage(weaker=False)[0].check([IMG], "single")

    def test_challenge_once_and_store_failure_refuses(self):
        """
        @tc TC-API03-002-P04
        @story US-API03-002
        """
        svc, challenges = stage()
        c = challenges.issue("t1")
        assert svc.consume_challenge("t1", c.challenge_id) is True and svc.consume_challenge("t1", c.challenge_id) is False
        with pytest.raises(ServiceUnavailableException):
            stage(store=BrokenStore())[0].consume_challenge("t1", "abc")

    def test_inside_the_capture_stage_a_spoof_is_refused_with_the_code(self):
        """
        @tc TC-API03-002-J02
        @story US-API03-002
        """
        capture = CaptureStageService(OkDecoder(), OkGate(), stage(score=0.2)[0])
        with pytest.raises(PhotoRejectedException) as seen:
            capture.run("t1", [PHOTO, PHOTO], None, None, True)
        assert seen.value.code == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        ok = CaptureStageService(OkDecoder(), OkGate(), stage()[0]).run("t1", [PHOTO, PHOTO], None, None, True)
        assert ok.live.is_live and ok.live.tier == "burst"
