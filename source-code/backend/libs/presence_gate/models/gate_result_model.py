"""
@file     libs/presence_gate/models/gate_result_model.py
@module   Device API: presence gate
@description
  The result of the presence gate for one frame.
  In plain words: the figures measured, and a refusal code when a rule fired.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/models/gate_result_model.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-03
@contract C-API04-01
"""

from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class GateFigures:
    """The figures of the largest face (percent and degrees) and how many faces were seen; zero when no face was found."""

    face_height_pct: float = 0.0
    face_center_offset_pct: float = 0.0
    yaw: float = 0.0
    pitch: float = 0.0
    roll: float = 0.0
    faces_found: int = 0
    background_faces_ignored: int = 0

    def as_dict(self) -> dict[str, float]:
        return {name: float(value) for name, value in asdict(self).items()}


@dataclass(frozen=True)
class GateResult:
    """
    @class GateResult
    @story US-API04-001
    @subtask ST-API04-001-BE-03
    @contract C-API04-01
    In plain words: `passed` and the `figures`; `code` is set when a rule refused the frame; `refused` is true when a code is set.
    @dependencies GateFigures
    Class RTM: US-API04-001 | ST-API04-001-BE-03 | C-API04-01
    """

    figures: GateFigures = field(default_factory=GateFigures)
    code: str | None = None

    @property
    def refused(self) -> bool:
        """
        @method GateResult.refused
        @story US-API04-001
        """
        return self.code is not None

    @property
    def passed(self) -> bool:
        return self.code is None
