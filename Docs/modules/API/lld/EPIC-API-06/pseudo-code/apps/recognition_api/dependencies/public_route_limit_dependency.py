"""
@file     apps/recognition_api/dependencies/public_route_limit_dependency.py
@module   Access control
@description
  Liveness route.
  In plain words: Liveness route. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/recognition_api/dependencies/public_route_limit_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-001
@subtask  ST-API06-001-BE-02
@contract C-API06-01
"""

class PublicRouteLimitDependency:
    """
    @class PublicRouteLimitDependency
    @story US-API06-001
    @subtask ST-API06-001-BE-02
    @contract C-API06-01
    @owasp A04 AC-SEC-API-06-06
    In plain words: Liveness route.
    @dependencies RateLimitService.hit
    Class RTM: US-API06-001 | ST-API06-001-BE-02 | C-API06-01 | A04 AC-SEC-API-06-06
    """

    def __call__(self):
        """
        @method PublicRouteLimitDependency.__call__
        @story US-API06-001
        """
        # TODO: step 1: Take the caller address from the trusted proxy header only; call `RateLimitService.hit(source, bucket public_health)`; over the limit gives 429 `RATE_LIMITED` (suggested 60 per source per minute). Control (A04, AC-SEC-API-06-06). (uses `RateLimitService.hit`)
        raise NotImplementedError

