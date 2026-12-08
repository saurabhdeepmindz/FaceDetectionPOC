"""
@file     libs/presence_gate/services/test_inspect_frame_service.py
@module   Device API: presence gate
@description
  Tests of the guidance service.
  In plain words: ready or a hint with the figures, the enrolment minimum, nothing logged or kept, a model failure is 503.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/test_inspect_frame_service.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-08
@contract C-API04-05
"""

import pytest

from libs.ml_runtime import DecodedImage, DetectedFace, HeadPose
from libs.presence_gate import FrameAnalysisService, GateModelUnavailableException, InspectFrameService


class Decoder:
    def decode(self, data):
        return DecodedImage(640, 480, data)


class Detector:
    def __init__(self, faces=None, error=None) -> None:
        self.faces, self.error, self.calls = faces if faces is not None else [DetectedFace(200, 100, 240, 300, 0.95)], error, 0

    def detect(self, image):
        self.calls += 1
        if self.error:
            raise self.error
        return self.faces


class Pose:
    def estimate(self, image, face):
        return HeadPose(0.0, 0.0, 0.0)


class Reader:
    def __init__(self, overrides=None) -> None:
        self.overrides, self.asked = overrides or {}, []

    def read(self, tenant_id, group_id):
        self.asked.append((tenant_id, group_id))
        return self.overrides


def service(faces=None, error=None, overrides=None):
    reader, detector = Reader(overrides), Detector(faces, error)
    return InspectFrameService(reader, FrameAnalysisService(Decoder(), detector, Pose())), reader, detector


class TestInspectFrame:
    """
    @class TestInspectFrame
    @story US-API04-005
    @subtask ST-API04-005-BE-08
    In plain words: the tests of the guidance service.
    """

    def test_a_good_frame_is_ready(self):
        """
        @tc TC-API04-005-J01
        @story US-API04-005
        """
        svc, reader, _ = service()
        out = svc.inspect("t1", b"x", "verify")
        assert (out.ready, out.code, out.hint) == (True, None, "Hold still.") and out.figures.face_height_pct == 62.5 and reader.asked == [("t1", None)]

    def test_each_refusal_is_a_hint_not_an_error(self):
        """
        @tc TC-API04-005-P01
        @story US-API04-005
        """
        far = service(faces=[DetectedFace(280, 200, 60, 70, 0.95)])[0].inspect("t1", b"x", "verify")
        none = service(faces=[])[0].inspect("t1", b"x", "verify")
        assert (far.ready, far.code, far.hint) == (False, "ROAMING_TOO_FAR", "Step closer.") and far.figures.face_height_pct > 0
        assert (none.code, none.hint, none.figures.faces_found) == ("NO_FACE", "Stand in front of the camera.", 0)

    def test_enrol_mode_is_stricter_on_height(self):
        """
        @tc TC-API04-005-J02
        @story US-API04-005
        """
        face = [DetectedFace(250, 150, 160, 91, 0.95)]  # 91 of 480 is 18.96 percent: passes a check, not an enrolment
        assert service(faces=face)[0].inspect("t1", b"x", "verify").ready is True
        assert service(faces=face)[0].inspect("t1", b"x", "enroll").code == "ROAMING_TOO_FAR"

    def test_group_overrides_apply(self):
        """
        @tc TC-API04-005-P02
        @story US-API04-005
        """
        face = [DetectedFace(250, 150, 160, 91, 0.95)]
        assert service(faces=face, overrides={"min_height_pct": 30.0})[0].inspect("t1", b"x", "verify").code == "ROAMING_TOO_FAR"

    def test_a_model_failure_is_503_and_a_bad_mode_is_refused(self):
        """
        @tc TC-API04-005-S04
        @story US-API04-005
        """
        with pytest.raises(GateModelUnavailableException):
            service(error=RuntimeError("model"))[0].inspect("t1", b"x", "verify")
        with pytest.raises(ValueError):
            service()[0].inspect("t1", b"x", "other")

    def test_nothing_is_kept_between_calls(self):
        """
        @tc TC-API04-005-S02
        @story US-API04-005
        """
        svc, _, detector = service()
        first, second = svc.inspect("t1", b"x", "verify"), svc.inspect("t1", b"x", "verify")
        assert first == second and detector.calls == 2 and not hasattr(svc, "last")
