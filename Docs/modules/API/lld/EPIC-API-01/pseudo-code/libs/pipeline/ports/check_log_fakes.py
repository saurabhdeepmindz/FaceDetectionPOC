"""
@file     libs/pipeline/ports/check_log_fakes.py
@module   Platform security
@description
  Tenant Admin can see every enrolment in the log, including refusals and replaced faces.
  In plain words: Tenant Admin can see every enrolment in the log, including refusals and replaced faces. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/check_log_fakes.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-010
@subtask  ST-API01-010-BE-02
"""

class LoggingCheckLog:
    """
    @class LoggingCheckLog
    @story US-API01-010
    @subtask ST-API01-010-BE-02
    In plain words: part of Tenant Admin can see every enrolment in the log, including refusals and replaced faces.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-02 | no contract
    """

    def write(self):
        """
        @method LoggingCheckLog.write
        @story US-API01-010
        """
        # TODO: steps of LoggingCheckLog.write as the LLD slice describes them
        raise NotImplementedError

    def count(self):
        """
        @method LoggingCheckLog.count
        @story US-API01-010
        """
        # TODO: steps of LoggingCheckLog.count as the LLD slice describes them
        raise NotImplementedError

class NullUsageCounter:
    """
    @class NullUsageCounter
    @story US-API01-010
    @subtask ST-API01-010-BE-02
    In plain words: part of Tenant Admin can see every enrolment in the log, including refusals and replaced faces.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-02 | no contract
    """

    def run(self):
        """
        @method NullUsageCounter.run
        @story US-API01-010
        """
        # TODO: steps of NullUsageCounter.run as the LLD slice describes them
        raise NotImplementedError

