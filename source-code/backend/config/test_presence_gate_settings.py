"""
@file     config/test_presence_gate_settings.py
@module   Device API: presence gate
@description
  Tests of the presence-gate settings.
  In plain words: defaults are the HLD values; a bad value stops start-up.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/config/test_presence_gate_settings.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-04
@contract C-API04-03
"""

import pytest
from pydantic import ValidationError

from config.presence_gate import PresenceGateSettings


class TestPresenceGateSettings:
    """
    @class TestPresenceGateSettings
    @story US-API04-003
    @subtask ST-API04-003-BE-04
    In plain words: the tests of the presence-gate settings.
    """

    def test_defaults_are_the_documented_values(self):
        """
        @tc TC-API04-003-J02
        @story US-API04-003
        """
        s = PresenceGateSettings()
        assert (s.min_height_pct, s.max_centre_offset_pct, s.max_yaw, s.max_pitch, s.max_roll) == (18.0, 32.0, 22.0, 22.0, 20.0)
        assert (s.dominance_ratio, s.min_height_px, s.min_confidence, s.enrol_min_height_pct) == (1.8, 80, 0.72, 20.0)

    def test_environment_overrides_and_bad_values_stop_start_up(self, monkeypatch):
        """
        @tc TC-API04-003-P02
        @story US-API04-003
        """
        monkeypatch.setenv("FDAPI_PRESENCE_MAX_YAW", "30")
        assert PresenceGateSettings().max_yaw == 30.0
        for name, bad in (("MAX_YAW", "0"), ("MIN_HEIGHT_PCT", "-1"), ("DOMINANCE_RATIO", "0.5"), ("MIN_CONFIDENCE", "2")):
            monkeypatch.setenv(f"FDAPI_PRESENCE_{name}", bad)
            with pytest.raises(ValidationError):
                PresenceGateSettings()
            monkeypatch.delenv(f"FDAPI_PRESENCE_{name}")
        with pytest.raises(ValidationError):
            PresenceGateSettings().max_yaw = 1.0
