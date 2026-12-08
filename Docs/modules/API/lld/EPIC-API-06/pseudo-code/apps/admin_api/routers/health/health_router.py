"""
@file     apps/admin_api/routers/health/health_router.py
@module   Access control
@description
  Liveness route.
  In plain words: Liveness route. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/admin_api/routers/health/health_router.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-001
@subtask  ST-API06-001-BE-03
@contract C-API06-01, C-API06-02, C-API06-03
"""

class AdminHealthRouter:
    """
    @class AdminHealthRouter
    @story US-API06-001
    @subtask ST-API06-001-BE-03
    @contract C-API06-01, C-API06-02, C-API06-03
    In plain words: Liveness route.
    @dependencies none
    Class RTM: US-API06-001 | ST-API06-001-BE-03 | C-API06-01, C-API06-02, C-API06-03
    """

    def live(self):
        """
        @method AdminHealthRouter.live
        @story US-API06-001
        """
        # TODO: steps of AdminHealthRouter.live as the LLD slice describes them
        raise NotImplementedError

    def ready(self):
        """
        @method AdminHealthRouter.ready
        @story US-API06-001
        """
        # TODO: steps of AdminHealthRouter.ready as the LLD slice describes them
        raise NotImplementedError

    def metrics(self):
        """
        @method AdminHealthRouter.metrics
        @story US-API06-001
        """
        # TODO: steps of AdminHealthRouter.metrics as the LLD slice describes them
        raise NotImplementedError

