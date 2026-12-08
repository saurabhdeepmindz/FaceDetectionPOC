"""
@file     libs/employees/ports/enrollment_port.py
@module   Session and credentials
@description
  EnrollCommand; EnrollResult.
  In plain words: EnrollCommand; EnrollResult. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/ports/enrollment_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-005
@subtask  ST-API01-005-BE-05
@contract C-API01-01
"""

class EnrollmentPort:
    """
    @class EnrollmentPort
    @story US-API01-005
    @subtask ST-API01-005-BE-05
    @contract C-API01-01
    In plain words: part of EnrollCommand; EnrollResult.
    @dependencies none
    Class RTM: US-API01-005 | ST-API01-005-BE-05 | C-API01-01
    """

    def store(self):
        """
        @method EnrollmentPort.store
        @story US-API01-005
        """
        # TODO: steps of EnrollmentPort.store as the LLD slice describes them
        raise NotImplementedError

class EnrollCommand:
    """
    @class EnrollCommand
    @story US-API01-005
    @subtask ST-API01-005-BE-05
    @contract C-API01-01
    In plain words: part of EnrollCommand; EnrollResult.
    @dependencies none
    Class RTM: US-API01-005 | ST-API01-005-BE-05 | C-API01-01
    """

    def run(self):
        """
        @method EnrollCommand.run
        @story US-API01-005
        """
        # TODO: steps of EnrollCommand.run as the LLD slice describes them
        raise NotImplementedError

class EnrollResult:
    """
    @class EnrollResult
    @story US-API01-005
    @subtask ST-API01-005-BE-05
    @contract C-API01-01
    In plain words: part of EnrollCommand; EnrollResult.
    @dependencies none
    Class RTM: US-API01-005 | ST-API01-005-BE-05 | C-API01-01
    """

    def run(self):
        """
        @method EnrollResult.run
        @story US-API01-005
        """
        # TODO: steps of EnrollResult.run as the LLD slice describes them
        raise NotImplementedError

