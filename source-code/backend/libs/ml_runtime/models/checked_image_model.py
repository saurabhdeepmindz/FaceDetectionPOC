"""
@file     libs/ml_runtime/models/checked_image_model.py
@module   Input handling
@description
  An image that passed every check: its kind, size and bytes, held in memory only.
  In plain words: what the next step may use; the bytes are not printed and not stored.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/models/checked_image_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-02
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class CheckedImage:
    """
    @class CheckedImage
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-02
    In plain words: the result of ImageCheckService: kind ("jpeg", "png" or "webp"), width and height in pixels,
    and the bytes. The bytes are left out of the printed form, so an image never lands in a log by accident.
    @dependencies none
    Class RTM: US-SEC01-008 | ST-SEC01-008-BE-02 | no contract
    """

    kind: str
    width: int
    height: int
    data: bytes = field(repr=False)

    @property
    def size_bytes(self) -> int:
        """The length of the image in bytes."""
        return len(self.data)
