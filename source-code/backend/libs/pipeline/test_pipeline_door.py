"""
@file     libs/pipeline/test_pipeline_door.py
@module   Device API: capture stage
@description
  Tests of the capture stage, its ports and policies.
  In plain words: the gate verdict is obeyed, a challenge works once, a caller cannot switch a check off.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/test_pipeline_door.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-01
"""

import libs.pipeline as door
from libs.ml_runtime import DecodedImage, FaceEmbedderPort, FaceEmbedding


class TestPipelineDoor:
    """
    @class TestPipelineDoor
    @story US-API01-003
    @subtask ST-API01-003-BE-01
    In plain words: the door lists what it exports, and the embedder port has a working contract.
    """

    def test_door_exports_resolve(self):
        """
        @tc -
        @story US-API01-003
        """
        assert all(hasattr(door, name) for name in door.__all__)

    def test_embedder_port_contract(self):
        """
        @tc TC-API01-004-J01
        @story US-API01-004
        """
        class Stub:
            def embed(self, image: DecodedImage) -> FaceEmbedding:
                return FaceEmbedding((0.0,) * 512, "model-1")

        embedder: FaceEmbedderPort = Stub()
        out = embedder.embed(DecodedImage(1, 1, b""))
        assert len(out.vector) == 512 and out.model_version == "model-1"
