"""
@file     libs/liveness/policies/test_weaker_tier_policy.py
@module   Device API: live person
@description
  Tests of the weaker-tier and cache-down rules.
  In plain words: every combination of tier, challenge, cache and tenant permission.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/test_weaker_tier_policy.py
@lld-synced v0.1
@status   built
@story    US-API03-007
@subtask  ST-API03-007-BE-02
@contract C-API03-01
"""

import itertools

from libs.liveness import WeakerTierPolicy

POLICY = WeakerTierPolicy()


class TestWeakerTierPolicy:
    """
    @class TestWeakerTierPolicy
    @story US-API03-007
    @subtask ST-API03-007-BE-02
    In plain words: the tests of the weaker-tier rules.
    """

    def test_cache_up_burst_goes_ahead_single_needs_the_tenant(self):
        """
        @tc TC-API03-007-J01
        @story US-API03-007
        """
        assert POLICY.allow("burst", True, True, False) is True
        assert POLICY.allow("single", False, True, True) is True and POLICY.allow("single", False, True, False) is False

    def test_a_challenge_that_cannot_be_checked_is_never_let_through(self):
        """
        @tc TC-API03-007-S01
        @story US-API03-007
        @owasp A04 AC-SEC-API-03-15
        """
        for tier, weaker in itertools.product(("burst", "single", "infrared"), (True, False)):
            assert POLICY.allow(tier, True, False, weaker) is False

    def test_cache_down_without_a_challenge_is_not_a_reason_to_refuse_a_burst(self):
        """
        @tc TC-API03-007-P01
        @story US-API03-007
        """
        assert POLICY.allow("burst", False, False, False) is True
        assert POLICY.allow("single", False, False, False) is False and POLICY.allow("single", False, False, True) is True
