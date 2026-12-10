"""
@file     libs/liveness/services/head_turn_check_service.py
@module   Device API: live person
@description
  Checks that the head really turned in the asked direction in one burst, and that it is one person.
  In plain words: the angle of the head in each photo, the turn from the first photo, and the likeness of the first photo and the most turned one.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-03
@contract C-API03-03
"""
import math
from dataclasses import dataclass
from typing import Any

from config.liveness import LivenessSettings
from libs.common import BaseApiException
from libs.ml_runtime import DecodedImage, FaceDetectorPort, FaceEmbedderPort, HeadPosePort

FAILED = "HEAD_TURN_CHALLENGE_FAILED"
SIGN = {"turn_left": 1.0, "turn_right": -1.0}  # yaw is positive when the nose points to the right of the picture


@dataclass(frozen=True)
class TurnVerdict:
    """`ok`, the refusal `code` (None when ok), the best turn in the asked direction in degrees and the likeness of the two photos compared."""

    ok: bool
    code: str | None
    yaw_change: float
    same_person: float | None = None


class HeadTurnCheckService:
    """
    @class HeadTurnCheckService
    @story US-API03-018
    @subtask ST-API03-018-BE-03
    @contract C-API03-03
    In plain words: `check(images, direction)` finds the largest face in every photo, reads its yaw, takes the turn of each photo from the first one in the asked
    direction and needs the best turn to reach `head_turn_min_yaw_change`. It then compares the first photo with the most turned one (cosine of the templates)
    and needs `head_turn_same_person_min`, so a person cannot be swapped inside one burst. Any photo without a face, a face that cannot be read or too few photos
    is HEAD_TURN_CHALLENGE_FAILED. Nothing is stored.
    @dependencies FaceDetectorPort, HeadPosePort, FaceEmbedderPort, LivenessSettings
    Class RTM: US-API03-018 | ST-API03-018-BE-03 | C-API03-03
    """

    def __init__(self, detector: FaceDetectorPort, pose: HeadPosePort, embedder: FaceEmbedderPort, settings: LivenessSettings | None = None) -> None:
        self._detector, self._pose, self._embedder, self._s = detector, pose, embedder, settings or LivenessSettings()

    def check(self, images: list[DecodedImage], direction: str) -> TurnVerdict:
        """
        @method HeadTurnCheckService.check
        @story US-API03-018
        """
        if direction not in SIGN or len(images) < 2:
            return TurnVerdict(False, FAILED, 0.0)
        yaws = [self._yaw(image) for image in images]
        if any(y is None for y in yaws):
            return TurnVerdict(False, FAILED, 0.0)
        turns = [(y - yaws[0]) * SIGN[direction] for y in yaws]  # type: ignore[operator]
        best = max(range(len(turns)), key=turns.__getitem__)
        change = round(turns[best], 1)
        if change < self._s.head_turn_min_yaw_change:
            return TurnVerdict(False, FAILED, change)
        likeness = self._likeness(images[0], images[best])
        if likeness is None or likeness < self._s.head_turn_same_person_min:
            return TurnVerdict(False, FAILED, change, likeness)
        return TurnVerdict(True, None, change, round(likeness, 3))

    def _yaw(self, image: DecodedImage) -> float | None:
        faces = self._detector.detect(image)
        if not faces:
            return None
        main = max(faces, key=lambda f: f.width * f.height)
        return float(self._pose.estimate(image, main).yaw)

    def _likeness(self, first: DecodedImage, turned: DecodedImage) -> float | None:
        """The cosine of the two templates, or None when a template could not be made."""
        try:
            a, b = self._embedder.embed(first).vector, self._embedder.embed(turned).vector
        except (BaseApiException, ValueError):
            return None
        return self._cosine(a, b)

    @staticmethod
    def _cosine(a: Any, b: Any) -> float | None:
        top = sum(x * y for x, y in zip(a, b, strict=False))
        size = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
        return None if size <= 0.0 or not math.isfinite(top / size) else top / size
