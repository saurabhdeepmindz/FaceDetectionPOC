"""
@file     libs/pipeline/ports/check_log_fakes.py
@module   Device API: enrolment
@description
  Stand-ins for the call log and the usage counter until the check-log table and the usage epic exist.
  In plain words: the call row is written as one line to the application log (stand-in marked), and the usage counter does nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/check_log_fakes.py
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-02
"""
import json
import logging
from dataclasses import asdict

from libs.pipeline.ports.check_log_port import CallRow

LOGGER = "fdapi.calls"


class LoggingCheckLog:
    """
    @class LoggingCheckLog
    @story US-API01-010
    @subtask ST-API01-010-BE-02
    @owasp A09 AC-SEC-API-01-10
    In plain words: `write(row)` puts the row on the application log as one JSON line (`stand_in` true); a row holds no image, no
    template and no name, so none can reach the log. `count()` is how many rows this object has written (for tests).
    @dependencies CallRow
    Class RTM: US-API01-010 | ST-API01-010-BE-02 | no contract | A09 AC-SEC-API-01-10
    """

    def __init__(self, logger: logging.Logger | None = None) -> None:
        self._logger, self._written = logger or logging.getLogger(LOGGER), 0

    async def write(self, row: CallRow) -> None:
        """
        @method LoggingCheckLog.write
        @story US-API01-010
        """
        self._logger.info(json.dumps({"stand_in": True, **asdict(row)}, sort_keys=True, default=str))
        self._written += 1

    def count(self) -> int:
        """
        @method LoggingCheckLog.count
        @story US-API01-010
        """
        return self._written


class NullUsageCounter:
    """
    @class NullUsageCounter
    @story US-API01-010
    @subtask ST-API01-010-BE-02
    In plain words: counts nothing; enrolment is not counted against the allowance until question Q-014 is answered.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-02 | no contract
    """

    async def count(self, tenant_id: str, count: bool, photos: int = 0, kind: str | None = None) -> None:
        """
        @method NullUsageCounter.count
        @story US-API01-010
        """
        return
