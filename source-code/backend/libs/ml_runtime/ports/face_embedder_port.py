"""
@file     libs/ml_runtime/ports/face_embedder_port.py
@module   Device API: enrolment
@description
  The port that turns the best photo into a face template (a vector) and says which model made it.
  In plain words: only the template is kept, never the photo; the model version is recorded with it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/ports/face_embedder_port.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-01
"""

from dataclasses import dataclass
from typing import Protocol

from libs.ml_runtime.ports.image_decoder_port import DecodedImage


@dataclass(frozen=True)
class FaceEmbedding:
    """A face template: the vector (512 numbers by the HLD) and the model version that made it."""

    vector: tuple[float, ...]
    model_version: str


class FaceEmbedderPort(Protocol):
    """
    @class FaceEmbedderPort
    @story US-API01-004
    @subtask ST-API01-004-BE-01
    In plain words: `embed(image)` returns a `FaceEmbedding`; the image is not kept.
    @dependencies DecodedImage, FaceEmbedding
    Class RTM: US-API01-004 | ST-API01-004-BE-01 | no contract
    """

    def embed(self, image: DecodedImage) -> FaceEmbedding: ...
