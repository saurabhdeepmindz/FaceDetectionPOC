"""
@file     apps/admin_api/routers/health/health_router.py
@module   Access control
@description
  metrics. Same thin module for the console API; calls the same two services (an app never imports another app).
  In plain words: metrics. Same thin module for the console API; calls the same two services (an app never imports another app). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/apps/admin_api/routers/health/health_router.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-02
@contract C-API08-01, C-API08-02, C-API08-03
"""

class HealthRouter:
    """
    @class HealthRouter
    @story US-API08-001
    @subtask ST-API08-001-BE-02
    @contract C-API08-01, C-API08-02, C-API08-03
    In plain words: metrics. Same thin module for the console API; calls the same two services (an app never imports another app).
    @dependencies none
    Class RTM: US-API08-001 | ST-API08-001-BE-02 | C-API08-01, C-API08-02, C-API08-03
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

