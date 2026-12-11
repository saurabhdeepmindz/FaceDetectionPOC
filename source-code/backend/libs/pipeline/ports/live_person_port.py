"""
@file     libs/pipeline/ports/live_person_port.py
@module   Device API: capture stage
@description
  The port of the live-person check and of the one-time challenge.
  In plain words: the check is a separate piece (EPIC-API-03); a challenge works once, for one tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/live_person_port.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-01
"""

from dataclasses import dataclass
from typing import Literal, Protocol

from libs.ml_runtime import DecodedImage

Tier = Literal["burst", "single", "infrared", "none"]


@dataclass(frozen=True)
class LiveVerdict:
    """Which tier ran and what it found; `code` is the reason code when `is_live` is false."""

    is_live: bool
    tier: Tier
    score: float | None = None
    code: str | None = None
    message: str | None = None
    pass_code: str | None = None
    weaker_tier: bool = False
    signals: dict | None = None


class LivePersonPort(Protocol):
    """
    @class LivePersonPort
    @story US-API01-003
    @subtask ST-API01-003-BE-01
    In plain words: `consume_challenge` returns True once for a known, fresh challenge of this tenant, else False;
    `check` returns a `LiveVerdict` for the tier.
    @dependencies LiveVerdict
    Class RTM: US-API01-003 | ST-API01-003-BE-01 | no contract
    """

    def consume_challenge(self, tenant_id: str, challenge_id: str) -> bool: ...

    def check(self, images: list[DecodedImage], tier: Tier, pass_mark: float | None = None, allow_challenge: bool = False, flash_key: str | None = None) -> LiveVerdict: ...
