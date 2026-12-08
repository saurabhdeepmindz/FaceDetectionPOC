"""
@file     libs/liveness/policies/test_weaker_tier_policy.py
@module   Audit and logging
@description
  Integrator developer is never let through when the cache is down.
  In plain words: Integrator developer is never let through when the cache is down. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/test_weaker_tier_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-007
@subtask  ST-API03-007-BE-02
"""

class TestWeakerTier:
    """
    @class TestWeakerTier
    @story US-API03-007
    @subtask ST-API03-007-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_cache_down_burst_refused(self):
        """
        @tc TC-API03-007-J01
        @story US-API03-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_single_photo_only_if_policy_allows(self):
        """
        @tc TC-API03-007-J01
        @story US-API03-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

