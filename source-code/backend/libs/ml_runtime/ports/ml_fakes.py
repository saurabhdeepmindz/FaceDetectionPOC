"""
@file     libs/ml_runtime/ports/ml_fakes.py
@module   Platform security
@description
  Stand-ins of the decoder and the embedder for tests and development.
  In plain words: no OpenCV, no model: a fixed size picture and a repeatable vector from the bytes.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/ports/ml_fakes.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-05
"""

import hashlib

from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException
from libs.ml_runtime.ports.face_embedder_port import FaceEmbedding
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

STAND_IN_MODEL = "stand-in-0"
DIMENSIONS = 512


class FakeImageDecoder:
    """
    @class FakeImageDecoder
    @story US-API01-002
    @subtask ST-API01-002-BE-05
    In plain words: `decode(data)` gives a 640 by 480 `DecodedImage` holding the bytes; empty bytes are INVALID_IMAGE. Development and test only.
    @dependencies DecodedImage
    Class RTM: US-API01-002 | ST-API01-002-BE-05 | no contract
    """

    def decode(self, data: bytes) -> DecodedImage:
        """
        @method FakeImageDecoder.decode
        @story US-API01-002
        """
        if not data:
            raise InvalidImageException()
        return DecodedImage(640, 480, data)


class FakeFaceEmbedder:
    """
    @class FakeFaceEmbedder
    @story US-API01-004
    @subtask ST-API01-002-BE-05
    In plain words: `embed(image)` gives a repeatable 512-number vector made from the picture bytes (same picture, same vector); model version `stand-in-0`.
    @dependencies FaceEmbedding
    Class RTM: US-API01-004 | ST-API01-002-BE-05 | no contract
    """

    def embed(self, image: DecodedImage) -> FaceEmbedding:
        """
        @method FakeFaceEmbedder.embed
        @story US-API01-004
        """
        seed = hashlib.sha256(bytes(image.pixels) if isinstance(image.pixels, bytes | bytearray) else repr(image.pixels).encode()).digest()
        raw = [(seed[i % len(seed)] - 127.5) / 127.5 for i in range(DIMENSIONS)]
        norm = sum(v * v for v in raw) ** 0.5 or 1.0
        return FaceEmbedding(tuple(v / norm for v in raw), STAND_IN_MODEL)
