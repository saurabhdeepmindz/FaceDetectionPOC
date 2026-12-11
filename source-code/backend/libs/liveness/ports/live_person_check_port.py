"""
@file     libs/liveness/ports/live_person_check_port.py
@module   Device API: live person
@description
  The contract of the live-person check: its input, its verdict and the check itself.
  In plain words: other code asks `check(input)` and gets a verdict; the signals stay inside.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/ports/live_person_check_port.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-02
@contract C-API03-01
"""

from dataclasses import dataclass, field
from typing import Literal, Protocol

from libs.ml_runtime import DecodedImage

Tier = Literal["burst", "single", "infrared"]


@dataclass(frozen=True)
class LivenessInput:
    """The decoded photos, an optional infrared image, whether a valid one-time challenge was used, and the tenant's infrared switch."""

    images: list[DecodedImage]
    ir_image: DecodedImage | None = None
    challenge_used: bool = False
    infrared_on: bool = False
    pass_mark: float | None = None  # the tenant's saved live-person pass mark; None keeps the platform limits
    flash: tuple[str, ...] | None = None  # R114: the colours shown on the terminal's screen for each photo, when the challenge asked for flash colours
    allow_challenge: bool = False  # R106: a borderline burst may be answered with HEAD_TURN_CHALLENGE_REQUIRED instead of a spoof refusal


@dataclass(frozen=True)
class LivenessVerdict:
    """The verdict. `code` is the pass code or the spoof reason; `signals` are for administrator keys and the log only."""

    is_live: bool
    tier: Tier
    score: float
    code: str
    weaker_tier: bool = False
    infrared_ignored: bool = False
    signals: dict = field(default_factory=dict)


class LivePersonCheckPort(Protocol):
    """
    @class LivePersonCheckPort
    @story US-API03-001
    @subtask ST-API03-001-BE-02
    @contract C-API03-01
    In plain words: `check(input)` returns a `LivenessVerdict`; it never raises for a spoof, the verdict says why.
    @dependencies LivenessInput, LivenessVerdict
    Class RTM: US-API03-001 | ST-API03-001-BE-02 | C-API03-01
    """

    def check(self, data: LivenessInput) -> LivenessVerdict: ...
