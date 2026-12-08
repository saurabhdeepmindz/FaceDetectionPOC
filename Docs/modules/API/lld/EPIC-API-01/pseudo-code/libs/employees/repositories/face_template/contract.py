"""
@file     libs/employees/repositories/face_template/contract.py
@module   Session and credentials
@description
  Integrator developer can trust that only a face template is kept, never the photo.
  In plain words: Integrator developer can trust that only a face template is kept, never the photo. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/face_template/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-004
@subtask  ST-API01-004-BE-08
"""

class FaceTemplateRepository:
    """
    @class FaceTemplateRepository
    @story US-API01-004
    @subtask ST-API01-004-BE-08
    In plain words: Integrator developer can trust that only a face template is kept, never the photo.
    @dependencies none
    Class RTM: US-API01-004 | ST-API01-004-BE-08 | no contract
    """

    def retire_current(self):
        """
        @method FaceTemplateRepository.retire_current
        @story US-API01-004
        """
        # TODO: steps of FaceTemplateRepository.retire_current as the LLD slice describes them
        raise NotImplementedError

    def add_current(self):
        """
        @method FaceTemplateRepository.add_current
        @story US-API01-004
        """
        # TODO: steps of FaceTemplateRepository.add_current as the LLD slice describes them
        raise NotImplementedError

