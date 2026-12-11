"""
@file     libs/pipeline/ports/test_default_policy_reader_photos.py
@module   Platform security
@description
  The platform setting 'photos per check' reaches the policy the checks read.
  In plain words: the default is one photo; a set value is carried on the policy; the setting is held to 1 to 5.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@pseudo-source none (R124)
@lld-synced v0.1
@status   built
@story    US-API02-002
@subtask  ST-API02-002-BE-03
"""
import pytest
from pydantic import ValidationError

from config.recognition import RecognitionSettings
from libs.pipeline import DefaultPolicyReader


class TestPhotosPerCheckSetting:
    """
    @class TestPhotosPerCheckSetting
    @story US-API02-002
    @subtask ST-API02-002-BE-03
    In plain words: setting, reader and range.
    """

    def test_default_is_one_photo_and_a_value_is_carried(self):
        """
        @tc TC-API02-002-C40
        @story US-API02-002
        In plain words: no setting gives 1; 3 reaches the policy.
        """
        assert DefaultPolicyReader().read("t").check_photos == 1
        assert DefaultPolicyReader(3).read("t").check_photos == 3
        assert RecognitionSettings().photos_per_check == 1

    def test_the_setting_is_read_from_the_environment_and_held_to_1_to_5(self, monkeypatch):
        """
        @tc TC-API02-002-C41
        @story US-API02-002
        In plain words: FDAPI_RECOGNITION_PHOTOS_PER_CHECK=3 is used; 0 and 6 stop the start.
        """
        monkeypatch.setenv("FDAPI_RECOGNITION_PHOTOS_PER_CHECK", "3")
        assert RecognitionSettings().photos_per_check == 3
        for bad in ("0", "6"):
            monkeypatch.setenv("FDAPI_RECOGNITION_PHOTOS_PER_CHECK", bad)
            with pytest.raises(ValidationError):
                RecognitionSettings()
