"""
@file     libs/presence_gate/policies/gate_rules_policy.py
@module   Device API: presence gate
@description
  The four gate rules, one method each.
  In plain words: each returns the refusal code or None; the order is decided by the gate service.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/gate_rules_policy.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-12
@contract C-API04-01
"""

from libs.presence_gate.models.gate_limits_model import GateLimits
from libs.presence_gate.models.gate_result_model import GateFigures


class GateRulesPolicy:
    """
    @class GateRulesPolicy
    @story US-API04-001
    @subtask ST-API04-001-BE-12
    @contract C-API04-01
    In plain words: `check_height`, `check_centre`, `check_pose` and `check_dominance` each return a refusal code or None. A figure exactly on its limit passes.
    @dependencies GateLimits, GateFigures
    Class RTM: US-API04-001 | ST-API04-001-BE-12 | C-API04-01
    """

    def check_height(self, figures: GateFigures, height_px: float, limits: GateLimits) -> str | None:
        """
        @method GateRulesPolicy.check_height
        @story US-API04-001
        Height percent at least the limit and height in pixels at least the pixel limit; else ROAMING_TOO_FAR.
        """
        small = figures.face_height_pct < limits.min_height_pct or height_px < limits.min_height_px
        return "ROAMING_TOO_FAR" if small else None

    def check_centre(self, figures: GateFigures, limits: GateLimits) -> str | None:
        """
        @method GateRulesPolicy.check_centre
        @story US-API04-001
        """
        return "FACE_OFF_CENTER" if figures.face_center_offset_pct > limits.max_centre_offset_pct else None

    def check_pose(self, figures: GateFigures, limits: GateLimits) -> str | None:
        """
        @method GateRulesPolicy.check_pose
        @story US-API04-001
        Yaw first, then pitch, then roll (the mapping is a suggestion to confirm, Appendix B 3).
        """
        if abs(figures.yaw) > limits.max_yaw:
            return "HEAD_TURNED_AWAY"
        if abs(figures.pitch) > limits.max_pitch:
            return "HEAD_TILTED_AWAY"
        return "HEAD_TILTED_ROLL" if abs(figures.roll) > limits.max_roll else None

    def check_dominance(self, largest_area: float, next_area: float, limits: GateLimits) -> str | None:
        """
        @method GateRulesPolicy.check_dominance
        @story US-API04-001
        The largest face must be at least `dominance_ratio` times the next one; else MULTIPLE_FOREGROUND_FACES.
        """
        return "MULTIPLE_FOREGROUND_FACES" if largest_area < next_area * limits.dominance_ratio else None
