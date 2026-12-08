"""
@file     libs/observability/ports/stdout_log_sink_port.py
@module   Audit and logging
@description
  Stand-in log store: writes JSON lines to standard output (LLD section 8).
  In plain words: until the real log store exists, each line goes to the console of the service.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (helper file named by the LLD row: stand-in StdoutLogSink)
@lld-synced v0.1
@status   built
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-02
"""
import sys

from libs.observability.ports.log_sink_port import LogSinkPort


class StdoutLogSink(LogSinkPort):
    """
    @class StdoutLogSink
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-02
    In plain words: writes each line to standard output.
    @dependencies LogSinkPort
    Class RTM: US-SEC01-019 | ST-SEC01-019-BE-02 | no contract
    """

    def write(self, line: str) -> None:
        """
        @method StdoutLogSink.write
        @story US-SEC01-019
        Print the line followed by one line break.
        """
        sys.stdout.write(line + "\n")
        sys.stdout.flush()
