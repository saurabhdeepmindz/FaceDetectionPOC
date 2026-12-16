"""
@file     libs/pipeline/services/test_profile_gate_service.py
@module   Device API: enrolment
@description
  Unit tests of the enrolment gate.
  In plain words: each limit has a refusal code, a value at the limit passes, the sharpest passing photo is the best.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/test_profile_gate_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""
import pytest

from libs.ml_runtime import DecodedImage
from libs.pipeline import FaceFigure, GateProfilePolicy, ImageFigures, ProfileGateService

PROFILE = GateProfilePolicy().enrol_profile()
IMG = DecodedImage(100, 100, b"x")


def face(**kw):
    return FaceFigure(**{"height_pct": 40.0, "height_px": 240.0, "center_offset_pct": 2.0, **kw})


def figures(*faces, sharp=120.0, bright=130.0):
    return ImageFigures(tuple(faces), sharp, bright)


class Port:
    def __init__(self, *seen):
        self.seen, self.calls = list(seen), 0

    def measure(self, image):
        self.calls += 1
        return self.seen[self.calls - 1]


def assess(*seen):
    return ProfileGateService(Port(*seen)).assess([IMG] * len(seen), PROFILE)


class TestProfileGateService:
    """
    @class TestProfileGateService
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: the tests of this piece (supporting, no TC id).
    """

    @pytest.mark.parametrize("seen,code", [
        (figures(), "NO_FACE"),
        (figures(face(), face(height_pct=20.0, height_px=90.0)), "MULTIPLE_FACES"),
        (figures(face(height_pct=19.9)), "ROAMING_TOO_FAR"),
        (figures(face(height_px=79.0)), "ROAMING_TOO_FAR"),
        (figures(face(center_offset_pct=25.1)), "FACE_OFF_CENTER"),
        (figures(face(yaw=25.1)), "HEAD_TURNED_AWAY"),
        (figures(face(yaw=-25.1)), "HEAD_TURNED_AWAY"),
        (figures(face(pitch=20.1)), "HEAD_TILTED_AWAY"),
        (figures(face(roll=-20.1)), "HEAD_TILTED_ROLL"),
        (figures(face(), sharp=44.9), "TOO_BLURRY"),
        (figures(face(), bright=37.9), "TOO_DARK"),
        (figures(face(), bright=225.1), "TOO_BRIGHT"),
    ])
    def test_every_limit_has_its_code(self, seen, code):
        """
        @tc -
        @story US-API01-002
        """
        verdict = assess(seen)
        assert (verdict.passed, verdict.code) == (False, code) and verdict.message and verdict.hint

    def test_values_exactly_at_the_limits_pass(self):
        """
        @tc -
        @story US-API01-002
        """
        edge = figures(face(height_pct=20.0, height_px=80.0, center_offset_pct=25.0, yaw=25.0, pitch=-20.0, roll=20.0), sharp=45.0, bright=38.0)
        assert assess(edge).passed and assess(figures(face(), bright=225.0)).passed

    def test_the_second_face_counts_by_its_own_height_and_the_biggest_face_is_the_one_judged(self):
        """
        @tc -
        @story US-API01-002
        """
        small_behind = figures(face(height_pct=19.9, height_px=90.0), face(yaw=60.0))
        assert assess(small_behind).code == "HEAD_TURNED_AWAY"

    def test_the_sharpest_passing_photo_is_the_best_and_bad_ones_are_skipped(self):
        """
        @tc -
        @story US-API01-002
        """
        verdict = assess(figures(face(), sharp=5.0), figures(face(), sharp=80.0), figures(face(), sharp=200.0, bright=250.0), figures(face(), sharp=150.0))
        assert verdict.passed and verdict.best() == 3
        assert verdict.figures["faces_found"] == 1 and verdict.figures["face_height_pct"] == 40.0

    def test_when_no_photo_passes_the_first_photo_names_the_refusal(self):
        """
        @tc -
        @story US-API01-002
        """
        assert assess(figures(face(), bright=5.0), figures(face(), sharp=5.0)).code == "TOO_DARK"

    def test_no_photos_is_no_face_and_a_failing_measure_is_not_hidden(self):
        """
        @tc -
        @story US-API01-002
        """
        assert ProfileGateService(Port()).assess([], PROFILE).code == "NO_FACE"
        with pytest.raises(IndexError):
            ProfileGateService(Port()).assess([IMG], PROFILE)

    def test_a_refusal_still_carries_the_figures_of_the_first_photo(self):
        """
        @tc -
        @story US-API04-005
        In plain words: the guide shows the measured numbers even when the picture is refused.
        """
        verdict = assess(figures(face(pitch=21.0)))
        assert verdict.code == "HEAD_TILTED_AWAY" and verdict.figures.get("pitch") == 21.0
