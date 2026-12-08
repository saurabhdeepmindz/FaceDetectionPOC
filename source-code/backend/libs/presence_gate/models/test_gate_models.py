"""
@file     libs/presence_gate/models/test_gate_models.py
@module   Device API: presence gate
@description
  Tests of the gate value classes.
  In plain words: limits as figures, the largest face, the face count.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/models/test_gate_models.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-02
@contract C-API04-01
"""

import pytest

from libs.presence_gate import FaceBox, FrameFaces, GateLimits


class TestGateModels:
    """
    @class TestGateModels
    @story US-API04-001
    @subtask ST-API04-001-BE-02
    In plain words: the tests of the gate value classes.
    """

    def test_limits_default_to_the_standard_values_and_show_as_figures(self):
        """
        @tc TC-API04-001-J01
        @story US-API04-001
        """
        figures = GateLimits().as_figures()
        assert figures == {"min_height_pct": 18.0, "min_height_px": 80.0, "max_centre_offset_pct": 32.0, "max_yaw": 22.0, "max_pitch": 22.0,
                           "max_roll": 20.0, "dominance_ratio": 1.8, "min_confidence": 0.72}
        assert GateLimits(min_height_pct=20.0).as_figures()["min_height_pct"] == 20.0

    def test_limits_are_frozen(self):
        """
        @tc TC-API04-001-P01
        @story US-API04-001
        """
        with pytest.raises(AttributeError):
            GateLimits().min_height_pct = 1.0  # type: ignore[misc]

    def test_largest_face_is_the_biggest_area_not_the_first_or_most_confident(self):
        """
        @tc TC-API04-001-J01
        @story US-API04-001
        """
        small, big, wide = FaceBox(0, 0, 10, 10, 0.99), FaceBox(0, 0, 40, 50, 0.8), FaceBox(0, 0, 60, 20, 0.9)
        frame = FrameFaces(640, 480, (small, big, wide))
        assert frame.largest() is big and frame.count() == 3

    def test_no_faces(self):
        """
        @tc TC-API04-001-P01
        @story US-API04-001
        """
        frame = FrameFaces(640, 480)
        assert frame.largest() is None and frame.count() == 0
