"""
@file     libs/ml_runtime/factory.py
@module   Platform security
@description
  Integrator developer can trust that only a face template is kept, never the photo.
  In plain words: Integrator developer can trust that only a face template is kept, never the photo. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/factory.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-004
@subtask  ST-API01-004-BE-03
"""

class MlFactory:
    """
    @class MlFactory
    @story US-API01-004
    @subtask ST-API01-004-BE-03
    In plain words: Integrator developer can trust that only a face template is kept, never the photo.
    @dependencies none
    Class RTM: US-API01-004 | ST-API01-004-BE-03 | no contract
    """

    def image_decoder(self):
        """
        @method MlFactory.image_decoder
        @story US-API01-004
        """
        # TODO: steps of MlFactory.image_decoder as the LLD slice describes them
        raise NotImplementedError

    def face_embedder(self):
        """
        @method MlFactory.face_embedder
        @story US-API01-004
        """
        # TODO: steps of MlFactory.face_embedder as the LLD slice describes them
        raise NotImplementedError

