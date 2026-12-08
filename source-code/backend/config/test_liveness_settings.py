"""
@file     config/test_liveness_settings.py
@module   Device API: live person
@description
  Tests of the live-person settings.
  In plain words: the defaults are the documented values; a bad value stops start-up.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/config/test_liveness_settings.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-04
"""

import pytest
from pydantic import ValidationError

from config.liveness import LivenessSettings


class TestLivenessSettings:
    """
    @class TestLivenessSettings
    @story US-API03-003
    @subtask ST-API03-003-BE-04
    In plain words: the tests of the live-person settings.
    """

    def test_defaults_are_the_documented_values(self):
        """
        @tc TC-API03-003-J01
        @story US-API03-003
        """
        s = LivenessSettings()
        assert (s.frames_min, s.frames_max, s.challenge_life_seconds) == (2, 5, 45)
        assert (s.rule1_min_face_change, s.rule2_mean_min, s.rule2_photo_min) == (0.45, 0.58, 0.42)
        assert (s.rule3_rigidity_min, s.rule3_flow_min, s.rule3_mean_max) == (0.88, 1.2, 0.85)
        assert (s.rule4_score_low, s.rule4_score_high, s.rule4_landmark_max, s.rule4_glare_min) == (0.58, 0.78, 0.0022, 0.08)
        assert (s.rule5_mean_max, s.rule5_glare_min, s.single_pass_min) == (0.72, 0.14, 0.58)
        assert (s.ir_contrast_min, s.ir_brightness_min, s.ir_brightness_max) == (14.0, 20.0, 245.0)

    def test_environment_can_override_and_bad_values_stop_start_up(self, monkeypatch):
        """
        @tc TC-API03-003-P01
        @story US-API03-003
        """
        monkeypatch.setenv("FDAPI_LIVENESS_RULE2_MEAN_MIN", "0.6")
        assert LivenessSettings().rule2_mean_min == 0.6
        monkeypatch.setenv("FDAPI_LIVENESS_RULE2_MEAN_MIN", "7")
        with pytest.raises(ValidationError):
            LivenessSettings()
        monkeypatch.delenv("FDAPI_LIVENESS_RULE2_MEAN_MIN")
        with pytest.raises(ValidationError):
            LivenessSettings(frames_min=6, frames_max=3)
        with pytest.raises(ValidationError):
            LivenessSettings(ir_brightness_min=250, ir_brightness_max=100)

    def test_settings_are_frozen(self):
        """
        @tc TC-API03-003-J02
        @story US-API03-003
        """
        with pytest.raises(ValidationError):
            LivenessSettings().rule2_mean_min = 0.0
