"""
@file     apps/recognition_api/schemas/common/photo_input_schema.py
@module   Access control
@description
  Integrator developer enrols an employee with one photo or a burst.
  In plain words: Integrator developer enrols an employee with one photo or a burst. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/schemas/common/photo_input_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-001
@subtask  ST-API01-001-BE-02
@contract C-API01-01
"""

class PhotoInput:
    """
    @class PhotoInput
    @story US-API01-001
    @subtask ST-API01-001-BE-02
    @contract C-API01-01
    @owasp A10 AC-SEC-API-01-06
    In plain words: Integrator developer enrols an employee with one photo or a burst.
    @dependencies none
    Class RTM: US-API01-001 | ST-API01-001-BE-02 | C-API01-01 | A10 AC-SEC-API-01-06
    """

    def check_photos(self):
        """
        @method PhotoInput.check_photos
        @story US-API01-001
        """
        # TODO: A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address
        raise NotImplementedError

    def check_challenge_id(self):
        """
        @method PhotoInput.check_challenge_id
        @story US-API01-001
        """
        # TODO: A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address
        raise NotImplementedError

