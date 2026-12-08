"""
@file     libs/liveness/policies/weaker_tier_policy.py
@module   Device API: live person
@description
  When a call may go ahead although the cache is down, or on the weaker single-photo tier.
  In plain words: a challenge that cannot be checked is never let through; a single photo needs the tenant's permission, never the caller's.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/weaker_tier_policy.py
@lld-synced v0.1
@status   built
@story    US-API03-007
@subtask  ST-API03-007-BE-01
@contract C-API03-01
"""


class WeakerTierPolicy:
    """
    @class WeakerTierPolicy
    @story US-API03-007
    @subtask ST-API03-007-BE-01
    @contract C-API03-01
    @owasp A04 AC-SEC-API-03-15
    In plain words: `allow(tier, challenge_given, cache_up, tenant_allows_weaker)` is True when the call may go ahead.
    @dependencies none
    Class RTM: US-API03-007 | ST-API03-007-BE-01 | C-API03-01 | A04 AC-SEC-API-03-15
    """

    def allow(self, tier: str, challenge_given: bool, cache_up: bool, tenant_allows_weaker: bool) -> bool:
        """
        @method WeakerTierPolicy.allow
        @story US-API03-007
        @owasp A04 AC-SEC-API-03-15
        A challenge that cannot be checked (cache down) is refused for every tier. A single photo goes ahead only if the tenant policy
        allows the weaker tier. A burst without a challenge is not stopped by a cache that is down (the rate limit has its own fallback).
        """
        if challenge_given and not cache_up:
            return False
        if tier == "single":
            return tenant_allows_weaker
        return True
