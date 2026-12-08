"""
@file     libs/observability/services/health_service.py
@module   Access control
@description
  Readiness route that fails closed.
  In plain words: Readiness route that fails closed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/observability/services/health_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-002
@subtask  ST-API06-002-BE-03
@contract C-API06-02
"""

class HealthService:
    """
    @class HealthService
    @story US-API06-002
    @subtask ST-API06-002-BE-03
    @contract C-API06-02
    @owasp A04 AC-SEC-API-06-07
    In plain words: Readiness route that fails closed.
    @dependencies LogMaskingService.filter, ReadinessProbePort.check
    Class RTM: US-API06-002 | ST-API06-002-BE-03 | C-API06-02 | A04 AC-SEC-API-06-07
    """

    def liveness(self):
        """
        @method HealthService.liveness
        @story US-API06-002
        """
        # TODO: A failure inside the readiness check answers not ready (503), never ready by default
        raise NotImplementedError

    def readiness(self):
        """
        @method HealthService.readiness
        @story US-API06-002
        """
        # TODO: step 1: Run each probe of the list `ReadinessProbePort.check` with a short timeout (`_run_probe`, 1 second each). (uses `ReadinessProbePort.check`, `LogMaskingService.filter`)
        # TODO: step 2: Control (A04, AC-SEC-API-06-07): a probe that returns false, raises or times out makes the answer not ready; an error inside the check itself is also not ready, never ready by default. (uses `ReadinessProbePort.check`, `LogMaskingService.filter`)
        # TODO: step 3: Return `HealthStatus(ready)`. Detail (which probe failed) goes to the log with the request id, not to the body (Appendix B 6). (uses `ReadinessProbePort.check`, `LogMaskingService.filter`)
        raise NotImplementedError

    def _run_probe(self):
        """
        @method HealthService._run_probe
        @story US-API06-002
        """
        # TODO: A failure inside the readiness check answers not ready (503), never ready by default
        raise NotImplementedError

