"""
@file     libs/observability/ports/log_sink_port.py
@module   Audit and logging
@description
  The port the log lines are written to; one store for all services.
  In plain words: a place that takes one finished log line; it can only write, never change or read.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/ports/log_sink_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-001
@subtask  ST-SEC01-019-BE-02
"""
from abc import ABC, abstractmethod


class LogSinkPort(ABC):
    """
    @class LogSinkPort
    @story US-SEC01-019, US-SEC01-001
    @subtask ST-SEC01-019-BE-02
    In plain words: write-only door to the log store (EPIC-API-08 supplies the real one).
    @dependencies none
    Class RTM: US-SEC01-019, US-SEC01-001 | ST-SEC01-019-BE-02 | no contract
    """

    @abstractmethod
    def write(self, line: str) -> None:
        """
        @method LogSinkPort.write
        @story US-SEC01-019, US-SEC01-001
        Take one finished log line (one JSON object, no line break).
        """
