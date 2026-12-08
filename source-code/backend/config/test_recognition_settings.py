"""
@file     config/test_recognition_settings.py
@module   Device API: recognition
@description
  Tests of RecognitionSettings.
  In plain words: the defaults are the agreed ones, the order of the values is checked, and the code that uses them reads the same numbers.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/config/test_recognition_settings.py
@lld-synced v0.1
@status   built
@story    US-API02-006
@subtask  ST-API02-006-BE-01
"""
import pytest
from pydantic import ValidationError

from config.recognition import RecognitionSettings


class TestRecognitionSettings:
    """
    @class TestRecognitionSettings
    @story US-API02-006
    @subtask ST-API02-006-BE-01
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_defaults_are_the_agreed_values(self):
        """
        @tc TC-API02-006-J03
        @story US-API02-006
        """
        s = RecognitionSettings()
        assert (s.default_threshold, s.platform_min_threshold, s.top_k_default, s.top_k_limit, s.ef_search, s.exact_scan_limit) == (0.42, 0.30, 3, 10, 80, 5000)

    def test_the_code_reads_the_same_numbers(self):
        """
        @tc -
        @story US-API02-006
        """
        from libs.recognition.policies.search_mode_policy import EXACT_BELOW
        from libs.recognition.repositories.vector_search.database import EF_SEARCH, MAX_TOP_K
        from libs.recognition.services.decision_service import DEFAULT_SITE_THRESHOLD
        from libs.recognition.services.identify_service import DEFAULT_TOP_K

        s = RecognitionSettings()
        assert (DEFAULT_SITE_THRESHOLD, EXACT_BELOW, EF_SEARCH, MAX_TOP_K, DEFAULT_TOP_K) == (s.default_threshold, s.exact_scan_limit, s.ef_search, s.top_k_limit, s.top_k_default)

    def test_values_come_from_the_environment_and_are_range_checked(self, monkeypatch):
        """
        @tc -
        @story US-API02-006
        """
        monkeypatch.setenv("FDAPI_RECOGNITION_DEFAULT_THRESHOLD", "0.5")
        assert RecognitionSettings().default_threshold == 0.5
        for name, value in (("DEFAULT_THRESHOLD", "1.5"), ("DEFAULT_THRESHOLD", "0"), ("TOP_K_LIMIT", "0"), ("EF_SEARCH", "5")):
            monkeypatch.setenv(f"FDAPI_RECOGNITION_{name}", value)
            with pytest.raises(ValidationError):
                RecognitionSettings()
            monkeypatch.delenv(f"FDAPI_RECOGNITION_{name}")
            monkeypatch.setenv("FDAPI_RECOGNITION_DEFAULT_THRESHOLD", "0.5")

    def test_the_floor_cannot_be_above_the_default_and_the_default_count_not_above_the_limit(self):
        """
        @tc -
        @story US-API02-006
        """
        with pytest.raises(ValidationError):
            RecognitionSettings(platform_min_threshold=0.6)
        with pytest.raises(ValidationError):
            RecognitionSettings(top_k_default=11)
