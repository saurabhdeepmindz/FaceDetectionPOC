"""
@file     libs/policy/policies/platform_limits_policy.py
@module   Match policy
@description
  The rule that checks a set of match values against the allowed ranges.
  In plain words: strictness 0.42 (0.30 to 0.60), face size 80 px (40 to 300), head angle 25 degrees (5 to 45), live-person pass mark 0.58 (floor 0.45, set by the platform, to 0.95); five optional gate limits (R133; whole numbers inside the range, None = standard); the platform can narrow the ranges later (EPIC-PLT-02).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-001-BE-01
@contract C-TEN06-01, C-TEN06-02, C-TEN06-04
@owasp   A01 A03 A04 A09 AC-SEC-TEN-13-01
"""
import math

from libs.policy.models.policy_values_model import FIELDS, GATE_FIELDS, WHOLE, PolicyRanges, PolicyValues


class PlatformLimitsPolicy:
    """
    @class PlatformLimitsPolicy
    @story US-TEN06-003
    @subtask ST-TEN06-003-BE-05
    @contract C-TEN06-04
    In plain words: `check(values, ranges)` lists the fields that are not a finite number, not whole where it must be, or outside its range; an empty list means the values may be saved.
    @dependencies PolicyRanges
    Class RTM: US-TEN06-003 | ST-TEN06-003-BE-05 | C-TEN06-04 | A03
    """

    @staticmethod
    def check(values: dict[str, object], ranges: PolicyRanges) -> list[tuple[str, str]]:
        problems: list[tuple[str, str]] = []
        for f in FIELDS:
            v = values.get(f)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
                problems.append((f, "invalid"))
            elif f in WHOLE and v != int(v):
                problems.append((f, "invalid"))
            elif not getattr(ranges.low, f) <= v <= getattr(ranges.high, f):
                problems.append((f, "out_of_range"))
        for f in GATE_FIELDS:  # R133: a gate limit is optional; None sends it back to the standard; the rest are whole numbers inside the range
            if f not in values or values[f] is None:
                continue
            v = values[f]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v != int(v):
                problems.append((f, "invalid"))
            elif not getattr(ranges.low, f) <= v <= getattr(ranges.high, f):
                problems.append((f, "out_of_range"))
        return problems

    @staticmethod
    def clean(values: dict[str, object]) -> PolicyValues:
        """The four values as stored: whole numbers where the field is whole, two decimals for the others (the gate limits are merged by the service)."""
        return PolicyValues(round(float(values["match_threshold"]), 2), int(values["min_face_px"]), int(values["max_head_angle_deg"]), round(float(values["liveness_threshold"]), 2))  # type: ignore[arg-type]

    @staticmethod
    def clean_gate(values: dict[str, object]) -> dict[str, int | None]:
        """The gate limits that were sent, as whole numbers (None stays None)."""
        return {f: (None if values[f] is None else int(values[f])) for f in GATE_FIELDS if f in values}  # type: ignore[arg-type, call-overload]
