"""
@file     apps/recognition_api/routers/health/health_router.py
@module   Access control
@description
  metrics. Reference-only contracts; owned by EPIC-API-06. Stand-in: the three functions return the fixed status until HealthService and MetricsService exist.
  In plain words: metrics. Reference-only contracts; owned by EPIC-API-06. Stand-in: the three functions return the fixed status until HealthService and MetricsService exist. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/apps/recognition_api/routers/health/health_router.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-01
@contract C-API08-01, C-API08-02, C-API08-03
"""

class HealthRouter:
    """
    @class HealthRouter
    @story US-API08-001
    @subtask ST-API08-001-BE-01
    @contract C-API08-01, C-API08-02, C-API08-03
    In plain words: metrics. Reference-only contracts; owned by EPIC-API-06. Stand-in: the three functions return the fixed status until HealthService and MetricsService exist.
    @dependencies none
    Class RTM: US-API08-001 | ST-API08-001-BE-01 | C-API08-01, C-API08-02, C-API08-03
    """

    def live(self):
        """
        @method HealthRouter.live
        @story US-API08-001
        """
        # TODO: steps of HealthRouter.live as the LLD slice describes them
        raise NotImplementedError

    def ready(self):
        """
        @method HealthRouter.ready
        @story US-API08-001
        """
        # TODO: steps of HealthRouter.ready as the LLD slice describes them
        raise NotImplementedError

