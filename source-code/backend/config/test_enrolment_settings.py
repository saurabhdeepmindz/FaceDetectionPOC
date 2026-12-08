"""
@file     config/test_enrolment_settings.py
@module   Platform security
@description
  Tests of the enrolment settings.
  In plain words: environment overrides, bad values stop start-up, frozen.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/config/test_enrolment_settings.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""

import pytest
from pydantic import ValidationError

from config.enrolment import EnrolmentSettings


class TestEnrolmentSettings:
    """
    @class TestEnrolmentSettings
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: the tests of the enrolment settings.
    """

    def test_environment_overrides_and_bad_values_stop_start_up(self, monkeypatch):
        """
        @tc TC-API01-002-P04
        @story US-API01-002
        """
        monkeypatch.setenv("FDAPI_ENROL_MAX_YAW", "30")
        assert EnrolmentSettings().max_yaw == 30.0
        monkeypatch.delenv("FDAPI_ENROL_MAX_YAW")
        for name, bad in (("SAME_ID_SCOPE", "everywhere"), ("MIN_FACE_HEIGHT_PCT", "0"), ("METADATA_MAX_KEYS", "-1")):
            monkeypatch.setenv(f"FDAPI_ENROL_{name}", bad)
            with pytest.raises(ValidationError):
                EnrolmentSettings()
            monkeypatch.delenv(f"FDAPI_ENROL_{name}")
        with pytest.raises(ValidationError):
            EnrolmentSettings(min_brightness=200, max_brightness=100)
        with pytest.raises(ValidationError):
            EnrolmentSettings().max_yaw = 1.0
