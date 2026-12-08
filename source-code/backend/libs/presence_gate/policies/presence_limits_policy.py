"""
@file     libs/presence_gate/policies/presence_limits_policy.py
@module   Device API: presence gate
@description
  Works out the limits of one check.
  In plain words: the standard limits, then a group's overrides, then the enrolment minimum; an override can never switch a rule off.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/presence_limits_policy.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-02
@contract C-API04-03
"""

import math
from collections.abc import Mapping

from config.presence_gate import PresenceGateSettings
from libs.presence_gate.models.gate_limits_model import GateLimits

KNOWN = frozenset(GateLimits.__dataclass_fields__)
MODES = ("verify", "enroll")


class PresenceLimitsPolicy:
    """
    @class PresenceLimitsPolicy
    @story US-API04-003
    @subtask ST-API04-003-BE-02
    @contract C-API04-03
    In plain words: `standard()` gives the settings values; `resolve(overrides, mode)` applies a group's overrides (known names, positive finite numbers only)
    and, for mode enroll, raises the minimum face height to at least the enrolment minimum. An unknown mode is a ValueError.
    @dependencies PresenceGateSettings, GateLimits
    Class RTM: US-API04-003 | ST-API04-003-BE-02 | C-API04-03
    """

    def __init__(self, settings: PresenceGateSettings | None = None) -> None:
        self._settings = settings or PresenceGateSettings()

    def standard(self) -> GateLimits:
        """
        @method PresenceLimitsPolicy.standard
        @story US-API04-003
        """
        s = self._settings
        return GateLimits(min_height_pct=s.min_height_pct, min_height_px=s.min_height_px, max_centre_offset_pct=s.max_centre_offset_pct, max_yaw=s.max_yaw,
                          max_pitch=s.max_pitch, max_roll=s.max_roll, dominance_ratio=s.dominance_ratio, min_confidence=s.min_confidence)

    def resolve(self, overrides: Mapping[str, float] | None, mode: str) -> GateLimits:
        """
        @method PresenceLimitsPolicy.resolve
        @story US-API04-003
        Unknown names and values that are not positive finite numbers are ignored, so an override cannot switch a rule off.
        """
        if mode not in MODES:
            raise ValueError("mode")
        base = self.standard().__dict__ | {k: self._number(v) for k, v in (overrides or {}).items() if k in KNOWN and self._ok(v)}
        if mode == "enroll":
            base["min_height_pct"] = max(float(base["min_height_pct"]), self._settings.enrol_min_height_pct)
        return GateLimits(**base)

    @staticmethod
    def _ok(value: object) -> bool:
        return isinstance(value, int | float) and not isinstance(value, bool) and math.isfinite(value) and value > 0

    @staticmethod
    def _number(value: float) -> float:
        return float(value)
