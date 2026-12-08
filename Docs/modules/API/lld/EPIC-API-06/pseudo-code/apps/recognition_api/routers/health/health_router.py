"""
@file     apps/recognition_api/routers/health/health_router.py
@module   Access control
@description
  Liveness route.
  In plain words: Liveness route. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/recognition_api/routers/health/health_router.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-001
@subtask  ST-API06-001-BE-01
@contract C-API06-01, C-API06-02, C-API06-03
"""

class HealthRouter:
    """
    @class HealthRouter
    @story US-API06-001
    @subtask ST-API06-001-BE-01
    @contract C-API06-01, C-API06-02, C-API06-03
    In plain words: Liveness route.
    @dependencies HealthService.liveness, HealthService.readiness, PublicRouteLimitDependency.__call__, PublicRoutePolicy.is_public
    Class RTM: US-API06-001 | ST-API06-001-BE-01 | C-API06-01, C-API06-02, C-API06-03
    """

    def live(self):
        """
        @method HealthRouter.live
        @story US-API06-001
        """
        # TODO: step 1: Control (A01, A05, AC-SEC-API-06-01): the route is on the written public list (`PublicRoutePolicy.is_public`); no key or session is needed. (uses `PublicRoutePolicy.is_public`, `PublicRouteLimitDependency.__call__`, `HealthService.liveness`)
        # TODO: step 2: Apply `PublicRouteLimitDependency` (per source address, AC-SEC-API-06-06). (uses `PublicRoutePolicy.is_public`, `PublicRouteLimitDependency.__call__`, `HealthService.liveness`)
        # TODO: step 3: Call `HealthService.liveness`; return 200 and the body of `HealthStatus.as_body` (status only: no version, host name, dependency address or error text). (uses `PublicRoutePolicy.is_public`, `PublicRouteLimitDependency.__call__`, `HealthService.liveness`)
        raise NotImplementedError

    def ready(self):
        """
        @method HealthRouter.ready
        @story US-API06-001
        """
        # TODO: step 1: Same guard and limit as `live`. (uses `HealthService.readiness`)
        # TODO: step 2: Call `HealthService.readiness`; 200 with the status body when ready, 503 with the same short body when not (never a stack or a dependency name). (uses `HealthService.readiness`)
        raise NotImplementedError

    def metrics(self):
        """
        @method HealthRouter.metrics
        @story US-API06-001
        """
        # TODO: steps of HealthRouter.metrics as the LLD slice describes them
        raise NotImplementedError

