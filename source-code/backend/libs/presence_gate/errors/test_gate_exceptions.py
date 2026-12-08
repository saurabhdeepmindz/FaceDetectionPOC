"""
@file     libs/presence_gate/errors/test_gate_exceptions.py
@module   Device API: presence gate
@description
  Tests of the gate refusals and the result classes.
  In plain words: one code per exception, 422, fixed texts, the figures kept, nothing else in the text.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/errors/test_gate_exceptions.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-13
@contract C-API04-01
"""

import pytest

from libs.presence_gate import (
    FaceOffCenterException,
    GateFigures,
    GateRefusalException,
    GateResult,
    HeadTiltedAwayException,
    HeadTiltedRollException,
    HeadTurnedAwayException,
    MultipleForegroundFacesException,
    NoFaceException,
    RoamingTooFarException,
)

CASES = [(NoFaceException, "NO_FACE", "TC-API04-001-J01"), (RoamingTooFarException, "ROAMING_TOO_FAR", "TC-API04-001-P01"),
         (FaceOffCenterException, "FACE_OFF_CENTER", "TC-API04-001-J04"), (HeadTurnedAwayException, "HEAD_TURNED_AWAY", "TC-API04-001-J05"),
         (HeadTiltedAwayException, "HEAD_TILTED_AWAY", "TC-API04-001-P05"), (HeadTiltedRollException, "HEAD_TILTED_ROLL", "TC-API04-001-P05"),
         (MultipleForegroundFacesException, "MULTIPLE_FOREGROUND_FACES", "TC-API04-001-J07")]


class TestGateExceptions:
    """
    @class TestGateExceptions
    @story US-API04-001
    @subtask ST-API04-001-BE-13
    In plain words: the tests of the gate refusals.
    """

    @pytest.mark.parametrize(("cls", "code", "tc"), CASES)
    def test_each_exception_has_its_code_status_and_fixed_text(self, cls, code, tc):
        """
        @tc TC-API04-001-J01
        @story US-API04-001
        """
        exc = cls()
        assert (exc.code, exc.http_status, str(exc)) == (code, 422, code) and isinstance(exc, GateRefusalException)
        assert exc.message and exc.hint and exc.message != "The check could not be completed."
        assert not any(ch.isdigit() for ch in exc.message + exc.hint)

    def test_the_figures_are_kept_and_default_to_zero(self):
        """
        @tc TC-API04-001-P01
        @story US-API04-001
        """
        seen = GateFigures(face_height_pct=12.5, faces_found=2)
        assert RoamingTooFarException(seen).figures is seen and NoFaceException().figures == GateFigures()

    def test_result_refused_when_a_code_is_set(self):
        """
        @tc TC-API04-001-J01
        @story US-API04-001
        """
        assert GateResult().refused is False and GateResult().passed is True
        refused = GateResult(GateFigures(), "NO_FACE")
        assert refused.refused is True and refused.passed is False

    def test_figures_as_a_plain_dict_use_the_reply_names(self):
        """
        @tc TC-API04-001-J04
        @story US-API04-001
        """
        assert set(GateFigures().as_dict()) == {"face_height_pct", "face_center_offset_pct", "yaw", "pitch", "roll", "faces_found", "background_faces_ignored"}
