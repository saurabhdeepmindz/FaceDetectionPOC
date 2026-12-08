"""
@file     libs/presence_gate/services/test_presence_gate_service.py
@module   Device API: presence gate
@description
  Tests of the presence gate.
  In plain words: each rule on its own, the order, the boundaries, the second face, no state between frames.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/test_presence_gate_service.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-13
@contract C-API04-01
"""

import pytest

from libs.presence_gate import (
    FaceBox,
    FaceFiguresService,
    FrameFaces,
    GateLimits,
    MultipleForegroundFacesException,
    NoFaceException,
    PresenceGateService,
    RoamingTooFarException,
)

W, HT = 640, 480
LIMITS = GateLimits()


def face(height=240.0, cx=320.0, cy=240.0, **kw):
    width = kw.pop("width", height * 0.8)
    return FaceBox(cx - width / 2, cy - height / 2, width, height, kw.pop("confidence", 0.95), **kw)


def frame(*faces):
    return FrameFaces(W, HT, tuple(faces))


gate = PresenceGateService()


class TestPresenceGate:
    """
    @class TestPresenceGate
    @story US-API04-001
    @subtask ST-API04-001-BE-13
    In plain words: the tests of the presence gate.
    """

    def test_a_good_frame_passes_with_its_figures(self):
        """
        @tc TC-API04-001-J01
        @story US-API04-001
        """
        r = gate.assess(frame(face()), LIMITS)
        assert r.passed and r.figures.face_height_pct == 50.0 and r.figures.faces_found == 1 and r.figures.face_center_offset_pct == 0.0

    @pytest.mark.parametrize(("faces", "code"), [
        ((), "NO_FACE"), ((face(confidence=0.71),), "NO_FACE"),
        ((face(height=80),), "ROAMING_TOO_FAR"), ((face(height=85, width=60),), "ROAMING_TOO_FAR"),
        ((face(cx=640),), "FACE_OFF_CENTER"), ((face(cy=20),), "FACE_OFF_CENTER"),
        ((face(yaw=22.5),), "HEAD_TURNED_AWAY"), ((face(pitch=-22.5),), "HEAD_TILTED_AWAY"), ((face(roll=20.5),), "HEAD_TILTED_ROLL"),
        ((face(), face(height=200, cx=100)), "MULTIPLE_FOREGROUND_FACES")])
    def test_each_rule_refuses_with_its_code(self, faces, code):
        """
        @tc TC-API04-001-P01
        @story US-API04-001
        """
        assert gate.assess(frame(*faces), LIMITS).code == code

    def test_values_on_the_limit_pass(self):
        """
        @tc TC-API04-001-J04
        @story US-API04-001
        """
        assert gate.assess(frame(face(height=86.4, width=70)), LIMITS).passed  # 18 percent of 480 is 86.4 and 80 px is the pixel limit
        assert gate.assess(frame(face(yaw=22, pitch=-22, roll=20)), LIMITS).passed

    def test_rules_run_in_order_height_centre_pose_dominance(self):
        """
        @tc TC-API04-001-P04
        @story US-API04-001
        """
        everything = face(height=60, cx=630, yaw=50)
        assert gate.assess(frame(everything), LIMITS).code == "ROAMING_TOO_FAR"
        assert gate.assess(frame(face(cx=630, yaw=50)), LIMITS).code == "FACE_OFF_CENTER"
        assert gate.assess(frame(face(yaw=50), face(height=230, cx=100)), LIMITS).code == "HEAD_TURNED_AWAY"

    def test_the_largest_face_decides_and_background_faces_are_counted(self):
        """
        @tc TC-API04-001-J05
        @story US-API04-001
        """
        small_first = frame(face(height=100, cx=60, cy=60), face(height=240))
        r = gate.assess(small_first, LIMITS)
        assert r.passed and r.figures.faces_found == 2 and r.figures.background_faces_ignored == 1 and r.figures.face_height_pct == 50.0
        assert gate.assess(frame(face(), face(height=240, width=192 / 1.5, cx=100)), LIMITS).code == "MULTIPLE_FOREGROUND_FACES"  # area ratio 1.5
        assert gate.assess(frame(face(), face(height=240, width=192 / 2.0, cx=100)), LIMITS).passed  # area ratio 2

    def test_a_low_confidence_face_is_not_counted_as_a_second_face(self):
        """
        @tc TC-API04-001-P05
        @story US-API04-001
        """
        r = gate.assess(frame(face(), face(height=240, cx=100, confidence=0.5)), LIMITS)
        assert r.passed and r.figures.faces_found == 1

    def test_evaluate_raises_the_exception_of_the_code_with_the_figures(self):
        """
        @tc TC-API04-001-J07
        @story US-API04-001
        """
        with pytest.raises(NoFaceException):
            gate.evaluate(frame(), LIMITS)
        with pytest.raises(RoamingTooFarException) as seen:
            gate.evaluate(frame(face(height=60)), LIMITS)
        assert seen.value.figures.face_height_pct == 12.5
        with pytest.raises(MultipleForegroundFacesException):
            gate.evaluate(frame(face(), face(cx=100)), LIMITS)
        assert gate.evaluate(frame(face()), LIMITS).passed

    def test_nothing_is_kept_between_frames(self):
        """
        @tc TC-API04-001-S01
        @story US-API04-001
        """
        a, b = frame(face(height=60)), frame(face())
        first, second, third = gate.assess(a, LIMITS), gate.assess(b, LIMITS), gate.assess(a, LIMITS)
        assert (first.code, second.code, third.code) == ("ROAMING_TOO_FAR", None, "ROAMING_TOO_FAR")

    def test_figures_service_measures_in_percent(self):
        """
        @tc TC-API04-001-J06
        @story US-API04-001
        """
        svc, f = FaceFiguresService(), frame()
        off = face(cx=320 + 160, cy=240)  # a quarter of the width to the right of the centre
        assert svc.centre_offset_pct(off, f) == 25.0 and svc.area_of(face(height=100, width=50)) == 5000
