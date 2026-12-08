"""
@file     libs/recognition/services/test_decision_service.py
@module   Device API: recognition
@description
  Tests of the decision step.
  In plain words: a caller can raise the bar but never lower it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_decision_service.py
@lld-synced v0.1
@status   built
@story    US-API02-006
@subtask  ST-API02-006-BE-03
"""

import pytest

from libs.recognition import DEFAULT_SITE_THRESHOLD, DecisionService

D = DecisionService()


class TestDecisionService:
    """
    @class TestDecisionService
    @story US-API02-006
    @subtask ST-API02-006-BE-03
    In plain words: the tests of the decision step.
    """

    def test_default_site_threshold_is_042(self):
        """
        @tc TC-API02-006-J01
        @story US-API02-006
        """
        assert DEFAULT_SITE_THRESHOLD == 0.42
        assert D.decide(0.42, None, 0.0).matched is True and D.decide(0.4199, None, 0.0).matched is False

    def test_request_can_tighten(self):
        """
        @tc TC-API02-006-P01
        @story US-API02-006
        """
        d = D.decide(0.7, 0.5, 0.3, 0.8)
        assert (d.matched, d.threshold_used, d.request_threshold_used, d.request_threshold_changed) == (False, 0.8, True, False)

    def test_request_below_minimum_or_site_is_raised(self):
        """
        @tc TC-API02-006-S01
        @story US-API02-006
        @owasp A01 AC-SEC-API-02-14
        """
        d = D.decide(0.45, 0.5, 0.4, 0.05)
        assert (d.matched, d.threshold_used, d.request_threshold_changed) == (False, 0.5, True)
        assert D.decide(0.45, 0.3, 0.44, 0.0).threshold_used == 0.44

    def test_platform_minimum_beats_a_low_site_value(self):
        """
        @tc TC-API02-006-J02
        @story US-API02-006
        """
        assert D.effective_threshold(0.2, 0.35, None) == (0.35, False)

    @pytest.mark.parametrize("sim", [0.0, 1.0])
    def test_edges(self, sim):
        """
        @tc TC-API02-006-P02
        @story US-API02-006
        """
        assert D.decide(sim, 0.5, 0.3).matched is (sim >= 0.5)
