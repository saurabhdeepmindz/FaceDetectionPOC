"""
@file     libs/presence_gate/models/gate_limits_model.py
@module   Device API: presence gate
@description
  Gate rules: face size, one foreground face, centre zone and head angles.
  In plain words: the limits one check uses; the standard values of HLD 12.3 are the defaults.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/models/gate_limits_model.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-01
@contract C-API04-01
"""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class GateLimits:
    """
    @class GateLimits
    @story US-API04-001
    @subtask ST-API04-001-BE-01
    @contract C-API04-01
    In plain words: the limits of one daily check (percent, pixels, degrees; the standard values of HLD 12.3, enrolment is stricter on height); `as_figures()` returns them as a plain dict.
    @dependencies none
    Class RTM: US-API04-001 | ST-API04-001-BE-01 | C-API04-01
    """

    min_height_pct: float = 18.0
    min_height_px: int = 80
    max_centre_offset_pct: float = 32.0
    max_yaw: float = 22.0
    max_pitch: float = 22.0
    max_roll: float = 20.0
    dominance_ratio: float = 1.8
    min_confidence: float = 0.72

    def as_figures(self) -> dict[str, float]:
        """
        @method GateLimits.as_figures
        @story US-API04-001
        The limits by name, for the log and for tests.
        """
        return {name: float(value) for name, value in asdict(self).items()}
