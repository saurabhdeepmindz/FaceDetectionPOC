"""
@file     libs/liveness/policies/weaker_tier_policy.py
@module   Audit and logging
@description
  Integrator developer is never let through when the cache is down.
  In plain words: Integrator developer is never let through when the cache is down. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/weaker_tier_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-007
@subtask  ST-API03-007-BE-01
"""

class WeakerTierPolicy:
    """
    @class WeakerTierPolicy
    @story US-API03-007
    @subtask ST-API03-007-BE-01
    @owasp A04 AC-SEC-API-03-15
    In plain words: Integrator developer is never let through when the cache is down.
    @dependencies none
    Class RTM: US-API03-007 | ST-API03-007-BE-01 | no contract | A04 AC-SEC-API-03-15
    """

    def allow(self):
        """
        @method WeakerTierPolicy.allow
        @story US-API03-007
        """
        # TODO: step 1: Try to read the challenge. The rate counter is read from the cache, or from the in-process counter when the cache is down (DR-15). When the cache answers, nothing changes. (uses LivePersonStageService.consume_challenge)
        # TODO: step 2: When the cache is down and the call is a burst and its challenge cannot be checked: refuse with SERVICE_UNAVAILABLE. It is never allowed through. The rate limit is not a reason to refuse: it falls back to the in-process counter. (uses LivePersonStageService.check)
        # TODO: step 3: When the cache is down and the call is a single photo: allow it only if the tenant policy allows the weaker tier; the caller does not choose. (uses WeakerTierPolicy.allow)
        # TODO: step 4: Mark the downgrade in the log row. (uses CallRecordService.record)
        raise NotImplementedError

