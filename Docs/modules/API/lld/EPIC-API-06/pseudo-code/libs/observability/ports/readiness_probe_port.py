"""
@file     libs/observability/ports/readiness_probe_port.py
@module   Access control
@description
  Readiness route that fails closed.
  In plain words: Readiness route that fails closed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/observability/ports/readiness_probe_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-002
@subtask  ST-API06-002-BE-02
@contract C-API06-02
"""

class ReadinessProbePort:
    """
    @class ReadinessProbePort
    @story US-API06-002
    @subtask ST-API06-002-BE-02
    @contract C-API06-02
    In plain words: Readiness route that fails closed.
    @dependencies none
    Class RTM: US-API06-002 | ST-API06-002-BE-02 | C-API06-02
    """

    def name(self):
        """
        @method ReadinessProbePort.name
        @story US-API06-002
        """
        # TODO: steps of ReadinessProbePort.name as the LLD slice describes them
        raise NotImplementedError

    def check(self):
        """
        @method ReadinessProbePort.check
        @story US-API06-002
        """
        # TODO: steps of ReadinessProbePort.check as the LLD slice describes them
        raise NotImplementedError

