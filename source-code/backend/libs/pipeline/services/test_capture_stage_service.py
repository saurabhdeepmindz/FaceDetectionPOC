"""
@file     libs/pipeline/services/test_capture_stage_service.py
@module   Device API: capture stage
@description
  Tests of the capture stage, its ports and policies.
  In plain words: the gate verdict is obeyed, a challenge works once, a caller cannot switch a check off.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/test_capture_stage_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""

import base64

import pytest

from libs.ml_runtime import DecodedImage, InvalidImageException
from libs.pipeline import CaptureStageService, GateVerdict, LiveVerdict, PhotoRejectedException


def b64(text: str) -> str:
    return base64.b64encode(text.encode()).decode()


class Decoder:
    def __init__(self) -> None:
        self.seen: list[bytes] = []

    def decode(self, data: bytes) -> DecodedImage:
        self.seen.append(data)
        if data.startswith(b"bad"):
            raise InvalidImageException()
        return DecodedImage(100, 100, data)


class Gate:
    def __init__(self, verdict: GateVerdict) -> None:
        self.verdict, self.profile = verdict, None

    def assess(self, images, profile):
        self.profile = profile
        return self.verdict


class Live:
    def __init__(self, live_verdict=None, ir_verdict=None, challenge_ok=True) -> None:
        self.live_verdict = live_verdict or LiveVerdict(True, "burst", 0.9)
        self.ir_verdict, self.challenge_ok, self.calls, self.used = ir_verdict, challenge_ok, [], []

    def consume_challenge(self, tenant_id, challenge_id):
        self.used.append((tenant_id, challenge_id))
        return self.challenge_ok

    def check(self, images, tier, **_ignored):
        self.calls.append(tier)
        return self.ir_verdict if tier == "infrared" and self.ir_verdict else self.live_verdict


PASS = GateVerdict(True, best_index=1, figures={"yaw": 1.0})


ONE = GateVerdict(True, best_index=0)


def stage(gate=PASS, live=None, decoder=None):
    return CaptureStageService(decoder or Decoder(), Gate(gate), live or Live())


class TestCaptureStage:
    """
    @class TestCaptureStage
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: the tests of the capture stage.
    """

    def test_best_photo_and_figures_returned(self):
        """
        @tc TC-API01-002-J01
        @story US-API01-002
        """
        result = stage().run("t", [b64("a"), b64("b")], None, None, True)
        assert result.best_index == 1 and result.best_image.pixels == b"b" and result.figures == {"yaw": 1.0}
        assert result.live.is_live and result.live.tier == "burst"

    def test_gate_failure_is_its_code(self):
        """
        @tc TC-API01-002-P01
        @story US-API01-002
        """
        gate = GateVerdict(False, "TOO_BLURRY", "The photo is blurred.", "Retake.")
        with pytest.raises(PhotoRejectedException) as seen:
            stage(gate).run("t", [b64("a"), b64("b")], None, None, False)
        assert (seen.value.code, seen.value.hint, seen.value.http_status) == ("TOO_BLURRY", "Retake.", 422)

    def test_gate_gets_the_enrol_profile(self):
        """
        @tc TC-API01-002-J02
        @story US-API01-002
        """
        gate = Gate(ONE)
        CaptureStageService(Decoder(), gate, Live()).run("t", [b64("a")], None, None, False)
        assert gate.profile.min_sharpness == 45.0

    def test_unreadable_photo_is_invalid_image(self):
        """
        @tc TC-API01-002-P02
        @story US-API01-002
        """
        for photo in (b64("bad data"), "not base64 !!"):
            with pytest.raises(InvalidImageException):
                stage().run("t", [photo], None, None, False)

    def test_challenge_works_once_and_first(self):
        """
        @tc TC-API01-002-J03
        @story US-API01-002
        """
        decoder = Decoder()
        with pytest.raises(PhotoRejectedException) as seen:
            stage(ONE, live=Live(challenge_ok=False), decoder=decoder).run("t", [b64("a")], None, "c" * 20, True)
        assert seen.value.code == "INVALID_OR_REPLAYED_CHALLENGE" and decoder.seen == []  # nothing else ran
        live = Live()
        stage(ONE, live=live).run("t1", [b64("a")], None, "c" * 20, False)
        assert live.used == [("t1", "c" * 20)]

    def test_spoof_stops_with_its_code(self):
        """
        @tc TC-API01-002-P03
        @story US-API01-002
        """
        live = Live(LiveVerdict(False, "single", 0.1, "SPOOF_DETECTED_PASSIVE_PAD"))
        with pytest.raises(PhotoRejectedException) as seen:
            stage(ONE, live=live).run("t", [b64("a")], None, None, True)
        assert seen.value.code == "SPOOF_DETECTED_PASSIVE_PAD"

    def test_failed_infrared_overrides_a_pass(self):
        """
        @tc TC-API01-002-J04
        @story US-API01-002
        """
        live = Live(ir_verdict=LiveVerdict(False, "infrared", 0.0, "IR_FLAT_SURFACE_SPOOF"))
        with pytest.raises(PhotoRejectedException) as seen:
            stage(live=live).run("t", [b64("a"), b64("b")], b64("ir"), None, True)
        assert seen.value.code == "IR_FLAT_SURFACE_SPOOF" and live.calls == ["burst", "infrared"]

    def test_liveness_off_skips_the_check(self):
        """
        @tc TC-API01-002-P04
        @story US-API01-002
        """
        live = Live()
        assert stage(ONE, live=live).run("t", [b64("a")], None, None, False).live.tier == "none" and live.calls == []

    def test_gate_naming_a_missing_photo_is_refused(self):
        """
        @tc -
        @story US-API01-002
        """
        with pytest.raises(PhotoRejectedException):
            stage(GateVerdict(True, best_index=5)).run("t", [b64("a")], None, None, False)

    def test_tier_choice(self):
        """
        @tc -
        @story US-API01-002
        """
        pick = CaptureStageService._pick_tier
        assert (pick(3, False), pick(1, False), pick(1, True)) == ("burst", "single", "infrared")

    def test_inspect_uses_the_gate_and_the_profile_of_a_check_without_raising(self):
        """
        @tc -
        @story US-API04-005
        In plain words: the guide asks the same gate with the same limits as a check, and a refusal is an answer, not an error.
        """
        refused = GateVerdict(False, "TOO_BLURRY", "m", "h")
        assert stage(refused).inspect("t", b"a").code == "TOO_BLURRY"
        with pytest.raises(InvalidImageException):
            stage(refused).inspect("t", b"bad")
