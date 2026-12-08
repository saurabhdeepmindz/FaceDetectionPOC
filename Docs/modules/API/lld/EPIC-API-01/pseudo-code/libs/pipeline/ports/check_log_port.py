"""
@file     libs/pipeline/ports/check_log_port.py
@module   Platform security
@description
  UsageCounterPort: ; CallRow.
  In plain words: UsageCounterPort: ; CallRow. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/check_log_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-010
@subtask  ST-API01-010-BE-01
"""

class CheckLogPort:
    """
    @class CheckLogPort
    @story US-API01-010
    @subtask ST-API01-010-BE-01
    In plain words: part of UsageCounterPort: ; CallRow.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-01 | no contract
    """

    def write(self):
        """
        @method CheckLogPort.write
        @story US-API01-010
        """
        # TODO: steps of CheckLogPort.write as the LLD slice describes them
        raise NotImplementedError

    def count(self):
        """
        @method CheckLogPort.count
        @story US-API01-010
        """
        # TODO: steps of CheckLogPort.count as the LLD slice describes them
        raise NotImplementedError

class UsageCounterPort:
    """
    @class UsageCounterPort
    @story US-API01-010
    @subtask ST-API01-010-BE-01
    In plain words: part of UsageCounterPort: ; CallRow.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-01 | no contract
    """

    def run(self):
        """
        @method UsageCounterPort.run
        @story US-API01-010
        """
        # TODO: steps of UsageCounterPort.run as the LLD slice describes them
        raise NotImplementedError

class CallRow:
    """
    @class CallRow
    @story US-API01-010
    @subtask ST-API01-010-BE-01
    In plain words: part of UsageCounterPort: ; CallRow.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-01 | no contract
    """

    def run(self):
        """
        @method CallRow.run
        @story US-API01-010
        """
        # TODO: steps of CallRow.run as the LLD slice describes them
        raise NotImplementedError

