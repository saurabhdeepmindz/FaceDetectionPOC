"""
@file     apps/recognition_api/runtime/test_capture_inspect_service.py
@module   Device API: presence gate
@description
  Tests of the guidance call's service: it uses the very gate and limits of the checks.
  In plain words: a picture that a check would refuse for a head tilt, blur, a second face or a dark picture is never "ready"; the figures come back either way.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-07
@contract C-API04-05
"""
import asyncio

import pytest

from libs.ml_runtime import DecodedImage, InvalidImageException
from libs.pipeline import CaptureStageService, FaceFigure, GateProfilePolicy, ImageFigures, LiveVerdict, PhotoRejectedException, ProfileGateService
from libs.presence_gate import GateModelUnavailableException

from apps.recognition_api.runtime.capture_inspect_service import CaptureInspectService


def face(**kw):
    return FaceFigure(**{"height_pct": 40.0, "height_px": 240.0, "center_offset_pct": 2.0, **kw})


class Decoder:
    def decode(self, data: bytes) -> DecodedImage:
        if data.startswith(b"bad"):
            raise InvalidImageException()
        return DecodedImage(100, 100, data)


class Figures:
    """Measures by the first byte of the picture: a table of named pictures."""

    def __init__(self, table, error=None):
        self.table, self.error = table, error

    def measure(self, image):
        if self.error:
            raise self.error
        return self.table[image.pixels]


class Live:
    def consume_challenge(self, tenant_id, challenge_id):
        return True

    def check(self, images, tier, **_):
        return LiveVerdict(True, tier, 0.9)


PICTURES = {
    b"good": ImageFigures((face(pitch=5.0),), 120.0, 130.0),
    b"tilted": ImageFigures((face(pitch=21.0),), 120.0, 130.0),
    b"blurry": ImageFigures((face(),), 20.0, 130.0),
    b"dark": ImageFigures((face(),), 120.0, 20.0),
    b"two": ImageFigures((face(), face(height_pct=25.0, height_px=150.0)), 120.0, 130.0),
    b"none": ImageFigures((), 120.0, 130.0),
}


def build(error=None, profile_for=None):
    gate = ProfileGateService(Figures(PICTURES, error))
    capture = CaptureStageService(Decoder(), gate, Live(), profile_for=profile_for)
    return CaptureInspectService(capture), capture


class TestCaptureInspectService:
    """
    @class TestCaptureInspectService
    @story US-API04-005
    @subtask ST-API04-005-BE-07
    In plain words: the guide gives the same answer as a check, with the figures and a hint.
    """

    def test_a_good_picture_is_ready_with_its_figures(self):
        """
        @tc TC-API04-005-J10
        @story US-API04-005
        """
        result = build()[0].inspect("t1", b"good", "verify")
        assert (result.ready, result.code) == (True, None) and result.hint and result.figures.pitch == 5.0 and result.figures.faces_found == 1

    @pytest.mark.parametrize("name,code", [(b"tilted", "HEAD_TILTED_AWAY"), (b"blurry", "TOO_BLURRY"), (b"dark", "TOO_DARK"), (b"two", "MULTIPLE_FACES"), (b"none", "NO_FACE")])
    def test_every_refusal_of_a_check_is_not_ready_here_too(self, name, code):
        """
        @tc TC-API04-005-P10
        @story US-API04-005
        The guide and the check agree: the code of the guide is the code the check refuses with, for the same picture.
        """
        service, capture = build()
        guide = service.inspect("t1", name, "verify")
        with pytest.raises(PhotoRejectedException) as check:
            capture.run("t1", [__import__("base64").b64encode(name).decode()] * 2, None, None, False)
        assert (guide.ready, guide.code) == (False, code) and check.value.code == code and guide.hint
        assert guide.figures.faces_found == len(PICTURES[name].faces)  # the figures come back on a refusal too

    def test_the_tenants_saved_limits_are_used_as_the_checks_use_them(self):
        """
        @tc TC-API04-005-P11
        @story US-API04-005
        A saved profile that allows a pitch of 30 makes the tilted picture ready for the guide exactly as for a check.
        """
        loose = GateProfilePolicy().enrol_profile().__class__(**{**GateProfilePolicy().enrol_profile().__dict__, "max_pitch": 30.0})
        assert build(profile_for=lambda tenant: loose)[0].inspect("t1", b"tilted", "verify").ready is True
        assert build()[0].inspect("t1", b"tilted", "verify").ready is False

    def test_a_bad_mode_an_unreadable_picture_and_a_failing_model(self):
        """
        @tc TC-API04-005-S10
        @story US-API04-005
        """
        service = build()[0]
        with pytest.raises(ValueError):
            service.inspect("t1", b"good", "other")
        with pytest.raises(InvalidImageException):
            service.inspect("t1", b"bad picture", "verify")
        with pytest.raises(GateModelUnavailableException):
            build(error=RuntimeError("model"))[0].inspect("t1", b"good", "verify")

    def test_prepare_loads_the_saved_values_first(self):
        """
        @tc TC-API04-005-F10
        @story US-API04-005
        """
        seen = []

        class Policy:
            async def prepare(self, tenant_id):
                seen.append(tenant_id)

        asyncio.run(CaptureInspectService(build()[1], Policy()).prepare("t9"))
        assert seen == ["t9"]
