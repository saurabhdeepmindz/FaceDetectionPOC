"""
@file     apps/recognition_api/schemas/enrollment/enroll_request_schema.py
@module   Access control
@description
  Integrator developer enrols an employee with one photo or a burst.
  In plain words: Integrator developer enrols an employee with one photo or a burst. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/schemas/enrollment/enroll_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-001
@subtask  ST-API01-001-BE-03
@contract C-API01-01
"""

class EnrollRequest:
    """
    @class EnrollRequest
    @story US-API01-001
    @subtask ST-API01-001-BE-03
    @contract C-API01-01
    @owasp A03 AC-SEC-API-01-04
    In plain words: Integrator developer enrols an employee with one photo or a burst.
    @dependencies none
    Class RTM: US-API01-001 | ST-API01-001-BE-03 | C-API01-01 | A03 AC-SEC-API-01-04
    """

    def check_text_fields(self):
        """
        @method EnrollRequest.check_text_fields
        @story US-API01-001
        """
        # TODO: Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused
        raise NotImplementedError

    def check_metadata(self):
        """
        @method EnrollRequest.check_metadata
        @story US-API01-001
        """
        # TODO: Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused
        raise NotImplementedError

    def to_command(self):
        """
        @method EnrollRequest.to_command
        @story US-API01-001
        """
        # TODO: Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused
        raise NotImplementedError

