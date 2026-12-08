"""
@file     libs/observability/services/health_service.py
@module   Access control
@description
  ready. Reply holds the status only; no version; setting or dependency detail; ready stays 'not ready' until models are loaded.
  In plain words: ready. Reply holds the status only; no version; setting or dependency detail; ready stays 'not ready' until models are loaded. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/observability/services/health_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-03
@contract C-API08-02
"""

class HealthService:
    """
    @class HealthService
    @story US-API08-001
    @subtask ST-API08-001-BE-03
    @contract C-API08-02
    @owasp A05 AC-SEC-API-08-07
    In plain words: ready. Reply holds the status only; no version; setting or dependency detail; ready stays 'not ready' until models are loaded.
    @dependencies none
    Class RTM: US-API08-001 | ST-API08-001-BE-03 | C-API08-02 | A05 AC-SEC-API-08-07
    """

    def live(self):
        """
        @method HealthService.live
        @story US-API08-001
        """
        # TODO: `/health/live` and `/health/ready` answer with a status only; no version, setting or dependency detail
        raise NotImplementedError

