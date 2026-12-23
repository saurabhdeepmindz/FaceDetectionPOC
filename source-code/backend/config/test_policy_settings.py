"""
@file     config/test_policy_settings.py
@module   Match policy
@description
  Tests of PolicySettings: the platform floor of the live-person pass mark.
  In plain words: the floor is 45 hundredths unless the platform sets another value from 30 to 58.
@author   Project team
@version  0.1.0
@status   built
@story    US-API03-030
@subtask  ST-API03-030-BE-01
"""
import pytest
from pydantic import ValidationError

from config.policy import PolicySettings


class TestPolicySettings:
    def test_the_floor_is_45_hundredths_by_default(self):
        """@tc TC-API03-030-P01"""
        assert PolicySettings().liveness_floor_pct == 45 and PolicySettings().liveness_floor == 0.45

    def test_the_platform_sets_the_floor_from_the_environment(self, monkeypatch):
        """@tc TC-API03-030-P02"""
        monkeypatch.setenv("FDAPI_POLICY_LIVENESS_FLOOR_PCT", "50")
        assert PolicySettings().liveness_floor == 0.5

    @pytest.mark.parametrize("value", ["29", "59", "0", "-1", "abc"])
    def test_a_floor_outside_30_to_58_is_refused(self, monkeypatch, value):
        """@tc TC-API03-030-S01"""
        monkeypatch.setenv("FDAPI_POLICY_LIVENESS_FLOOR_PCT", value)
        with pytest.raises(ValidationError):
            PolicySettings()
