"""
@file     libs/presence_gate/policies/gate_limit_range_policy.py
@module   Presence gate
@description
  The platform range of each gate limit and the check of a saved set.
  In plain words: a group may tighten or loosen a limit only inside this range, and a limit that would stop refusing anyone is refused; an unknown field, a text, a true/false or a number that is not finite is refused with the field name.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-003-BE-10
@contract C-API04-03, C-API04-04
@owasp    A01 A03 A04 A09
"""
import math
from collections.abc import Mapping

RANGES: dict[str, tuple[float, float]] = {
    "min_height_pct": (5.0, 60.0),
    "min_height_px": (40.0, 300.0),
    "max_centre_offset_pct": (10.0, 50.0),
    "max_yaw": (5.0, 45.0),
    "max_pitch": (5.0, 45.0),
    "max_roll": (5.0, 45.0),
    "dominance_ratio": (1.2, 4.0),
    "min_confidence": (0.5, 0.95),
}
WHOLE = ("min_height_px",)


class GateLimitRangePolicy:
    """
    @class GateLimitRangePolicy
    @story US-API04-004
    @subtask ST-API04-004-BE-01
    @contract C-API04-04
    @owasp A03 A04
    In plain words: `check(values)` lists (field, reason) for every problem, empty when the set may be saved; `clean(values)` gives the stored form (whole pixels, two decimals).
    @dependencies none
    Class RTM: US-API04-004 | ST-API04-004-BE-01 | C-API04-04 | A03 A04
    """

    @staticmethod
    def check(values: Mapping[str, object]) -> list[tuple[str, str]]:
        problems: list[tuple[str, str]] = []
        if not values:
            return [("limits", "empty")]
        for name, value in values.items():
            if name not in RANGES:
                problems.append((str(name)[:40], "unknown"))
            elif isinstance(value, bool) or not isinstance(value, int | float) or not math.isfinite(value):
                problems.append((name, "invalid"))
            elif name in WHOLE and value != int(value):
                problems.append((name, "invalid"))
            elif not RANGES[name][0] <= value <= RANGES[name][1]:
                problems.append((name, "out_of_range"))
        return problems

    @staticmethod
    def clean(values: Mapping[str, object]) -> dict[str, float]:
        return {n: (float(int(v)) if n in WHOLE else round(float(v), 2)) for n, v in values.items()}  # type: ignore[arg-type]

    @staticmethod
    def as_dict() -> dict[str, dict[str, float]]:
        return {n: {"min": lo, "max": hi} for n, (lo, hi) in RANGES.items()}
