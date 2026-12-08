"""
@file     libs/ml_runtime/ports/image_decoder_port.py
@module   Device API: enrolment
@description
  The port that turns the bytes of a photo into a decoded picture in memory. No implementation here: the real class and the stand-in satisfy it.
  In plain words: a photo is decoded in memory and never written; an unreadable or wrong-type picture is INVALID_IMAGE.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/ports/image_decoder_port.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-03
"""

from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True)
class DecodedImage:
    """A picture in memory: its size and the pixels (an array kept in memory only)."""

    width: int
    height: int
    pixels: Any


class ImageDecoderPort(Protocol):
    """
    @class ImageDecoderPort
    @story US-API01-002
    @subtask ST-API01-002-BE-03
    In plain words: `decode(data)` returns a `DecodedImage` or raises `InvalidImageException` (INVALID_IMAGE, 400). The
    bytes and the decoded picture are never written to disk.
    @dependencies none
    Class RTM: US-API01-002 | ST-API01-002-BE-03 | no contract
    """

    def decode(self, data: bytes) -> DecodedImage: ...
