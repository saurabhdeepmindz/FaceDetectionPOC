"""
@file     libs/presence_gate/policies/test_presence_limits_policy.py
@module   Device API: presence gate
@description
  Tests of the limits policy.
  In plain words: standard, overrides, the enrolment minimum, no rule switched off.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/test_presence_limits_policy.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-06
@contract C-API04-03
"""

import pytest

from libs.presence_gate import GateLimits, PresenceLimitsPolicy

POLICY = PresenceLimitsPolicy()


class TestPresenceLimitsPolicy:
    """
    @class TestPresenceLimitsPolicy
    @story US-API04-003
    @subtask ST-API04-003-BE-06
    In plain words: the tests of the limits policy.
    """

    def test_standard_equals_the_library_defaults(self):
        """
        @tc TC-API04-003-J01
        @story US-API04-003
        """
        assert POLICY.standard() == GateLimits() and POLICY.resolve(None, "verify") == GateLimits()

    def test_known_overrides_apply_unknown_names_do_not(self):
        """
        @tc TC-API04-003-P01
        @story US-API04-003
        """
        got = POLICY.resolve({"max_yaw": 30, "min_height_pct": 25.0, "tenant_id": 5, "nonsense": 1.0}, "verify")
        assert (got.max_yaw, got.min_height_pct, got.max_pitch) == (30.0, 25.0, 22.0)

    @pytest.mark.parametrize("bad", [0, -5, float("nan"), float("inf"), "30", None, True, [1]])
    def test_an_override_can_never_switch_a_rule_off(self, bad):
        """
        @tc TC-API04-003-S01
        @story US-API04-003
        """
        assert POLICY.resolve({"max_yaw": bad, "min_height_pct": bad, "dominance_ratio": bad}, "verify") == GateLimits()

    def test_enrol_raises_the_height_minimum_to_at_least_20(self):
        """
        @tc TC-API04-003-J02
        @story US-API04-003
        """
        assert POLICY.resolve(None, "enroll").min_height_pct == 20.0
        assert POLICY.resolve({"min_height_pct": 15.0}, "enroll").min_height_pct == 20.0
        assert POLICY.resolve({"min_height_pct": 27.0}, "enroll").min_height_pct == 27.0
        assert POLICY.resolve({"min_height_pct": 15.0}, "verify").min_height_pct == 15.0

    def test_an_unknown_mode_is_refused(self):
        """
        @tc TC-API04-003-P02
        @story US-API04-003
        """
        with pytest.raises(ValueError):
            POLICY.resolve(None, "other")
