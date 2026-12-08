"""
@file     libs/observability/ports/log_sink_port.py
@module   Audit and logging
@description
  stand-in  writes JSON lines to standard output.
  In plain words: stand-in  writes JSON lines to standard output. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/ports/log_sink_port.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-019, US-SEC01-001
@subtask  ST-SEC01-019-BE-02
"""

class LogSinkPort:
    """
    @class LogSinkPort
    @story US-SEC01-019, US-SEC01-001
    @subtask ST-SEC01-019-BE-02
    In plain words: stand-in  writes JSON lines to standard output.
    @dependencies none
    Class RTM: US-SEC01-019, US-SEC01-001 | ST-SEC01-019-BE-02 | no contract
    """

    def write(self, line):
        """
        @method LogSinkPort.write
        @story US-SEC01-019, US-SEC01-001
        """
        # TODO: steps of LogSinkPort.write as the LLD slice describes them
        raise NotImplementedError

