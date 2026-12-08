"""
@file     libs/ml_runtime/ports/face_embedder_port.py
@module   Platform security
@description
  Integrator developer can trust that only a face template is kept, never the photo.
  In plain words: Integrator developer can trust that only a face template is kept, never the photo. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/ports/face_embedder_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-004
@subtask  ST-API01-004-BE-01
"""

class FaceEmbedderPort:
    """
    @class FaceEmbedderPort
    @story US-API01-004
    @subtask ST-API01-004-BE-01
    In plain words: Integrator developer can trust that only a face template is kept, never the photo.
    @dependencies none
    Class RTM: US-API01-004 | ST-API01-004-BE-01 | no contract
    """

    def embed(self):
        """
        @method FaceEmbedderPort.embed
        @story US-API01-004
        """
        # TODO: steps of FaceEmbedderPort.embed as the LLD slice describes them
        raise NotImplementedError

